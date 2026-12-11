// Page Projets : projets classés en formation / entreprise / perso, chaque carte mène à sa page
(function() {
    'use strict';

    function el(tag, className, text) {
        var node = document.createElement(tag);
        if (className) node.className = className;
        if (text !== undefined) node.textContent = text;
        return node;
    }

    function creerCarte(projet) {
        var li = el('li');
        li.style.listStyle = 'none';

        var lien = el('a', 'passthrough p-card');
        lien.href = 'projet.html?id=' + encodeURIComponent(projet.id);
        lien.setAttribute('aria-label', 'Voir le projet : ' + projet.titre);

        var iconDiv = el('div', 'icon');
        var img = el('img');
        img.src = projet.icone || '../images/aboutA1.svg';
        img.alt = '';
        iconDiv.appendChild(img);

        var titre = el('div', 'text font30 colorWhite bold', projet.titre);

        var textA = el('div', 'text-a');
        textA.appendChild(el('div', 'a font16 colorWhite', projet.description || ''));

        var tags = el('div', 'p-tags');
        (projet.tags || []).forEach(function(tag) { tags.appendChild(el('span', 'p-tag', tag)); });
        textA.appendChild(tags);
        textA.appendChild(el('span', 'p-more', 'Voir le projet →'));

        lien.appendChild(iconDiv);
        lien.appendChild(titre);
        lien.appendChild(textA);
        li.appendChild(lien);
        return li;
    }

    function creerSection(cat, projets) {
        var section = el('section', 'p-section');
        section.id = cat.id;
        section.dataset.cat = cat.id;

        var head = el('div', 'p-section-head');
        var left = el('div');
        var h = el('h2', 'p-section-title', cat.titre + ' ');
        h.appendChild(el('span', 'p-count', String(projets.length)));
        left.appendChild(h);
        if (cat.sousTitre) left.appendChild(el('p', 'p-section-sub', cat.sousTitre));
        head.appendChild(left);
        if (cat.schema) {
            var a = el('a', 'p-btn', cat.schema.label);
            a.href = cat.schema.url;
            head.appendChild(a);
        }
        section.appendChild(head);

        var ul = el('ul', 'clearfix dynamic-grid');
        projets.forEach(function(p) { ul.appendChild(creerCarte(p)); });
        section.appendChild(ul);
        return section;
    }

    function activer(filtre, onglets, sections) {
        onglets.forEach(function(b) {
            var on = b.dataset.filtre === filtre;
            b.classList.toggle('is-active', on);
            b.setAttribute('aria-selected', on ? 'true' : 'false');
        });
        sections.forEach(function(s) {
            s.hidden = !(filtre === 'tous' || s.dataset.cat === filtre);
        });
    }

    async function charger() {
        var message = document.getElementById('projets-message');
        var conteneur = document.getElementById('projets-sections');
        var barre = document.getElementById('projets-filtres');

        try {
            var response = await fetch('../json/projets.json');
            if (!response.ok) throw new Error('Erreur HTTP ' + response.status);
            var data = await response.json();
            var categories = data.categories || [];
            var projets = data.projets || [];

            var sections = [];
            var onglets = [];

            function ajouterOnglet(id, label, n) {
                var b = el('button', 'p-filter');
                b.type = 'button';
                b.dataset.filtre = id;
                b.setAttribute('role', 'tab');
                b.textContent = label + ' ';
                b.appendChild(el('span', 'p-count', String(n)));
                barre.appendChild(b);
                onglets.push(b);
            }

            ajouterOnglet('tous', 'Tous', projets.length);
            categories.forEach(function(cat) {
                var liste = projets.filter(function(p) { return p.categorie === cat.id; });
                if (!liste.length) return;
                ajouterOnglet(cat.id, cat.titre, liste.length);
                var s = creerSection(cat, liste);
                sections.push(s);
                conteneur.appendChild(s);
            });

            onglets.forEach(function(b) {
                b.addEventListener('click', function() {
                    activer(b.dataset.filtre, onglets, sections);
                    history.replaceState(null, '', b.dataset.filtre === 'tous' ? location.pathname : '#' + b.dataset.filtre);
                });
            });

            var initial = location.hash.replace('#', '');
            if (!sections.some(function(s) { return s.dataset.cat === initial; })) initial = 'tous';
            activer(initial, onglets, sections);
            message.style.display = 'none';
        } catch (error) {
            console.error(error);
            message.textContent = 'Impossible de charger les projets (json/projets.json).';
            message.className = 'font18 colorWhite load-error';
        }
    }

    charger();
})();
