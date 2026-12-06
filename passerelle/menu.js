(function () {
  var PREFIXE = 'passerelle:ui:';
  var FLAG = 'passerelle:restaurer';
  var menu = document.querySelector('.passerelle-menu');
  var racine = menu ? menu.getAttribute('data-racine') : null;
  var liens = Array.prototype.slice.call(document.querySelectorAll('a[data-prefixe]'));
  var prefixes = liens.map(function (a) { return a.getAttribute('data-prefixe'); })
    .filter(function (p) { return p && p !== '/'; })
    .sort(function (a, b) { return b.length - a.length; });

  function interface_courante() {
    var chemin = location.pathname;
    for (var i = 0; i < prefixes.length; i++) {
      var p = prefixes[i].replace(/\/$/, '');
      if (chemin === p || chemin.indexOf(p + '/') === 0) return p;
    }
    return racine && chemin !== '/' && chemin.indexOf('/_passerelle/') !== 0 ? racine.replace(/\/$/, '') : null;
  }

  function url_propre() {
    var q = new URLSearchParams(location.search);
    q.delete('acces');
    q.delete('token');
    var texte = q.toString();
    return location.pathname + (texte ? '?' + texte : '') + location.hash;
  }

  var courante = interface_courante();

  function sauver() {
    if (!courante) return;
    try {
      localStorage.setItem(PREFIXE + courante, JSON.stringify({url: url_propre(), y: window.scrollY || 0, t: Date.now()}));
    } catch (e) {}
  }

  function lire(prefixe) {
    try { return JSON.parse(localStorage.getItem(PREFIXE + prefixe.replace(/\/$/, ''))); } catch (e) { return null; }
  }

  liens.forEach(function (a) {
    var p = a.getAttribute('data-prefixe').replace(/\/$/, '');
    if (!p || p === courante) return;
    var etat = lire(p);
    if (etat && etat.url) {
      a.setAttribute('href', etat.url);
      a.addEventListener('click', function () {
        try { sessionStorage.setItem(FLAG, JSON.stringify({url: etat.url, y: etat.y})); } catch (e) {}
      });
    }
  });

  try {
    var demande = JSON.parse(sessionStorage.getItem(FLAG) || 'null');
    if (demande && demande.url === url_propre()) {
      sessionStorage.removeItem(FLAG);
      var aller = function () { window.scrollTo(0, demande.y || 0); };
      [0, 250, 800, 1800].forEach(function (d) { setTimeout(aller, d); });
    }
  } catch (e) {}

  var attente = null;
  window.addEventListener('scroll', function () {
    if (attente) return;
    attente = setTimeout(function () { attente = null; sauver(); }, 400);
  }, {passive: true});
  window.addEventListener('pagehide', sauver);
  window.addEventListener('hashchange', sauver);
  document.addEventListener('visibilitychange', function () { if (document.hidden) sauver(); });
  setTimeout(sauver, 2500);
})();
