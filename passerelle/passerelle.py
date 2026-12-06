"""Passerelle VibeObs : une seule adresse (port 5000) pour toutes les UI locales.

Usage : python passerelle.py [--port 5000] [--routes routes.json] [--jeton]
Ecoute 127.0.0.1 uniquement ; le tunnel Cloudflare, lance par l'utilisateur, pointe dessus.
Acces : jeton obligatoire (fichier prive hors depot), transmis une fois par ?acces=<jeton> puis garde en cookie.
Arret : Ctrl+C dans la fenetre, ou fermer la fenetre. Aucune session ne la lance a la place de l'utilisateur.
"""

import argparse
import asyncio
import hashlib
import hmac
import html
import json
import secrets
import socket
import time
from collections import defaultdict
from pathlib import Path
from urllib.parse import parse_qsl, urlencode

from aiohttp import ClientSession, ClientTimeout, WSMsgType, web

ICI = Path(__file__).resolve().parent
FICHIER_JETON = Path.home() / "AppData" / "Local" / "VibeObs_prive" / "passerelle_jeton.txt"
FICHIER_ARTEFACTS = ICI / "artefacts.json"
COOKIE = "passerelle_acces"
PARAM = "acces"
ECHECS_MAX, FENETRE_ECHECS = 10, 300
SANS_TRANSMISSION = {"connection", "keep-alive", "proxy-authenticate", "proxy-authorization", "te", "trailers",
                     "transfer-encoding", "upgrade", "host", "content-length"}
echecs: dict[str, list[float]] = defaultdict(list)


def charger_jeton() -> str:
    if FICHIER_JETON.exists():
        return FICHIER_JETON.read_text(encoding="utf-8").strip()
    FICHIER_JETON.parent.mkdir(parents=True, exist_ok=True)
    jeton = secrets.token_urlsafe(32)
    FICHIER_JETON.write_text(jeton, encoding="utf-8")
    return jeton


def charger_routes(chemin: Path) -> list[dict]:
    routes = json.loads(chemin.read_text(encoding="utf-8"))["routes"]
    return sorted(routes, key=lambda r: len(r["prefixe"]), reverse=True)


def trouver_route(routes: list[dict], chemin: str) -> dict | None:
    for r in routes:
        p = r["prefixe"].rstrip("/")
        if p == "" or chemin == p or chemin.startswith(p + "/"):
            return r
    return None


def client(requete: web.Request) -> str:
    return requete.headers.get("CF-Connecting-IP") or requete.remote or "?"


def bloque(ip: str) -> bool:
    maintenant = time.time()
    echecs[ip] = [t for t in echecs[ip] if maintenant - t < FENETRE_ECHECS]
    return len(echecs[ip]) >= ECHECS_MAX


def jeton_valide(valeur: str | None, jeton: str) -> bool:
    return bool(valeur) and hmac.compare_digest(valeur.encode(), jeton.encode())


def disponible(route: dict) -> bool:
    if route.get("statique"):
        return (Path(route["dossier"]) / "index.html").is_file()
    return port_ouvert(route["port"])


def port_ouvert(port: int) -> bool:
    with socket.socket() as s:
        s.settimeout(0.3)
        return s.connect_ex(("127.0.0.1", port)) == 0


def cookies_sans_acces(entete: str) -> str:
    return "; ".join(c.strip() for c in entete.split(";") if c.strip() and not c.strip().startswith(COOKIE + "="))


def journaliser_refus(requete: web.Request, propose: str | None) -> None:
    ligne = (f"{time.strftime('%Y-%m-%d %H:%M:%S')} refus ip={client(requete)} chemin={requete.path} "
             f"cles={sorted(requete.query.keys())} acces_longueur={len(propose) if propose else 0} "
             f"cookie_present={COOKIE in requete.cookies}\n")
    with open(FICHIER_JETON.parent / "passerelle_refus.log", "a", encoding="utf-8") as f:
        f.write(ligne)


@web.middleware
async def acces(requete: web.Request, handler):
    ip, jeton = client(requete), requete.app["jeton"]
    if bloque(ip):
        return web.Response(status=429, text="Trop de tentatives, reessayer plus tard.")
    if jeton_valide(requete.cookies.get(COOKIE), jeton):
        return await handler(requete)
    propose = requete.query.get(PARAM)
    if propose and jeton_valide(propose, jeton):
        reste = [(k, v) for k, v in requete.query.items() if k != PARAM]
        cible = requete.path + ("?" + urlencode(reste) if reste else "")
        reponse = web.HTTPFound(cible)
        reponse.set_cookie(COOKIE, jeton, httponly=True, samesite="Strict", max_age=30 * 86400, path="/",
                           secure=requete.headers.get("X-Forwarded-Proto", requete.scheme) == "https")
        raise reponse
    echecs[ip].append(time.time())
    journaliser_refus(requete, propose)
    return web.Response(status=401, text="Acces refuse.")


