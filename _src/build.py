#!/usr/bin/env python3
"""Génère index.html (FR) et en/index.html (EN) à partir de _src/page.html.

Usage : python3 _src/build.py   (depuis n'importe où)

Les chaînes viennent de l'ancien index.cfm (CFML) ; on n'édite jamais les .html générés.
en/index.html utilise <base href="../"> : tous les chemins relatifs (css/, js/, images/,
y compris ceux posés par le JS) se résolvent à la racine du site.
"""
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
GABARIT = (RACINE / "_src" / "page.html").read_text(encoding="utf-8")

MARQUES = ["riedel", "agora", "wisycom", "sennheiser", "dpa", "clearcom", "luminex",
           "shure", "neutrik", "telex", "phonak", "lectrosonics", "pointsource"]

# Page FR (racine) : choix de langue au premier passage. ?lang=en|fr (anciens liens)
# et la préférence mémorisée (lien FR/EN) l'emportent sur la langue du navigateur.
REDIRECTION_FR = """<script>
    (function () {
        try {
            var params = new URLSearchParams(location.search);
            var q = params.get('lang');
            if (q === 'fr' || q === 'en') localStorage.setItem('squelch-lang', q);
            var pref = localStorage.getItem('squelch-lang');
            var nav = ((navigator.languages && navigator.languages[0]) || navigator.language || '').slice(0, 2).toLowerCase();
            if (q === 'en' || (!q && (pref === 'en' || (!pref && nav === 'en')))) {
                params.delete('lang');
                var reste = params.toString();
                location.replace('en/' + (reste ? '?' + reste : '') + location.hash);
            }
        } catch (e) {}
    })();
    </script>"""

TEXTES = {
    "fr": {
        "lang": "fr",
        "chemin": "",
        "base": "",
        "redirection": REDIRECTION_FR,
        "description": "Transmission Squelch : intercom, coordination de fréquences, systèmes audio sans fil, design et calibration.",
        "nouvelles": "Nouvelles",
        "morphtext": "Intercom,Coordination de fréquences,Systèmes Audio Sans-fil,Design et Calibration",
        "morphtextsub": "avec passion &amp; professionnalisme !",
        "warehouse": "L'entrepôt",
        "openhours": "Lun - Ven : 10am @ 4pm",
        "fbmeet": "rejoignez nous sur Facebook !",
        "formHead": "Écrivez-nous:",
        "formNom": "Votre Nom",
        "formEmail": "Courriel",
        "formMessage": "Votre Message",
        "formEnvoyer": "Envoyer",
        "partel": "Par téléphone",
        "expedition": "Expédition",
        "siege": "Siège Social",
        "rfbelgique": "Partenaire<br>Belgique",
        "langHref": "en/",
        "langAutre": "en",
        "langTitre": "Switch to english",
        "langLabel": "EN",
    },
    "en": {
        "lang": "en",
        "chemin": "en/",
        "base": '<base href="../">',
        "redirection": "",
        "description": "Transmission Squelch: intercom, frequency coordination, wireless audio systems, design and calibration.",
        "nouvelles": "News",
        "morphtext": "Intercom,Frequency Coordination,Wireless Audio Systems,Design &amp; Calibration",
        "morphtextsub": "with passion &amp; professionnalism !",
        "warehouse": "Our Warehouse",
        "openhours": "Mon - Fri : 10am @ 4pm",
        "fbmeet": "meet us on Facebook !",
        "formHead": "Write to us:",
        "formNom": "Your Name",
        "formEmail": "Email",
        "formMessage": "Your message",
        "formEnvoyer": "Send",
        "partel": "By phone",
        "expedition": "Shipping",
        "siege": "Office",
        "rfbelgique": "Partner<br>Belgium",
        # Avec <base href="../">, "./" = la racine (page FR).
        "langHref": "./",
        "langAutre": "fr",
        "langTitre": "Version française",
        "langLabel": "FR",
    },
}


def marques() -> str:
    lignes = []
    for m in MARQUES:
        lignes.append(
            '                    <div class="item">\n'
            '                        <div class="logo-item">\n'
            f'                            <img alt="{m}" src="brands/_{m}_30h.png">\n'
            '                        </div>\n'
            '                    </div>'
        )
    return "\n".join(lignes)


def rendre(valeurs: dict) -> str:
    page = GABARIT
    for cle, val in {**valeurs, "marques": marques()}.items():
        page = page.replace("{{" + cle + "}}", val)
    reste = [p for p in page.split("{{")[1:]]
    if reste:
        raise SystemExit("Clé non remplacée : {{" + reste[0].split("}}")[0] + "}}")
    return page


def main() -> None:
    (RACINE / "index.html").write_text(rendre(TEXTES["fr"]), encoding="utf-8")
    (RACINE / "en").mkdir(exist_ok=True)
    (RACINE / "en" / "index.html").write_text(rendre(TEXTES["en"]), encoding="utf-8")
    print("index.html, en/index.html générés")


if __name__ == "__main__":
    main()
