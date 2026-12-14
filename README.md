# transmissionsquelch.ca — version statique (HTML/CSS/JS)

> 2026-12-14. Remplaçant de `_transmissionsquelch.ca/` (CFML, servi par le R620), **même visuel**.
> But : héberger le site gratuitement hors du R620 (GitHub Pages) pour que le port **443** du
> routeur puisse passer en liste blanche Cloudflare, comme le 80.
> L'original n'a pas été modifié par ce travail.

## Différences avec l'original

| Original (CFML) | Statique |
|---|---|
| `index.cfm?lang=fr/en`, langue par l'en-tête `Accept-Language` | `/` (FR) et `/en/` (EN) générés ; petit script en tête de la page FR : `?lang=` (anciens liens) > préférence mémorisée (lien FR/EN) > langue du navigateur |
| « Nouvelles » = fil Facebook dans une modale (SDK Facebook) | lien direct vers la page Facebook (deep link app sur iOS/Android, comme les autres `.fblink`) ; plus de SDK → plus d'erreurs Facebook en console |
| Inventaire « Équipement usagé » (sheetdb.io, DataTables, pdfmake) | **retiré** (jamais utilisé, décision de Kim) |
| Formulaire → `_ajax_contact.cfm` (cfmail Resend SMTP) | → `https://neuronex.ca/api/squelch/contact.cfm` (API courriel maison → SES) |
| Favicons pointés à la racine (404) | `ico/…` |

Tout le reste (thème, particules, Morphext, carrousel des marques, modale contact, Google
Analytics) est repris tel quel ; `js/functions.js` est la copie de l'original, seuls changés :
le gestionnaire du formulaire et le retrait du code de la modale Facebook.

## Modifier le site

Les pages sont **générées** : éditer `_src/page.html` (gabarit) et/ou `_src/build.py` (textes FR/EN,
liste des marques), puis :

```bash
python3 _src/build.py      # → index.html, en/index.html
```

`en/index.html` a `<base href="../">` : tout chemin relatif se résout à la racine.

## Aperçu (LAN seulement)

`http://192.168.3.2/squelch-statique/` (bloc LAN de `/var/www/nginx.conf`, à retirer une fois le
site en ligne). `?mode=devsolo` : le formulaire envoie à Kim seulement (mode de l'API courriel).

## Formulaire de contact

Point d'entrée : `_neuronex.ca/api/squelch/contact.cfm` (commentaire d'en-tête = la doc) —
POST x-www-form-urlencoded (pas de pré-vol CORS), origines permises : `https://transmissionsquelch.ca`,
`https://www.transmissionsquelch.ca`, `http://192.168.3.2`. Champ piège + délai minimal 3 s (robot =
faux succès), plafonds 3 / IP / 10 min et 30 / heure. Journal Lucee `squelch-contact.log`.

**À décider (Kim)** :
- Destinataire : `info@transmissionsquelch.ca` (constante `DESTINATAIRE`). L'ancien
  `_ajax_contact.cfm` avait `devmode = true` en production : tout partait en fait à Kim.
- Accusé de réception au visiteur : désactivé (`ACCUSE = false`) — un formulaire public qui écrit à
  n'importe quelle adresse sert de relais aux robots et nuit à la réputation SES.

## Mise en ligne sur GitHub Pages (Kim)

1. Dépôt GitHub **public** (gratuit) avec ce dossier, Pages → « Deploy from a branch », `main` / racine.
   Le fichier `CNAME` (= `transmissionsquelch.ca`) fixe le domaine. Jekyll (actif par défaut) ne
   publie pas `_src/` (dossier en `_`) : le gabarit reste dans le dépôt sans être servi.
2. easyDNS — **seulement** ces enregistrements (MX Outlook, TXT, `_acme-challenge`, enregistrements
   dynamiques : on n'y touche pas) :
   - `transmissionsquelch.ca` A → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
     (remplace `142.112.3.99`) ; AAAA facultatifs `2606:50c0:8000::153` … `8003::153`.
   - `www` CNAME → `<compte>.github.io.` (remplace l'A vers `142.112.3.99`).
   - ⚠️ SPF : `v=spf1 mx a include:spf.protection.outlook.com -all` — le `a` autoriserait alors les IP
     de GitHub à envoyer du courriel pour le domaine → le retirer (`v=spf1 mx include:spf.protection.outlook.com -all`)
     sauf si un serveur à `142.112.3.99` envoie encore comme `@transmissionsquelch.ca` (à vérifier).
3. GitHub → Pages → « Enforce HTTPS » une fois le certificat émis (quelques minutes).
4. Vérifier : `https://transmissionsquelch.ca/`, `/en/`, `https://www…` (redirigé par GitHub), formulaire.

## Après la bascule (Claude)

- Routeur : le **443** passe en liste blanche (comme le 80) — `LISTE_BLANCHE_ROUTEUR.md`.
- Retirer du R620 : `include _transmissionsquelch.ca/nginx-site.conf`, exceptions
  `transmissionsquelch.ca` / `www` de `$origin_direct_host`, cron `cert-dns01` + `/srv/lego`
  (+ montage nginx), CNAME `_acme-challenge` chez easyDNS, aperçu `/squelch-statique/`.
- Archiver `_transmissionsquelch.ca/` (CFML).