def section_artefacts() -> str:
    try:
        donnees = json.loads(FICHIER_ARTEFACTS.read_text(encoding="utf-8"))
        artefacts = donnees["artefacts"]
    except (OSError, ValueError, KeyError):
        return ""

    def liens(liste: list) -> str:
        return "<ul>" + "".join(f'<li><a href="{html.escape(a["url"])}" target="_blank" rel="noopener noreferrer">'
                                f'{html.escape(a["titre"])}</a></li>' for a in liste) + "</ul>"

    epingles = [a for a in artefacts if a.get("epingle")]
    autres = [a for a in artefacts if not a.get("epingle")]
    texte = f"<h2>Artefacts épinglés <small>(liste du {html.escape(donnees.get('releve', '?'))})</small></h2>" + liens(epingles)
    if autres:
        texte += f"<details><summary>Autres artefacts ({len(autres)})</summary>{liens(autres)}</details>"
    return texte + "<p><small>Les artefacts s'ouvrent sur claude.ai : connexion requise sur le téléphone.</small></p>"


async def accueil(requete: web.Request) -> web.Response:
    if requete.headers.get("Upgrade", "").lower() == "websocket":
        return await relais(requete)
    if requete.path == "/" and "token" in requete.query:
        raise web.HTTPFound("/roberto/?" + requete.rel_url.raw_query_string)
    dispo = [r for r in requete.app["routes"] if not r.get("cache") and disponible(r)]
    lignes = [f'<li><a href="{html.escape(r["prefixe"].rstrip("/") + "/")}" data-prefixe="{html.escape(r["prefixe"])}">'
              f'{html.escape(r["nom"])}</a></li>' for r in sorted(dispo, key=lambda r: r["nom"].lower())]
    corps = "<ul>" + "".join(lignes) + "</ul>" if lignes else "<p>Aucune interface disponible pour le moment.</p>"
    page = ("<!DOCTYPE html><html lang='fr'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'><title>VibeObs</title>"
            "<style>:root{color-scheme:dark}body{font:20px system-ui;margin:20px;background:#161614;color:#efede6}ul{list-style:none;padding:0}"
            "li{margin:14px 0}a{display:block;padding:16px;border:1px solid #8884;border-radius:12px;"
            "text-decoration:none;color:inherit}h2{font-size:18px;margin-top:28px}small{color:#888;font-size:14px}"
            "summary{padding:12px 0;font-weight:600}</style></head>"
            "<body><h1>Interfaces disponibles</h1>" + corps + section_artefacts() + f'<script src="{CHEMIN_JS}"></script></body></html>')
    return web.Response(text=page, content_type="text/html", headers={"Cache-Control": "no-store"})


CHEMIN_CSS = "/_passerelle/menu.css"
CHEMIN_JS = "/_passerelle/menu.js"
FICHIER_JS = ICI / "menu.js"
CSS_MENU = """
.passerelle-menu{position:fixed!important;top:8px!important;right:8px!important;z-index:2147483647!important;
font:600 14px system-ui,sans-serif!important;color:#fff!important;text-align:left!important}
.passerelle-menu summary{list-style:none!important;cursor:pointer!important;background:#111c!important;color:#fff!important;
padding:8px 14px!important;border-radius:20px!important;display:block!important;text-align:center!important}
.passerelle-menu summary::-webkit-details-marker{display:none!important}
.passerelle-menu[open] summary{background:#000!important}
.passerelle-menu a{display:block!important;background:#000e!important;color:#fff!important;padding:12px 18px!important;
margin-top:4px!important;border-radius:12px!important;text-decoration:none!important;font:600 15px system-ui,sans-serif!important}
"""


def menu_html(routes: list[dict]) -> bytes:
    liens = ['<a href="/">Accueil</a>']
    for r in sorted(routes, key=lambda r: r["nom"].lower()):
        if not r.get("cache") and disponible(r):
            liens.append(f'<a href="{html.escape(r["prefixe"].rstrip("/") + "/")}" data-prefixe="{html.escape(r["prefixe"])}">'
                         f'{html.escape(r["nom"])}</a>')
    fond = next((r for r in routes if r["prefixe"] == "/"), None)
    racine = next((r["prefixe"] for r in routes if fond and not r.get("cache") and r.get("port") == fond.get("port")), "")
    return (f'<link rel="stylesheet" href="{CHEMIN_CSS}"><details class="passerelle-menu" data-racine="{html.escape(racine)}">'
            f'<summary>Interfaces</summary>{"".join(liens)}</details><script src="{CHEMIN_JS}"></script>').encode("utf-8")


