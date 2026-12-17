import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

GRAVITES = ['info', 'basse', 'moyenne', 'haute', 'critique']
SOURCES_A_FAIRE = ['acceleration_journal.jsonl', '_archives/local/tableau_de_bord/limite.json', '_contexte/nuit/notes.jsonl', '_contexte/nuit/demandes_correction.jsonl', '_contexte/nuit/lancement.json', '_contexte/nuit/synthese.json', '_contexte/nuit/*_rapport.md', '_contexte/maintenance/rapports/*.md', '_contexte/revues_agy/*.md', '_contexte/journal_session.md', '_codex/file/*.resultat', '_codex/runs/*/rapport.md', '%LOCALAPPDATA%/VibeObs_prive/garde.log', 'veille_etat.json', 'nuit_etat.json', 'revue_agy.json']
MOTIF_SECRET = re.compile(r'''(?i)\b(api[_-]?key|token|jeton|secret|password|mot[_ -]?de[_ -]?passe)(["']?\s*[=:]\s*["']?)([^\s,;"']+)''')
MOTIF_JETON = re.compile(r'\b(?:sk|ghp|github_pat)[_-][A-Za-z0-9_-]{12,}\b')
MOTIF_VARIABLE = re.compile(r'(?i)\b\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:\d{2})?)?|\b\d{1,2}:\d{2}(?::\d{2})?|\bpid\s*[=:]?\s*\d+|\b\d+(?:[.,]\d+)?\s*%|(?:[A-Z]:[\\/]|/)(?:[^\s]*[\\/])?(?:tmp|temp)[\\/][^\s]*')


def masquer(message):
    return MOTIF_JETON.sub('[masqué]', MOTIF_SECRET.sub(lambda m: m.group(1) + m.group(2) + '[masqué]', str(message)))[:300]


def cle_stable(message):
    return ' '.join(MOTIF_VARIABLE.sub(' ', masquer(message)).casefold().split())


def empreinte(source, type_, cle):
    contenu = json.dumps([source, type_, cle_stable(cle)], ensure_ascii=False, separators=(',', ':'))
    return hashlib.sha256(contenu.encode('utf-8')).hexdigest()


def lire_json(chemin, erreurs, jsonl=False):
    try:
        texte = chemin.read_text(encoding='utf-8')
        if not texte.strip():
            raise ValueError('vide')
        if jsonl:
            return [json.loads(ligne) for ligne in texte.splitlines() if ligne.strip()]
        return json.loads(texte)
    except (OSError, UnicodeError, ValueError) as exc:
        erreurs.append(masquer(f'Source illisible : {chemin} ({type(exc).__name__})'))
        return [] if jsonl else {}


def quota(service, niveau, date=''):
    niveau = str(niveau or '').upper()
    if niveau in ('', 'NORMAL', 'OK', 'NONE'):
        return None
    return {'source': 'quotas', 'type': 'niveau', 'cle': f'{service} {niveau}', 'titre': f'Quota {service} : {niveau}', 'date': date, 'gravite': 'haute' if niveau in ('BLOQUE', 'ARRETER', 'ARRET_TOTAL', 'ECHEC') else 'moyenne'}


def lire_quotas(etat, historique, erreurs):
    donnees = lire_json(etat, erreurs)
    services = donnees.get('services', {}) if isinstance(donnees, dict) else {}
    resultats = []
    if isinstance(services, dict):
        for nom, valeur in services.items():
            if isinstance(valeur, dict):
                resultats.append(quota(nom, valeur.get('niveau'), donnees.get('releve', '')))
    for valeur in lire_json(historique, erreurs, True):
        if isinstance(valeur, dict):
            resultats.append(quota(valeur.get('service', 'inconnu'), valeur.get('vers'), valeur.get('date', '')))
    return [x for x in resultats if x]


def lire_maintenance(chemin, erreurs):
    valeur = lire_json(chemin, erreurs)
    if not isinstance(valeur, dict):
        return []
    statut = str(valeur.get('statut', valeur.get('etat', ''))).lower()
    if statut not in ('bloque', 'bloqué', 'erreur', 'echec', 'échec', 'suspendu'):
        return []
    titre = f'Maintenance : {statut} {valeur.get("raison", "")}'
    return [{'source': 'maintenance', 'type': 'etat', 'cle': titre, 'titre': titre, 'date': valeur.get('date', ''), 'gravite': 'moyenne'}]


