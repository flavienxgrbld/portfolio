// Pages de veille : un sujet développé en chapitres (texte, étapes, tableaux, cas, articles…).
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
  function link(href, text, cls) {
    var a = el('a', cls, text);
    a.href = href; a.target = '_blank'; a.rel = 'noopener noreferrer';
    return a;
  }

  var BLOCS = {
    p: function (b) { return el('p', 'v-p', b.text); },
    callout: function (b) {
      var d = el('div', 'v-callout');
      d.appendChild(el('strong', null, b.titre));
      d.appendChild(el('p', null, b.text));
      return d;
    },
    chiffres: function (b) {
      var d = el('div', 'v-figures');
      b.items.forEach(function (x) {
        var f = el('div', 'v-figure');
        f.appendChild(el('span', 'v-figure-val', x.valeur));
        f.appendChild(el('span', 'v-figure-txt', x.texte));
        d.appendChild(f);
      });
      return d;
    },
    steps: function (b) {
      var ol = el('ol', 'v-steps');
      b.items.forEach(function (s, i) {
        var li = el('li', 'v-step');
        li.appendChild(el('span', 'v-step-n', String(i + 1).padStart(2, '0')));
        var t = el('div');
        t.appendChild(el('h4', null, s.titre));
        t.appendChild(el('p', null, s.texte));
        li.appendChild(t);
        ol.appendChild(li);
      });
      return ol;
    },
    table: function (b) {
      var wrap = el('div', 'v-table-wrap');
      var t = el('table', 'v-table');
      var tr = el('tr');
      b.head.forEach(function (h) { tr.appendChild(el('th', null, h)); });
      var thead = el('thead'); thead.appendChild(tr); t.appendChild(thead);
      var tbody = el('tbody');
      b.rows.forEach(function (r) {
        var row = el('tr');
        r.forEach(function (c, i) { row.appendChild(el(i === 0 ? 'th' : 'td', null, c)); });
        tbody.appendChild(row);
      });
      t.appendChild(tbody);
      wrap.appendChild(t);
      return wrap;
    },
    code: function (b) {
      var f = el('figure', 'v-code');
      f.appendChild(el('figcaption', null, b.titre));
      var pre = el('pre');
      pre.appendChild(el('code', null, b.lines.join('\n')));
      f.appendChild(pre);
      return f;
    },
    cas: function (b) {
      var d = el('div', 'v-cases');
      b.items.forEach(function (x) {
        var c = el('article', 'v-case');
        var h = el('h4', 'v-case-title');
        h.appendChild(link(x.url, x.titre));
        c.appendChild(h);
        c.appendChild(el('div', 'v-case-meta', x.meta));
        [['Comment ils sont entrés', x.vecteur], ['Ce qui a manqué', x.echec], ['La leçon', x.lecon]].forEach(function (p, i) {
          var r = el('div', 'v-case-row' + (i === 2 ? ' is-lesson' : ''));
          r.appendChild(el('strong', null, p[0]));
          r.appendChild(el('p', null, p[1]));
          c.appendChild(r);
        });
        d.appendChild(c);
      });
      return d;
    },
    timeline: function (b) {
      var ol = el('ol', 'v-timeline');
      b.items.forEach(function (x) {
        var li = el('li');
        li.appendChild(el('span', 'v-tl-date', x.date));
        li.appendChild(el('span', 'v-tl-text', x.texte));
        ol.appendChild(li);
      });
      return ol;
    },
    articles: function (b) {
      var ul = el('ul', 'v-articles');
      b.items.slice().sort(function (x, y) { return (y.date || '').localeCompare(x.date || ''); }).forEach(function (x) {
        var li = el('li', 'v-article');
        var meta = el('div', 'v-article-meta');
        if (x.date) {
          var t = el('time', 'v-date', fmtDate(x.date));
          t.dateTime = x.date;
          meta.appendChild(t);
        }
        meta.appendChild(el('span', 'v-article-src', x.source));
        li.appendChild(meta);
        var h = el('h4', 'v-article-title');
        h.appendChild(link(x.url, x.titre));
        li.appendChild(h);
        li.appendChild(el('p', null, x.apport));
        ul.appendChild(li);
      });
      return ul;
    }
  };

  function render(d) {
    root.innerHTML = '';

    var intro = el('section', 'v-intro');
    intro.appendChild(el('div', 'v-eyebrow', d.type + ' · mon sujet'));
    intro.appendChild(el('h2', 'v-subject', d.sujet));
    intro.appendChild(el('p', 'v-accroche', d.accroche));
    var pb = el('div', 'v-problem');
    pb.appendChild(el('strong', null, 'Problématique'));
    pb.appendChild(el('p', null, d.problematique));
    intro.appendChild(pb);
    var kw = el('div', 'v-tags');
    d.motsCles.forEach(function (k) { kw.appendChild(el('span', 'v-tag', k)); });
    intro.appendChild(kw);
    root.appendChild(intro);

    var layout = el('div', 'v-layout');
    var nav = el('nav', 'v-toc');
    nav.setAttribute('aria-label', 'Sommaire');
    nav.appendChild(el('div', 'v-toc-title', 'Sommaire'));
    var navList = el('ol');
    var body = el('div', 'v-body');

    d.chapitres.forEach(function (c) {
      var li = el('li');
      var a = el('a', null, c.titre);
      a.href = '#' + c.id;
      li.appendChild(a);
      navList.appendChild(li);

      var s = el('section', 'v-chapter');
      s.id = c.id;
      s.appendChild(el('div', 'v-eyebrow', c.eyebrow));
      s.appendChild(el('h3', 'v-h3', c.titre));
      c.blocs.forEach(function (b) { if (BLOCS[b.type]) s.appendChild(BLOCS[b.type](b)); });
      body.appendChild(s);
    });

    // Méthode et sources, en fin de page
    var m = el('section', 'v-chapter v-meta');
    m.id = 'methode';
    m.appendChild(el('div', 'v-eyebrow', 'Annexe'));
    m.appendChild(el('h3', 'v-h3', 'Méthode et sources'));
    m.appendChild(el('p', 'v-p', d.methode.texte));
    var tools = el('div', 'v-tags');
    d.methode.outils.forEach(function (t) { tools.appendChild(el('span', 'v-pill', t)); });
    m.appendChild(tools);
    var src = el('ul', 'v-sources');
    d.sources.forEach(function (x) {
      var li = el('li');
      li.appendChild(link(x.url, x.nom));
      li.appendChild(el('span', 'v-source-type', x.type));
      src.appendChild(li);
    });
    m.appendChild(src);
    body.appendChild(m);
    var mli = el('li'); var ma = el('a', null, 'Méthode et sources'); ma.href = '#methode'; mli.appendChild(ma); navList.appendChild(mli);

    nav.appendChild(navList);
    layout.appendChild(nav);
    layout.appendChild(body);
    root.appendChild(layout);

    // Chapitre en cours surligné dans le sommaire
    if ('IntersectionObserver' in window) {
      var links = nav.querySelectorAll('a');
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          links.forEach(function (l) { l.classList.toggle('is-active', l.getAttribute('href') === '#' + e.target.id); });
        });
      }, { rootMargin: '-30% 0px -60% 0px' });
      body.querySelectorAll('.v-chapter').forEach(function (s) { io.observe(s); });
    }
  }

  fetch(root.dataset.src, { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(render)
    .catch(function (e) {
      console.error('Veille :', e);
      root.innerHTML = '<p class="v-p">Impossible de charger la veille. Réessayez plus tard.</p>';
    });
})();
