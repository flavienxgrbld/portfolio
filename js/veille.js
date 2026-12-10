// Pages de veille : sujet, méthode, sources, articles datés et synthèse.
(function () {
  'use strict';
  var root = document.getElementById('veille');
  if (!root) return;

  var MOIS = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
  function fmtDate(iso) {
    var p = iso.split('-');
    return parseInt(p[2], 10) + ' ' + MOIS[parseInt(p[1], 10) - 1] + ' ' + p[0];
  }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function section(id, eyebrow, title) {
    var s = el('section', 'v-section');
    s.id = id;
    s.appendChild(el('div', 'v-eyebrow', eyebrow));
    s.appendChild(el('h2', 'v-h2', title));
    return s;
  }
  function link(href, text, cls) {
    var a = el('a', cls, text);
    a.href = href; a.target = '_blank'; a.rel = 'noopener noreferrer';
    return a;
  }

  function render(d) {
    root.innerHTML = '';

    // Sujet
    var intro = el('section', 'v-intro');
    intro.appendChild(el('div', 'v-eyebrow', d.type + ' · sujet'));
    intro.appendChild(el('h2', 'v-subject', d.sujet));
    var pb = el('div', 'v-problem');
    pb.appendChild(el('strong', null, 'Problématique'));
    pb.appendChild(el('p', null, d.problematique));
    intro.appendChild(pb);
    var kw = el('div', 'v-tags');
    d.motsCles.forEach(function (k) { kw.appendChild(el('span', 'v-tag', k)); });
    intro.appendChild(kw);
    var nav = el('nav', 'v-toc');
    nav.setAttribute('aria-label', 'Sommaire de la veille');
    [['v-methode', 'Méthode'], ['v-sources', 'Sources'], ['v-articles', 'Articles (' + d.articles.length + ')'], ['v-synthese', 'Synthèse']]
      .concat(d.frise ? [['v-frise', 'Calendrier']] : [])
      .forEach(function (x) { var a = el('a', 'v-toc-link', x[1]); a.href = '#' + x[0]; nav.appendChild(a); });
    intro.appendChild(nav);
    root.appendChild(intro);

    // Méthode
    var m = section('v-methode', 'Organisation', 'Ma méthode de veille');
    m.appendChild(el('p', 'v-lead', d.methode.intro));
    var steps = el('ol', 'v-steps');
    d.methode.etapes.forEach(function (s, i) {
      var li = el('li', 'v-step');
      li.appendChild(el('span', 'v-step-n', String(i + 1).padStart(2, '0')));
      li.appendChild(el('h3', null, s.titre));
      li.appendChild(el('p', null, s.texte));
      steps.appendChild(li);
    });
    m.appendChild(steps);
    var tools = el('div', 'v-tools');
    tools.appendChild(el('span', 'v-tools-label', 'Outils :'));
    d.methode.outils.forEach(function (t) { tools.appendChild(el('span', 'v-pill', t)); });
    m.appendChild(tools);
    root.appendChild(m);

    // Sources
    var s = section('v-sources', 'Fiabilité', 'Sources suivies');
    var grid = el('div', 'v-sources');
    d.sources.forEach(function (src) {
      var c = link(src.url, null, 'v-source');
      var top = el('div', 'v-source-top');
      top.appendChild(el('span', 'v-source-name', src.nom));
      top.appendChild(el('span', 'v-source-type', src.type));
      c.appendChild(top);
      c.appendChild(el('p', null, src.pourquoi));
      grid.appendChild(c);
    });
    s.appendChild(grid);
    root.appendChild(s);

    // Articles
    var a = section('v-articles', 'Suivi', 'Articles analysés');
    a.appendChild(el('p', 'v-lead', d.lienPlot));
    var tags = [];
    d.articles.forEach(function (x) { x.tags.forEach(function (t) { if (tags.indexOf(t) < 0) tags.push(t); }); });
    var filters = el('div', 'v-filters');
    filters.setAttribute('role', 'group');
    filters.setAttribute('aria-label', 'Filtrer les articles');
    var list = el('div', 'v-timeline');
    var current = null;
    function apply() {
      [].forEach.call(list.children, function (card) {
        card.hidden = !!current && card.dataset.tags.split('|').indexOf(current) < 0;
      });
      [].forEach.call(filters.children, function (b) {
        b.setAttribute('aria-pressed', String((b.dataset.tag || null) === current));
      });
    }
    [null].concat(tags).forEach(function (t) {
      var b = el('button', 'v-filter', t || 'Tous');
      b.type = 'button';
      if (t) b.dataset.tag = t;
      b.addEventListener('click', function () { current = t; apply(); });
      filters.appendChild(b);
    });
    a.appendChild(filters);
    d.articles.slice().sort(function (x, y) { return y.date.localeCompare(x.date); }).forEach(function (x) {
      var card = el('article', 'v-article');
      card.dataset.tags = x.tags.join('|');
      var meta = el('div', 'v-article-meta');
      var time = el('time', 'v-date', fmtDate(x.date));
      time.dateTime = x.date;
      meta.appendChild(time);
      meta.appendChild(el('span', 'v-article-src', x.source));
      card.appendChild(meta);
      var h = el('h3', 'v-article-title');
      h.appendChild(link(x.url, x.titre));
      card.appendChild(h);
      card.appendChild(el('p', 'v-article-resume', x.resume));
      var an = el('div', 'v-analysis');
      an.appendChild(el('strong', null, 'Ce que j’en retiens'));
      an.appendChild(el('p', null, x.analyse));
      card.appendChild(an);
      var foot = el('div', 'v-article-foot');
      if (x.plot && x.plot !== '—') foot.appendChild(el('span', 'v-plot', 'Mon plot : ' + x.plot));
      x.tags.forEach(function (t) { foot.appendChild(el('span', 'v-tag v-tag-sm', t)); });
      card.appendChild(foot);
      list.appendChild(card);
    });
    a.appendChild(list);
    root.appendChild(a);
    apply();

    // Calendrier (veille juridique)
    if (d.frise) {
      var f = section('v-frise', 'Repères', 'Calendrier des textes');
      var ul = el('ol', 'v-frise');
      d.frise.forEach(function (x) {
        var li = el('li');
        li.appendChild(el('span', 'v-frise-date', x.date));
        li.appendChild(el('span', 'v-frise-text', x.texte));
        ul.appendChild(li);
      });
      f.appendChild(ul);
      root.insertBefore(f, a.nextSibling);
    }

    // Synthèse
    var sy = section('v-synthese', 'Bilan', 'Synthèse');
    var cols = el('div', 'v-synth');
    var c1 = el('div', 'v-synth-col');
    c1.appendChild(el('h3', null, 'Ce que la veille montre'));
    var ul1 = el('ul', 'v-list');
    d.synthese.constats.forEach(function (t) { ul1.appendChild(el('li', null, t)); });
    c1.appendChild(ul1);
    var c2 = el('div', 'v-synth-col');
    c2.appendChild(el('h3', null, 'Ce que j’applique'));
    d.synthese.mesures.forEach(function (x) {
      var b = el('div', 'v-measure');
      b.appendChild(el('strong', null, x.titre));
      b.appendChild(el('p', null, x.texte));
      c2.appendChild(b);
    });
    cols.appendChild(c1); cols.appendChild(c2);
    sy.appendChild(cols);
    root.appendChild(sy);
  }

  fetch(root.dataset.src, { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(render)
    .catch(function (e) {
      console.error('Veille :', e);
      root.innerHTML = '<p class="v-lead">Impossible de charger la veille. Réessayez plus tard.</p>';
    });
})();