def lire_securite(chemin, erreurs):
    valeur = lire_json(chemin, erreurs)
    elements = valeur if isinstance(valeur, list) else valeur.get('alertes', valeur.get('resultats', valeur.get('ecarts', []))) if isinstance(valeur, dict) else []
    if not isinstance(elements, list):
        return []
    sortie = []
    for element in elements:
        if isinstance(element, dict):
            titre = ' '.join(str(element.get(k, '')) for k in ('chemin', 'ligne', 'regle', 'texte')).strip()
        else:
            titre = str(element)
        if titre:
            sortie.append({'source': 'securite', 'type': 'detection', 'cle': titre, 'titre': titre, 'gravite': 'haute'})
    return sortie


def lire_agents(chemin, erreurs):
    valeur = lire_json(chemin, erreurs)
    agents = valeur if isinstance(valeur, list) else valeur.get('agents', []) if isinstance(valeur, dict) else []
    if isinstance(agents, dict):
        agents = [dict(v, id=k) for k, v in agents.items() if isinstance(v, dict)]
    if not isinstance(agents, list):
        return []
    sortie = []
    for agent in agents:
        if isinstance(agent, dict) and str(agent.get('statut', '')).lower() in ('bloque', 'bloqué', 'en_attente', 'attente_utilisateur', 'en_retard'):
            titre = f"Agent {agent.get('id', agent.get('nom', 'inconnu'))} : {agent.get('statut')}"
            sortie.append({'source': 'agents', 'type': 'statut', 'cle': titre, 'titre': titre, 'date': agent.get('maj', ''), 'gravite': 'moyenne'})
    return sortie


def lire_drapeaux(racine, codex, erreurs):
    sortie = []
    for dossier in (racine / 'scripts', codex):
        try:
            for chemin in sorted(dossier.iterdir()):
                if chemin.is_file() and (chemin.name.endswith('.flag') or chemin.name.startswith('STOP_')):
                    sortie.append({'source': 'drapeaux', 'type': 'drapeau', 'cle': chemin.name, 'titre': f'Drapeau actif : {chemin.name}', 'gravite': 'haute'})
        except OSError as exc:
            erreurs.append(masquer(f'Source illisible : {dossier} ({type(exc).__name__})'))
    return sortie


def maintenant():
    return datetime.now(timezone.utc).isoformat()


def date_utc(texte):
    try:
        date = datetime.fromisoformat(str(texte).replace('Z', '+00:00'))
        return date.replace(tzinfo=timezone.utc) if date.tzinfo is None else date.astimezone(timezone.utc)
    except (ValueError, TypeError):
        return None


