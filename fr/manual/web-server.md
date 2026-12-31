---
description: Servez la version web d'OpenDevelop depuis une adresse à vous. Comment la déployer sur Cloudflare, ce qu'un autre serveur doit envoyer et comment la mettre à jour.
---

# Placer la version web sur votre propre serveur

[ide.opendevelop.net](web.md) reçoit une nouvelle version quand nous en publions une. Pour décider vous-même quand elle change, servez la version web depuis votre propre adresse. C'est un dossier de fichiers finis, dans le dépôt [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). L'IDE s'exécute dans le navigateur du visiteur ; le serveur n'a donc besoin ni de .NET ni de base de données. Seul [Git](web.md#git) nécessite un petit programme sur le serveur, prêt pour Cloudflare.

## Choisir d'abord l'adresse {#choose-the-address-first}

- Prenez un nom d'hôte distinct, comme `ide.example.com`, avec les fichiers à sa racine. Les programmes qu'exécutent vos utilisateurs ont la même adresse que l'IDE ; n'y placez donc pas un autre site.
- Choisissez le nom définitif avant que d'autres l'utilisent. Les navigateurs conservent les projets et les paramètres de vos utilisateurs pour une seule adresse ; ils ne se déplacent donc pas vers une autre.
- Il faut HTTPS avec un certificat auquel les navigateurs font confiance. Seul `http://localhost`, pour un essai sur votre propre ordinateur, fonctionne sans.

## Déployer sur Cloudflare {#deploy-to-cloudflare}

1. Créez une copie (fork) du dépôt.
2. Dans `wrangler.jsonc`, remplacez `routes` par votre adresse, ou retirez-le pour utiliser l'adresse que vous donne Cloudflare.
3. Dans le tableau de bord de Cloudflare, créez un Worker à partir de votre dépôt, avec le nom `opendevelop-web`, sans commande de génération, et la commande de déploiement `npx wrangler deploy`.

Chaque envoi (push) déploie alors le dossier `site`. Vous pouvez aussi déployer depuis un ordinateur avec Node.js 22 ou ultérieur :

```bash
npm install
npx wrangler login
npm run deploy
```

Désactivez ce qui modifie les fichiers en chemin, comme Rocket Loader et Email Address Obfuscation.

### Git et la connexion à GitHub {#github-app}

`server.js` dans le dépôt transmet les requêtes de Git à GitHub et répond aux adresses qui commencent par `/open/`. Dans `wrangler.jsonc`, `GITHUB_APP_ID` et `GITHUB_APP_NAME` désignent l'application d'ide.opendevelop.net, qui ne fonctionne pas pour votre adresse. Choisissez l'une de ces possibilités :

- **Sans connexion :** retirez les deux valeurs. Toute personne qui peut ouvrir votre site peut alors cloner des dépôts publics par son intermédiaire. Les dépôts privés et `git push` ne fonctionnent pas.
- **Une application à vous :** tout le monde doit se connecter, et les dépôts privés et `git push` fonctionnent.
  1. [Enregistrez une GitHub App](https://github.com/settings/apps/new) avec l'adresse de rappel `https://<your address>/github/signed-in` et l'autorisation de dépôt **Contents: Read and write**. Laissez tout compte l'installer, gardez l'expiration des jetons utilisateur activée et désactivez le webhook.
  2. Placez son ID client dans `GITHUB_APP_ID`, et la dernière partie de son adresse publique dans `GITHUB_APP_NAME`.
  3. Créez un secret client pour l'application et ajoutez-le au Worker dans le tableau de bord de Cloudflare comme secret `GITHUB_APP_SECRET`. Ne le placez jamais dans un fichier du dépôt.

## Utiliser un autre serveur {#use-another-server}

Tout serveur de fichiers statiques convient s'il envoie le dossier `site` avec ces en-têtes. Ils sont dans le fichier `_headers`, que Cloudflare lit et que la plupart des autres serveurs ne lisent pas ; saisissez-les donc dans la configuration de votre serveur. `/open/` et Git n'y fonctionnent pas, à moins que vous n'exécutiez `server.js` par un moyen à vous.

| Pour | En-tête | Pourquoi |
|---|---|---|
| Tous les fichiers | `Cross-Origin-Opener-Policy: same-origin` | La page partage de la mémoire avec ses workers |
| Tous les fichiers | `Cross-Origin-Embedder-Policy: require-corp` | Même raison |
| Fichiers `.wasm` | `Content-Type: application/wasm` | Le navigateur les compile à mesure qu'ils arrivent |
| `parts` dans le dossier `v-...` | `Content-Encoding: zstd` | Ces fichiers sont déjà compressés. Le serveur ne doit pas les compresser de nouveau |
| `index.html` | `Cache-Control: no-cache` | Le navigateur demande une nouvelle version à chaque fois |
| Le dossier `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Ses fichiers ne changent jamais. Une nouvelle version a un nouveau dossier |

Un fichier absent doit recevoir la réponse 404, sans le dernier en-tête. Sinon, le navigateur conserverait cette réponse.

## Le vérifier {#check-it}

Ouvrez votre adresse dans Chrome ou Edge. Si les deux en-têtes `Cross-Origin` manquent, la page le signale avant le début du gros téléchargement. Ouvrez ensuite l'exemple `Menu` et appuyez sur Ctrl+F5, comme dans [Essayer un exemple](web.md#try-a-sample). Cela teste aussi le SDK .NET, que le navigateur ne télécharge qu'à ce moment-là.

## Mettre à jour {#update}

Intégrez les nouveaux commits du dépôt dans votre copie (fork). Sur un autre serveur, copiez d'abord le nouveau dossier `v-...` et `index.html` en dernier, afin que personne n'obtienne une page dont les fichiers ne sont pas encore là. Laissez l'ancien dossier en place quelque temps, pour les onglets encore ouverts.

## Ce dont vous êtes responsable {#what-you-are-responsible-for}

Vous exploitez ce serveur ; ses journaux et sa politique de confidentialité sont donc votre affaire. Avec Git, le code et la connexion de vos utilisateurs passent par lui. La [page sur la confidentialité](../privacy.md#opendevelop-in-the-browser) de ce site ne concerne qu'ide.opendevelop.net. Les navigateurs de vos utilisateurs contactent aussi nuget.org, ou les sources de packages qu'ils ont ajoutées, lors de la restauration de packages.

Les licences de tout ce que contient le site sont dans son dossier `licenses`. Laissez ce dossier en place.

Cette page suit le README et les fichiers du dépôt. Je n'ai pas déployé de copie moi-même.
