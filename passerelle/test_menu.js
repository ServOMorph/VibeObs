const fs = require('fs');
const assert = require('assert');
const code = fs.readFileSync(__dirname + '/menu.js', 'utf8');

function lancer(chemin, recherche, stockage, session) {
  const ecouteurs = {};
  const liens = ['/roberto', '/vibeobs', '/vertia'].map(p => {
    const attrs = {'data-prefixe': p, href: p + '/'};
    return {getAttribute: k => attrs[k], setAttribute: (k, v) => { attrs[k] = v; }, addEventListener: () => {}, attrs};
  });
  const details = {getAttribute: () => '/roberto'};
  const defilements = [];
  const fenetre = {
    location: {pathname: chemin, search: recherche, hash: ''}, scrollY: 120,
    scrollTo: (x, y) => defilements.push(y), addEventListener: (n, f) => { ecouteurs[n] = f; },
  };
  const doc = {
    querySelector: () => details, querySelectorAll: () => liens, hidden: false, addEventListener: () => {},
  };
  const local = {getItem: k => (k in stockage ? stockage[k] : null), setItem: (k, v) => { stockage[k] = v; }};
  const sess = {getItem: k => (k in session ? session[k] : null), setItem: (k, v) => { session[k] = v; }, removeItem: k => { delete session[k]; }};
  const delais = [];
  new Function('window', 'document', 'location', 'localStorage', 'sessionStorage', 'setTimeout', 'URLSearchParams', 'Array', code)(
    fenetre, doc, fenetre.location, local, sess, (f, d) => { delais.push([d, f]); return 1; }, URLSearchParams, Array);
  return {liens, ecouteurs, defilements, delais, fenetre};
}

let stockage = {'passerelle:ui:/vertia': JSON.stringify({url: '/vertia/galerie?p=2', y: 300, t: 1})};
let session = {};
let r = lancer('/vibeobs/page', '?token=secret&k=1&acces=zzz', stockage, session);
assert.strictEqual(r.liens[2].attrs.href, '/vertia/galerie?p=2', 'lien VertIA vers le dernier ecran');
assert.strictEqual(r.liens[0].attrs.href, '/roberto/', 'Roberto sans etat : lien inchange');
r.ecouteurs.pagehide();
const sauve = JSON.parse(stockage['passerelle:ui:/vibeobs']);
assert.strictEqual(sauve.url, '/vibeobs/page?k=1', 'jetons retires de l\'URL sauvee');
assert.strictEqual(sauve.y, 120);

session = {'passerelle:restaurer': JSON.stringify({url: '/vertia/galerie?p=2', y: 300})};
r = lancer('/vertia/galerie', '?p=2', stockage, session);
r.delais.filter(d => d[0] <= 1800).forEach(d => d[1]());
assert.ok(r.defilements.includes(300), 'defilement restaure');
assert.ok(!('passerelle:restaurer' in session), 'drapeau consomme');

stockage = {};
r = lancer('/foo', '', stockage, {});
r.ecouteurs.pagehide();
assert.ok('passerelle:ui:/roberto' in stockage, 'chemin racine rattache a Roberto');
r = lancer('/', '', stockage = {}, {});
r.ecouteurs.pagehide();
assert.deepStrictEqual(Object.keys(stockage), [], 'accueil non sauvegarde');
console.log('tests menu.js : ok');
