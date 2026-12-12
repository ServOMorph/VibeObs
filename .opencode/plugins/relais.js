import { readFile } from 'node:fs/promises';
import { homedir } from 'node:os';
import { basename, join } from 'node:path';

const HOTE = '127.0.0.1';
const ESSAIS = 5;
const PAUSE_MS = 5000;

const attendre = (ms) => new Promise((resoudre) => setTimeout(resoudre, ms).unref?.());

export const RelaisOpenCode = async ({ client, directory }) => {
    const port = Number(process.env.RELAIS_PORT) || 5200;
    const session = process.env.RELAIS_SESSION || basename(directory);
    const dossier = process.env.RELAIS_DIR || join(homedir(), '.relais_opencode');
    const transmis = new Map();
    const en_attente = new Map();

    const jeton = async () => (await readFile(join(dossier, 'token'), 'utf8')).trim();

    const demander = async (message, signal) => {
        const reponse = await fetch(`http://${HOTE}:${port}/demande`, {
            method: 'POST',
            headers: { 'X-Token': await jeton(), 'Content-Type': 'application/json; charset=utf-8' },
            body: JSON.stringify({ session, message }),
            signal,
        });
        if (!reponse.ok) throw new Error(String(reponse.status));
        return reponse.json();
    };

    const lire = async (id) => {
        const { data: messages } = await client.session.messages({ path: { id } });
        const liste = messages || [];
        const dernier = liste.at(-1);
        const avec_texte = liste.filter((m) => m.info.role === 'assistant').map((m) => ({
            id: m.info.id,
            info: m.info,
            texte: m.parts.filter((p) => p.type === 'text' && !p.synthetic && !p.ignored).map((p) => p.text).join('\n'),
        })).filter((m) => m.texte.trim()).at(-1);
        const dernier_utilisateur = liste.map((m) => m.info).filter((i) => i.role === 'user').at(-1);
        if (!avec_texte || (dernier_utilisateur && avec_texte.info.id < dernier_utilisateur.id)) return null;
        return { ...avec_texte, dernier_id: dernier?.info.id };
    };

    const attendre_libre = async (id) => {
        for (let i = 0; i < 20; i++) {
            const { data: etats } = await client.session.status();
            const etat = etats?.[id]?.type;
            if (!etat || etat === 'idle') return true;
            await attendre(3000);
        }
        return false;
    };

    const relayer = async (id) => {
        const { data: courante } = await client.session.get({ path: { id } });
        if (!courante || courante.parentID) return;
        const dernier = await lire(id);
        if (!dernier || transmis.get(id) === dernier.id) return;
        transmis.set(id, dernier.id);
        en_attente.get(id)?.abort();
        const controleur = new AbortController();
        en_attente.set(id, controleur);
        try {
            let corps = null;
            for (let i = 0; i < ESSAIS && !corps && !controleur.signal.aborted; i++) {
                try {
                    corps = await demander(dernier.texte, controleur.signal);
                } catch {
                    if (controleur.signal.aborted) return;
                    await attendre(PAUSE_MS);
                }
            }
            if (!corps || corps.statut !== 'ok' || typeof corps.reponse !== 'string') return;
            if (controleur.signal.aborted || !(await attendre_libre(id))) return;
            const maintenant = await lire(id);
            if (!maintenant || maintenant.id !== dernier.id || maintenant.dernier_id !== dernier.dernier_id) return;
            await client.session.promptAsync({
                path: { id },
                body: {
                    model: { providerID: dernier.info.providerID, modelID: dernier.info.modelID },
                    parts: [{ type: 'text', text: corps.reponse }],
                },
            });
        } finally {
            if (en_attente.get(id) === controleur) en_attente.delete(id);
        }
    };

    const injecter = async (texte) => {
        for (let i = 0; i < 30; i++) {
            const { data: sessions } = await client.session.list();
            const cible = sessions
                ?.filter((s) => !s.parentID && !s.title?.startsWith('Agent '))
                .sort((a, b) => b.time.updated - a.time.updated)[0];
            if (cible) {
                const { data: etats } = await client.session.status();
                const etat = etats?.[cible.id]?.type;
                if (!etat || etat === 'idle') {
                    const { data: messages } = await client.session.messages({ path: { id: cible.id } });
                    const dernier = (messages || []).map((m) => m.info).filter((x) => x.role === 'assistant').at(-1);
                    const reponse = await client.session.promptAsync({
                        path: { id: cible.id },
                        body: {
                            model: dernier ? { providerID: dernier.providerID, modelID: dernier.modelID } : undefined,
                            parts: [{ type: 'text', text: texte }],
                        },
                    });
                    if (!reponse?.error) return true;
                }
            }
            await attendre(2000);
        }
        return false;
    };

    const boite = async () => {
        for (;;) {
            try {
                const reponse = await fetch(
                    `http://${HOTE}:${port}/boite?session=${encodeURIComponent(session)}`,
                    { headers: { 'X-Token': await jeton() } },
                );
                if (reponse.status === 200) {
                    const { message } = await reponse.json();
                    await injecter(message);
                } else if (reponse.status !== 204) {
                    await attendre(PAUSE_MS);
                }
            } catch {
                await attendre(PAUSE_MS);
            }
        }
    };

    if (process.env.RELAIS_BOITE !== '0') boite().catch(() => {});

    return {
        event: async ({ event }) => {
            if (event.type !== 'session.idle') return;
            relayer(event.properties.sessionID).catch(() => {});
        },
    };
};