def avec_menu(corps: bytes, routes: list[dict]) -> bytes:
    menu = menu_html(routes)
    bas = corps.lower().rfind(b"</body>")
    return corps[:bas] + menu + corps[bas:] if bas >= 0 else corps + menu


async def script_menu(requete: web.Request) -> web.Response:
    return web.Response(text=FICHIER_JS.read_text(encoding="utf-8"), content_type="application/javascript",
                        headers={"Cache-Control": "no-cache"})


async def feuille_menu(requete: web.Request) -> web.Response:
    return web.Response(text=CSS_MENU, content_type="text/css", headers={"Cache-Control": "no-cache"})


def entetes_amont(requete: web.Request, route: dict) -> dict:
    entetes = {k: v for k, v in requete.headers.items() if k.lower() not in SANS_TRANSMISSION}
    if "Cookie" in requete.headers:
        entetes["Cookie"] = cookies_sans_acces(requete.headers["Cookie"])
    entetes["Accept-Encoding"] = "identity"
    entetes["X-Forwarded-Prefix"] = route["prefixe"].rstrip("/")
    entetes["X-Forwarded-Proto"] = requete.headers.get("X-Forwarded-Proto", requete.scheme)
    entetes["X-Forwarded-Host"] = requete.host
    return entetes


def chemin_amont(requete: web.Request, route: dict) -> str:
    p = route["prefixe"].rstrip("/")
    chemin = requete.rel_url.path[len(p):] or "/"
    reste = [(k, v) for k, v in parse_qsl(requete.rel_url.raw_query_string, keep_blank_values=True) if k != PARAM]
    return chemin + ("?" + urlencode(reste) if reste else "")


async def relais_websocket(requete: web.Request, route: dict, url: str) -> web.WebSocketResponse:
    cote_client = web.WebSocketResponse()
    await cote_client.prepare(requete)
    sous = [p.strip() for p in requete.headers.get("Sec-WebSocket-Protocol", "").split(",") if p.strip()]
    envoyes = entetes_amont(requete, route)
    transmis = {k: v for k, v in envoyes.items()
                if k.lower() in ("cookie", "origin", "user-agent", "x-forwarded-prefix", "x-forwarded-proto", "x-forwarded-host")}
    async with requete.app["session"].ws_connect("ws://" + url, protocols=sous, headers=transmis) as amont:
        async def vers_amont():
            async for m in cote_client:
                if m.type == WSMsgType.TEXT:
                    await amont.send_str(m.data)
                elif m.type == WSMsgType.BINARY:
                    await amont.send_bytes(m.data)
                else:
                    break
            await amont.close()

        async def vers_client():
            async for m in amont:
                if m.type == WSMsgType.TEXT:
                    await cote_client.send_str(m.data)
                elif m.type == WSMsgType.BINARY:
                    await cote_client.send_bytes(m.data)
                else:
                    break
            await cote_client.close()

        await asyncio.wait([asyncio.create_task(vers_amont()), asyncio.create_task(vers_client())],
                           return_when=asyncio.FIRST_COMPLETED)
    return cote_client


EXTENSIONS_STATIQUES = {".html": "text/html; charset=utf-8", ".js": "application/javascript; charset=utf-8",
                        ".css": "text/css; charset=utf-8", ".json": "application/json; charset=utf-8",
                        ".png": "image/png", ".svg": "image/svg+xml", ".ico": "image/x-icon", ".txt": "text/plain; charset=utf-8"}
TAILLE_STATIQUE_MAX = 5 * 1024 * 1024
LECTURES_AUTORISEES = ("/vibeobs/api/quotas",)


def csp_statique(requete: web.Request, route: dict) -> str:
    origine = f"{requete.headers.get('X-Forwarded-Proto', requete.scheme)}://{requete.host}"
    sources = " ".join([origine + route["prefixe"].rstrip("/") + "/"] + [origine + c for c in LECTURES_AUTORISEES])
    return ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
            f"connect-src {sources}; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")