def atomique(chemin, valeur, sauvegarde=True):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    temporaire = chemin.with_suffix(chemin.suffix + '.tmp')
    temporaire.write_text(json.dumps(valeur, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if sauvegarde and chemin.exists():
        shutil.copyfile(chemin, chemin.with_suffix(chemin.suffix + '.bak'))
    os.replace(temporaire, chemin)


class Centre:
    def __init__(self, racine, codex):
        self.racine, self.codex = Path(racine), Path(codex)
        self.dossier = self.racine / '_contexte' / 'alertes'
        self.registre = self.dossier / 'incidents.json'
        self.journal = self.dossier / 'journal.jsonl'
        self.incidents = self.charger()

    def charger(self):
        if not self.registre.exists():
            return []
        for chemin in (self.registre, self.registre.with_suffix('.json.bak')):
            try:
                valeur = json.loads(chemin.read_text(encoding='utf-8'))
                if isinstance(valeur, list) and all(isinstance(x, dict) for x in valeur):
                    return valeur
            except (OSError, UnicodeError, ValueError):
                pass
        raise ValueError('Registre et sauvegarde illisibles')

    def enregistrer(self):
        # Ne pas remplacer une sauvegarde saine par un registre corrompu.
        if self.registre.exists():
            try:
                json.loads(self.registre.read_text(encoding='utf-8'))
            except (OSError, UnicodeError, ValueError):
                atomique(self.registre, self.incidents, False)
                return
        atomique(self.registre, self.incidents)

    def tracer(self, action, incident, date):
        self.dossier.mkdir(parents=True, exist_ok=True)
        with self.journal.open('a', encoding='utf-8') as f:
            f.write(json.dumps({'date': date, 'action': action, 'empreinte': incident['empreinte'], 'etat': incident['etat'], 'gravite': incident['gravite'], 'note': masquer(incident.get('note', ''))}, ensure_ascii=False) + '\n')

    def collecter(self, date=None):
        date = date or maintenant()
        erreurs = []
        alertes = lire_quotas(self.codex / 'quotas_etat.json', self.codex / 'quotas_historique.jsonl', erreurs)
        alertes += lire_maintenance(self.racine / '_contexte/maintenance/etat.json', erreurs)
        alertes += lire_securite(self.racine / '_codex/runs/detecteur_securite.json', erreurs)
        alertes += lire_agents(self.racine / '_contexte/agents/registre.json', erreurs)
        alertes += lire_drapeaux(self.racine, self.codex, erreurs)
        existants = {i['empreinte']: i for i in self.incidents}
        vus = set()
        compte = {'nouveaux': 0, 'recurrents': 0, 'regressions': 0, 'sources_illisibles': erreurs}
        for alerte in alertes:
            identifiant = empreinte(alerte['source'], alerte['type'], alerte['cle'])
            if identifiant in vus:
                continue
            vus.add(identifiant)
            titre = masquer(alerte['titre'])
            incident = existants.get(identifiant)
            if incident is None:
                incident = {'empreinte': identifiant, 'source': masquer(alerte['source']), 'type': masquer(alerte['type']), 'gravite': alerte.get('gravite', 'info'), 'titre': titre, 'premiere_vue': date, 'derniere_vue': date, 'occurrences': 1, 'jours_distincts': [date[:10]], 'etat': 'ouvert', 'note': '', 'corrige_le': None, 'regression': False, 'exemples': [titre], 'recurrence_signalee': False, 'derniere_date_source': str(alerte.get('date') or '')}
                self.incidents.append(incident)
                compte['nouveaux'] += 1
                self.tracer('nouvel incident', incident, date)
                continue
            incident['derniere_vue'] = date
            # Une occurrence = un fait nouveau, pas une collecte de plus : date propre à la source si elle
            # existe et qu'elle a avancé, sinon un jour nouveau. Relancer la collecte ne gonfle donc rien.
            jour_nouveau = date[:10] not in incident['jours_distincts']
            date_source = str(alerte.get('date') or '')
            if date_source:
                fait_nouveau = date_source > incident.get('derniere_date_source', '')
                if fait_nouveau:
                    incident['derniere_date_source'] = date_source
            else:
                fait_nouveau = jour_nouveau
            if fait_nouveau:
                incident['occurrences'] += 1
            if jour_nouveau:
                incident['jours_distincts'].append(date[:10])
            if titre not in incident['exemples'] and len(incident['exemples']) < 3:
                incident['exemples'].append(titre)
            if incident['etat'] == 'corrige' and date_utc(date) and date_utc(incident.get('corrige_le')) and date_utc(date) > date_utc(incident['corrige_le']):
                incident['etat'], incident['regression'] = 'ouvert', True
                incident['gravite'] = GRAVITES[min(GRAVITES.index(incident['gravite']) + 1, 4)]
                compte['regressions'] += 1
                self.tracer('regression', incident, date)
            if not incident.get('recurrence_signalee') and (len(incident['jours_distincts']) >= 3 or incident['occurrences'] >= 10):
                rang = GRAVITES.index(incident['gravite'])
                incident['gravite'] = GRAVITES[min(rang + 1, 3)] if rang < 3 else incident['gravite']
                incident['recurrence_signalee'] = True
                compte['recurrents'] += 1
                self.tracer('recurrence', incident, date)
        self.enregistrer()
        return compte

    def trouver(self, prefixe):
        resultat = [i for i in self.incidents if i['empreinte'].startswith(prefixe)]
        if len(resultat) != 1:
            raise ValueError('Empreinte absente ou ambiguë')
        return resultat[0]

    def marquer(self, prefixe, etat, note='', date=None):
        date = date or maintenant()
        incident = self.trouver(prefixe)
        incident['etat'], incident['note'] = etat, masquer(note)
        incident['corrige_le'] = date if etat == 'corrige' else None
        self.tracer('changement état', incident, date)
        self.enregistrer()

    def purger(self, jours, simuler=False, date=None):
        limite = (date_utc(date or maintenant()) - timedelta(days=jours))
        candidats = [i for i in self.incidents if i['etat'] in ('corrige', 'accepte') and date_utc(i.get('corrige_le') or i['derniere_vue']) and date_utc(i.get('corrige_le') or i['derniere_vue']) < limite]
        if candidats and not simuler:
            archive = self.dossier / 'archives' / ((date or maintenant())[:7] + '.json')
            if archive.exists():
                anciens = json.loads(archive.read_text(encoding='utf-8'))
                if not isinstance(anciens, list):
                    raise ValueError('Archive invalide')
            else:
                anciens = []
            atomique(archive, anciens + candidats)
            ids = {i['empreinte'] for i in candidats}
            self.incidents = [i for i in self.incidents if i['empreinte'] not in ids]
            self.enregistrer()
        return candidats


def main(argv=None):
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser(description="Centre d'alertes")
    p.add_argument('--racine', default=str(Path(__file__).resolve().parent.parent))
    p.add_argument('--dossier-codex', default=str(Path.home() / '.codex'))
    commandes = p.add_subparsers(dest='commande', required=True)
    c = commandes.add_parser('collecter'); c.add_argument('--json', action='store_true')
    c = commandes.add_parser('lister'); c.add_argument('--etat'); c.add_argument('--gravite'); c.add_argument('--json', action='store_true')
    c = commandes.add_parser('detail'); c.add_argument('empreinte')
    c = commandes.add_parser('marquer'); c.add_argument('empreinte'); c.add_argument('etat', choices=['corrige', 'accepte', 'pris_en_charge', 'ouvert']); c.add_argument('--note', default='')
    c = commandes.add_parser('bilan'); c.add_argument('--jours', type=int, default=30)
    c = commandes.add_parser('purger'); c.add_argument('--jours', type=int, required=True); c.add_argument('--simuler', action='store_true')
    args = p.parse_args(argv)
    try:
        centre = Centre(args.racine, args.dossier_codex)
        if args.commande == 'collecter':
            resultat = centre.collecter()
            if args.json:
                print(json.dumps(resultat, ensure_ascii=False))
            else:
                print(f"Nouveaux : {resultat['nouveaux']} ; récurrents : {resultat['recurrents']} ; régressions : {resultat['regressions']}")
                for erreur in resultat['sources_illisibles'][:10]:
                    print(erreur)
                if len(resultat['sources_illisibles']) > 10:
                    print(f"Autres sources illisibles : {len(resultat['sources_illisibles']) - 10}")
            return 2 if any(i['etat'] == 'ouvert' and (i['gravite'] == 'critique' or i['regression']) for i in centre.incidents) else 0
        if args.commande == 'lister':
            resultat = [i for i in centre.incidents if (not args.etat or i['etat'] == args.etat) and (not args.gravite or i['gravite'] == args.gravite)]
            print(json.dumps(resultat, ensure_ascii=False, indent=2) if args.json else '\n'.join(f"{i['empreinte'][:8]} {i['etat']} {i['gravite']} {i['titre']}" for i in resultat))
        elif args.commande == 'detail':
            print(json.dumps(centre.trouver(args.empreinte), ensure_ascii=False, indent=2))
        elif args.commande == 'marquer':
            centre.marquer(args.empreinte, args.etat, args.note)
            print('Incident mis à jour')
        elif args.commande == 'purger':
            if args.jours < 0: raise ValueError('Le nombre de jours doit être positif')
            print(json.dumps(centre.purger(args.jours, args.simuler), ensure_ascii=False, indent=2))
        elif args.commande == 'bilan':
            if args.jours < 0: raise ValueError('Le nombre de jours doit être positif')
            limite = datetime.now(timezone.utc) - timedelta(days=args.jours)
            incidents = [i for i in centre.incidents if date_utc(i['derniere_vue']) and date_utc(i['derniere_vue']) >= limite]
            corrections = [(date_utc(i['corrige_le']) - date_utc(i['premiere_vue'])).total_seconds() / 86400 for i in incidents if date_utc(i.get('corrige_le')) and date_utc(i['premiere_vue'])]
            bilan = {'gravites': {g: sum(i['gravite'] == g for i in incidents) for g in GRAVITES}, 'sources': {s: sum(i['source'] == s for i in incidents) for s in sorted({i['source'] for i in incidents})}, 'plus_recurrents': sorted(incidents, key=lambda i: i['occurrences'], reverse=True)[:5], 'delai_moyen_correction_jours': sum(corrections) / len(corrections) if corrections else None, 'regressions': sum(bool(i['regression']) for i in incidents)}
            print(json.dumps(bilan, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(masquer(f'Erreur : {exc}'), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
