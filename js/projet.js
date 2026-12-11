// Page d'un projet : projet.html?id=<id>, contenu lu dans json/projets.json
(function() {
    'use strict';

    function el(tag, className, text) {
        var node = document.createElement(tag);
        if (className) node.className = className;
        if (text !== undefined) node.textContent = text;
        return node;
    }

    function lienSur(url) {
        // Liens relatifs du site ou https uniquement
        return /^https:\/\//.test(url) || /^[a-z0-9_\-]+\.html(\?[^"'<>]*)?(#[\w-]*)?$/i.test(url);
    }

    function section(id, titre) {
        var s = el('section', 'pd-sec');
        s.id = id;
        s.appendChild(el('h2', 'pd-h2', titre));
        return s;
    }

    function rendre(root, projet, categorie, voisins) {
        document.title = projet.titre + ' - PORTFOLIO Flavien GARIBALDI';
        var meta = document.querySelector('meta[name="description"]');
        if (meta) meta.setAttribute('content', projet.description || '');
        var bTitre = document.getElementById('projet-banner-titre');
        var bSous = document.getElementById('projet-banner-sous');
        if (bTitre) bTitre.textContent = projet.titre.toUpperCase();
        if (bSous) bSous.textContent = categorie ? categorie.titre : '';

        root.innerHTML = '';

        // Fil d'Ariane
        var crumbs = el('nav', 'pd-crumbs');
        crumbs.setAttribute('aria-label', "Fil d'Ariane");
        var a1 = el('a', '', 'Projets'); a1.href = 'projets.html';
        crumbs.appendChild(a1);
        if (categorie) {
            crumbs.appendChild(el('span', '', '›'));
            var a2 = el('a', '', categorie.titre); a2.href = 'projets.html#' + categorie.id;
            crumbs.appendChild(a2);
        }
        root.appendChild(crumbs);

        // En-tête
        var head = el('header', 'pd-head');
        if (categorie) head.appendChild(el('span', 'pd-badge is-' + categorie.id, categorie.titre));
        head.appendChild(el('h1', 'pd-title', projet.titre));
        head.appendChild(el('p', 'pd-lead', projet.description || ''));
        var tags = el('div', 'p-tags');
        (projet.tags || []).forEach(function(t) { tags.appendChild(el('span', 'p-tag', t)); });
        head.appendChild(tags);

        var infos = [['Période', projet.periode], ['Lieu', projet.lieu], ['Cadre', projet.cadre]].filter(function(i) { return i[1]; });
        if (infos.length) {
            var dl = el('dl', 'pd-meta');
            infos.forEach(function(i) {
                var d = el('div');
                d.appendChild(el('dt', '', i[0]));
                d.appendChild(el('dd', '', i[1]));
                dl.appendChild(d);
            });
            head.appendChild(dl);
        }
        root.appendChild(head);

        // Corps
        var layout = el('div', 'pd-layout');
        var toc = el('nav', 'pd-toc');
        toc.setAttribute('aria-label', 'Sommaire du projet');
        var ol = el('ol');
        toc.appendChild(ol);
        var body = el('div', 'pd-body');

        function ajouter(s) {
            body.appendChild(s);
            var li = el('li');
            var a = el('a', '', s.querySelector('h2').textContent);
            a.href = '#' + s.id;
            li.appendChild(a);
            ol.appendChild(li);
        }

        if (projet.contexte && projet.contexte.length) {
            var sc = section('contexte', 'Contexte et besoin');
            projet.contexte.forEach(function(p) { sc.appendChild(el('p', 'pd-p', p)); });
            ajouter(sc);
        }

        if (projet.realisation && projet.realisation.length) {
            var sr = section('realisation', "Ce que j'ai réalisé");
            var steps = el('div', 'pd-steps');
            projet.realisation.forEach(function(g) {
                var card = el('div', 'pd-step');
                if (g.titre) card.appendChild(el('h3', '', g.titre));
                var ul = el('ul');
                (g.points || []).forEach(function(p) { ul.appendChild(el('li', '', p)); });
                card.appendChild(ul);
                steps.appendChild(card);
            });
            sr.appendChild(steps);
            ajouter(sr);
        }

        if (projet.tests && projet.tests.length) {
            var st = section('tests', 'Tests et vérifications');
            var wrap = el('div', 'pd-table-wrap');
            var table = el('table', 'pd-table');
            var thead = el('thead');
            var trh = el('tr');
            trh.appendChild(el('th', '', 'Vérification'));
            trh.appendChild(el('th', '', 'Résultat attendu'));
            thead.appendChild(trh);
            table.appendChild(thead);
            var tbody = el('tbody');
            projet.tests.forEach(function(t) {
                var tr = el('tr');
                tr.appendChild(el('td', '', t[0]));
                tr.appendChild(el('td', '', t[1]));
                tbody.appendChild(tr);
            });
            table.appendChild(tbody);
            wrap.appendChild(table);
            st.appendChild(wrap);
            ajouter(st);
        }

        if (projet.difficultes && projet.difficultes.length) {
            var sd = section('difficultes', 'Difficultés et solutions');
            var issues = el('div', 'pd-issues');
            projet.difficultes.forEach(function(d) {
                var box = el('div', 'pd-issue');
                var p1 = el('p'); p1.appendChild(el('strong', '', 'Problème')); p1.appendChild(document.createTextNode(d.probleme));
                var p2 = el('p'); p2.appendChild(el('strong', '', 'Solution')); p2.appendChild(document.createTextNode(d.solution));
                box.appendChild(p1); box.appendChild(p2);
                issues.appendChild(box);
            });
            sd.appendChild(issues);
            ajouter(sd);
        }

        if (projet.resultat || projet.apports) {
            var sb = section('bilan', 'Bilan');
            var res = el('div', 'pd-result');
            if (projet.resultat) {
                var pr = el('p'); pr.appendChild(el('strong', '', 'Résultat')); pr.appendChild(document.createTextNode(projet.resultat));
                res.appendChild(pr);
            }
            if (projet.apports) {
                var pa = el('p'); pa.appendChild(el('strong', '', "Ce que ça m'a apporté")); pa.appendChild(document.createTextNode(projet.apports));
                res.appendChild(pa);
            }
            sb.appendChild(res);
            ajouter(sb);
        }

        if (projet.competences && projet.competences.length) {
            var sk = section('competences', 'Compétences mobilisées');
            var ulc = el('ul', 'pd-skills');
            projet.competences.forEach(function(c) { ulc.appendChild(el('li', '', c)); });
            sk.appendChild(ulc);
            ajouter(sk);
        }

        var liens = (projet.liens || []).filter(function(l) { return lienSur(l.url); });
        if (liens.length) {
            var sl = section('liens', 'Pour aller plus loin');
            var box = el('div', 'pd-links');
            liens.forEach(function(l) {
                var a = el('a', 'p-btn', l.label);
                a.href = l.url;
                if (/^https:/.test(l.url)) { a.target = '_blank'; a.rel = 'noopener noreferrer'; a.textContent += ' ↗'; }
                box.appendChild(a);
            });
            sl.appendChild(box);
            ajouter(sl);
        }

        // Projet précédent / suivant dans la même catégorie
        if (voisins.prev || voisins.next) {
            var nav = el('nav', 'pd-nav');
            nav.setAttribute('aria-label', 'Autres projets');
            [['prev', 'Projet précédent', ''], ['next', 'Projet suivant', 'is-next']].forEach(function(v) {
                var p = voisins[v[0]];
                if (!p) return;
                var a = el('a', v[2]);
                a.href = 'projet.html?id=' + encodeURIComponent(p.id);
                a.appendChild(el('small', '', v[1]));
                a.appendChild(el('strong', '', p.titre));
                nav.appendChild(a);
            });
            body.appendChild(nav);
        }

        layout.appendChild(toc);
        layout.appendChild(body);
        root.appendChild(layout);
    }

    async function charger() {
        var root = document.getElementById('projet');
        var id = new URLSearchParams(location.search).get('id');
        try {
            var response = await fetch('../json/projets.json');
            if (!response.ok) throw new Error('Erreur HTTP ' + response.status);
            var data = await response.json();
            var projets = data.projets || [];
            var projet = projets.find(function(p) { return p.id === id; });
            if (!projet) {
                root.innerHTML = '';
                root.appendChild(el('p', 'pd-p', 'Ce projet est introuvable.'));
                var back = el('a', 'p-btn', 'Retour aux projets');
                back.href = 'projets.html';
                root.appendChild(back);
                return;
            }
            var categorie = (data.categories || []).find(function(c) { return c.id === projet.categorie; });
            var memes = projets.filter(function(p) { return p.categorie === projet.categorie; });
            var i = memes.indexOf(projet);
            rendre(root, projet, categorie, { prev: memes[i - 1], next: memes[i + 1] });
        } catch (error) {
            console.error(error);
            root.textContent = 'Impossible de charger le projet (json/projets.json).';
        }
    }

    charger();
})();
