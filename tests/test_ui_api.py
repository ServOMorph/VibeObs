import json
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

import pytest
import run_ui


def test_roadmap_toutes_sections(tmp_path, monkeypatch):
    fichier = tmp_path / 'roadmap_dynamique.md'
    fichier.write_text("## Boîte d'entrée\n- Entrée\n## En cours\n- En cours\n## À faire (par priorité)\n- À faire\n## En attente de moi\n- Attente\n## Terminé (archive)\n- Terminé\n", encoding='utf-8')
    monkeypatch.setattr(run_ui, 'ROADMAP', fichier)
    sections = run_ui.roadmap()
    assert all(len(items) == 1 for items in sections.values())
    assert len(sections) == 5


@pytest.fixture
def serveur(tmp_path, monkeypatch):
    roadmap = tmp_path / 'roadmap.md'
    roadmap.write_text('## En cours\n1. **Tâche** suite\n## En attente de moi\n- Décision\n', encoding='utf-8')
    dossier = tmp_path / 'file'
    dossier.mkdir()
    (dossier / 'a.md').write_text('demande', encoding='utf-8')
    (dossier / 'b.lance').write_text('', encoding='utf-8')
    (dossier / 'c.resultat').write_text(json.dumps({'executant': 'codex', 'code': 0, 'duree': 2}), encoding='utf-8')
    detecteur = tmp_path / 'securite.json'
    detecteur.write_text('{"etat":"ok"}', encoding='utf-8')
    journal = tmp_path / 'journal.jsonl'
    journal.write_text('{"test":1}\n', encoding='utf-8')
    maintenance = tmp_path / 'maintenance'
    maintenance.mkdir()
    (maintenance / 'etat.json').write_text(json.dumps({'projets': {'kit': {'date': '2026-12-12', 'statut': 'fait', 'constats': 2, 'rapport': 'r.md'}, 'autre': {'feu_vert': '2026-12-12'}}, 'tour_fini': '2026-12-12'}), encoding='utf-8')
    monkeypatch.setattr(run_ui.veille_ram, 'memoire', lambda: (16000, 2000))
    monkeypatch.setattr(run_ui.veille_ram, 'processus', lambda: [(f'p{i}.exe', 1, 1000 - i) for i in range(12)])
    for nom, valeur in {'DOSSIER_MAINTENANCE': maintenance, 'ROADMAP': roadmap, 'FILE_DELEGATIONS': dossier, 'DETECTEUR': detecteur, 'JOURNAL_DEMANDES': journal, 'BLOCAGE_DELEGATION': tmp_path / 'blocage', 'BLOCAGE_OPENCODE': tmp_path / 'opencode', 'STOP_VEILLE': tmp_path / 'stop'}.items():
        monkeypatch.setattr(run_ui, nom, valeur)
    serveur = ThreadingHTTPServer(('127.0.0.1', 0), run_ui.Gestionnaire)
    thread = threading.Thread(target=serveur.serve_forever, daemon=True)
    thread.start()
    yield serveur.server_port
    serveur.shutdown()
    thread.join()
    serveur.server_close()


@pytest.mark.parametrize('route,cle', [('roadmap', 'En cours'), ('delegations', 'en_file'), ('verrous', 'delegation'), ('securite', 'contenu'), ('ram', 'programmes'), ('maintenance', 'projets')])
def test_routes(serveur, route, cle):
    connexion = HTTPConnection('127.0.0.1', serveur)
    connexion.request('GET', '/api/' + route, headers={'Host': 'localhost'})
    reponse = connexion.getresponse()
    assert reponse.status == 200
    data = json.loads(reponse.read())
    assert cle in data
    if route == 'roadmap':
        assert data[cle][0]['titre'] == 'Tâche'
    elif route == 'delegations':
        assert len(data['en_file']) == len(data['en_cours']) == len(data['resultats']) == len(data['journal']) == 1
    elif route == 'securite':
        assert data['contenu'] == {'etat': 'ok'} and data['date']
    elif route == 'ram':
        assert (data['total_mo'], data['disponible_mo'], data['seuil_mo'], data['etat']) == (16000, 2000, 3200, 'alerte')
        assert data['pourcent_utilise'] == 87.5 and len(data['programmes']) == 10
        assert data['programmes'][0] == {'nom': 'p0.exe', 'instances': 1, 'mo': 1000}
    elif route == 'maintenance':
        assert data['tour_fini'] == '2026-12-12'
        assert data['projets'][0] == {'projet': 'kit', 'date': '2026-12-12', 'statut': 'fait', 'constats': 2, 'rapport': 'r.md'}
        assert data['projets'][1]['statut'] is None
    connexion.close()
    connexion = HTTPConnection('127.0.0.1', serveur)
    connexion.request('GET', '/api/' + route, headers={'Host': 'exemple.fr'})
    reponse = connexion.getresponse()
    assert reponse.status == 403
    reponse.read()
    connexion.close()


def test_option_racine(tmp_path):
    import socket
    import subprocess
    import sys
    import time

    (tmp_path / 'roadmap_dynamique.md').write_text('## En cours\n- **Depuis la racine**\n', encoding='utf-8')
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    processus = subprocess.Popen([sys.executable, str(run_ui.RACINE / 'run_ui.py'), '--racine', str(tmp_path), '--port', str(port)])
    try:
        for _ in range(100):
            try:
                connexion = HTTPConnection('127.0.0.1', port, timeout=1)
                connexion.request('GET', '/api/roadmap')
                reponse = connexion.getresponse()
                assert json.loads(reponse.read())['En cours'][0]['titre'] == 'Depuis la racine'
                connexion.close()
                break
            except OSError:
                time.sleep(0.05)
        else:
            pytest.fail('Serveur non démarré')
    finally:
        processus.terminate()
        processus.wait(timeout=5)


def test_titre_exclut_services_bloques():
    import shutil
    import subprocess

    node = shutil.which('node')
    if not node:
        pytest.skip('Node.js indisponible')
    page = (run_ui.RACINE / 'ui' / 'index.html').read_text(encoding='utf-8')
    fonction = page.split('function mesuresActives(q)', 1)[1].split('\nfunction niveau', 1)[0]
    script = "const mesuresActives = function(q)" + fonction + "\n" + """
const q={services:[
  {nom:'agy',niveau:'BLOQUE',fenetres:[{pourcent:100,ignoree:false}]},
  {nom:'claude',niveau:'NORMAL',fenetres:[{pourcent:99,ignoree:true},{pourcent:14,ignoree:false}]}
]};
const m=mesuresActives(q);
if(m.length!==1 || m[0].service.nom!=='claude' || m[0].f.pourcent!==14) process.exit(1);
"""
    subprocess.run([node, '-e', script], check=True)