async def servir_statique(requete: web.Request, route: dict) -> web.Response:
    if requete.method not in ("GET", "HEAD"):
        return web.Response(status=405, text="Lecture seule.")
    base = Path(route["dossier"]).resolve()
    relatif = requete.rel_url.path[len(route["prefixe"].rstrip("/")):].lstrip("/")
    cible = (base / (relatif or "index.html")).resolve()
    if cible.is_dir():
        cible = cible / "index.html"
    if base not in cible.parents or not cible.is_file() or cible.suffix.lower() not in EXTENSIONS_STATIQUES             or cible.name.startswith(".") or cible.stat().st_size > TAILLE_STATIQUE_MAX:
        return web.Response(status=404, text="Introuvable.")
    info = cible.stat()
    etag = f'"{info.st_mtime_ns:x}-{info.st_size:x}"'
    entetes = {"ETag": etag, "Cache-Control": "no-cache", "X-Content-Type-Options": "nosniff",
               "Content-Security-Policy": csp_statique(requete, route), "Referrer-Policy": "no-referrer"}
    corps = cible.read_bytes()
    if cible.suffix.lower() == ".html":
        corps = avec_menu(corps, requete.app["routes"])
        entetes["ETag"] = '"' + hashlib.sha1(corps).hexdigest()[:20] + '"'
    if requete.headers.get("If-None-Match") == entetes["ETag"]:
        return web.Response(status=304, headers=entetes)
    return web.Response(body=corps, headers={**entetes, "Content-Type": EXTENSIONS_STATIQUES[cible.suffix.lower()]})


async def relais(requete: web.Request) -> web.StreamResponse:
    route = trouver_route(requete.app["routes"], requete.rel_url.path)
    if route is None:
        return web.Response(status=404, text="Introuvable.")
    prefixe = route["prefixe"].rstrip("/")
    if prefixe and requete.rel_url.path == prefixe:
        raise web.HTTPFound(prefixe + "/")
    if route.get("statique"):
        return await servir_statique(requete, route)
    url = f"127.0.0.1:{route['port']}{chemin_amont(requete, route)}"
    try:
        if requete.headers.get("Upgrade", "").lower() == "websocket":
            return await relais_websocket(requete, route, url)
        corps = await requete.read()
        async with requete.app["session"].request(requete.method, "http://" + url, headers=entetes_amont(requete, route),
                                                  data=corps or None, allow_redirects=False) as amont:
            if (requete.method == "GET" and amont.status not in (204, 304) and amont.status // 100 != 3
                    and amont.headers.get("Content-Type", "").lower().startswith("text/html")):
                corps_html = avec_menu(await amont.read(), requete.app["routes"])
                entetes = {k: v for k, v in amont.headers.items() if k.lower() not in SANS_TRANSMISSION}
                return web.Response(status=amont.status, body=corps_html, headers=entetes)
            sortie = web.StreamResponse(status=amont.status)
            for k, v in amont.headers.items():
                if k.lower() in SANS_TRANSMISSION:
                    continue
                if k.lower() == "location" and v.startswith("/"):
                    v = prefixe + v
                sortie.headers.add(k, v)
            await sortie.prepare(requete)
            async for morceau in amont.content.iter_chunked(65536):
                await sortie.write(morceau)
            await sortie.write_eof()
            return sortie
    except OSError:
        return web.Response(status=502, text=f"{route['nom']} est arretee (port interne {route['port']}).")


async def demarrer(app: web.Application):
    app["session"] = ClientSession(timeout=ClientTimeout(total=None, connect=5), auto_decompress=False)


async def arreter(app: web.Application):
    await app["session"].close()


def main() -> None:
    lecture = argparse.ArgumentParser()
    lecture.add_argument("--port", type=int, default=5000)
    lecture.add_argument("--routes", type=Path, default=ICI / "routes.json")
    lecture.add_argument("--jeton", action="store_true", help="affiche l'adresse d'acces avec le jeton, puis quitte")
    options = lecture.parse_args()
    jeton = charger_jeton()
    if options.jeton:
        print(f"http://127.0.0.1:{options.port}/home?{PARAM}={jeton}")
        return
    app = web.Application(middlewares=[acces])
    app["jeton"], app["routes"] = jeton, charger_routes(options.routes)
    app.router.add_get("/home", accueil)
    app.router.add_get("/", accueil)
    app.router.add_get(CHEMIN_CSS, feuille_menu)
    app.router.add_get(CHEMIN_JS, script_menu)
    app.router.add_route("*", "/{tail:.*}", relais)
    app.on_startup.append(demarrer)
    app.on_cleanup.append(arreter)
    print(f"Passerelle sur 127.0.0.1:{options.port} - Ctrl+C pour arreter.")
    web.run_app(app, host="127.0.0.1", port=options.port, print=None)


if __name__ == "__main__":
    main()
