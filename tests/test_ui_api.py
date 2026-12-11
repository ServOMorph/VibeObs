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
    for nom, valeur in {'ROADMAP': roadmap, 'FILE_DELEGATIONS': dossier, 'DETECTEUR': detecteur, 'JOURNAL_DEMANDES': journal, 'BLOCAGE_DELEGATION': tmp_path / 'blocage', 'BLOCAGE_OPENCODE': tmp_path / 'opencode', 'STOP_VEILLE': tmp_path / 'stop'}.items():
        monkeypatch.setattr(run_ui, nom, valeur)
    serveur = ThreadingHTTPServer(('127.0.0.1', 0), run_ui.Gestionnaire)
    thread = threading.Thread(target=serveur.serve_forever, daemon=True)
    thread.start()
    yield serveur.server_port
    serveur.shutdown()
    thread.join()
    serveur.server_close()


@pytest.mark.parametrize('route,cle', [('roadmap', 'En cours'), ('delegations', 'en_file'), ('verrous', 'delegation'), ('securite', 'contenu')])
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
    connexion.close()
    connexion = HTTPConnection('127.0.0.1', serveur)
    connexion.request('GET', '/api/' + route, headers={'Host': 'exemple.fr'})
    reponse = connexion.getresponse()
    assert reponse.status == 403
    reponse.read()
    connexion.close()
