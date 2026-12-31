# Confidentialité

Cette page concerne le site web [opendevelop.net](https://opendevelop.net), exploité par LeXtudio Inc. Elle ne concerne pas le programme OpenDevelop que vous installez. Dernière modification le 26 décembre 2026.

## Google Analytics, uniquement si vous acceptez {#google-analytics-only-if-you-accept}

Nous aimerions savoir quelles pages sont lues afin de pouvoir les améliorer. Le site utilise pour cela Google Analytics, au moyen de Google Tag Manager, mais uniquement après que vous avez choisi **Accepter**. Avant cela, et si vous choisissez **Refuser**, votre navigateur ne contacte pas Google pour ce site, et le site ne dépose aucun cookie.

Si vous acceptez :

- Google reçoit les pages que vous ouvrez, jusqu'où vous faites défiler, et les liens et téléchargements que vous choisissez, avec le type de votre navigateur et de votre appareil, votre position approximative et votre adresse IP.
- Votre navigateur stocke les cookies `_ga` et `_ga_4NTTFFSEWG` pendant deux ans au maximum. Ils permettent de rapprocher les visites d'un même navigateur.
- Google peut traiter les données aux États-Unis et dans d'autres pays. Voir [comment Google utilise ces données](https://policies.google.com/technologies/partner-sites).

Nous voyons des statistiques, pas votre nom.

## Modifier votre choix {#change-your-choice}

Vous pouvez modifier votre choix à tout moment : <CookieSettings />. Si vous choisissez **Refuser** après avoir accepté, le site arrête Google Analytics et supprime ses cookies.

Votre navigateur mémorise le choix dans son stockage local. Il ne nous est pas envoyé. Si vous supprimez les données de ce site dans votre navigateur, le site redemande.

## Cloudflare {#cloudflare}

Cloudflare diffuse ce site. Comme tout serveur web, il reçoit votre adresse IP et l'adresse de la page que vous demandez. Voir la [politique de confidentialité de Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop dans le navigateur {#opendevelop-in-the-browser}

La version web s'exécute dans votre navigateur à l'adresse [ide.opendevelop.net](https://ide.opendevelop.net/). L'IDE fonctionne dans votre navigateur et ne nous envoie pas votre code. Ce n'est que lorsque vous utilisez Git avec GitHub que ce que vous clonez et envoyez passe par notre serveur. Cette section ne concerne que cette adresse. Si vous utilisez la version web sur [le serveur de quelqu'un d'autre](manual/web-server.md), renseignez-vous auprès de ceux qui l'exploitent.

- Vos fichiers, vos paramètres et les packages que vous restaurez restent dans ce navigateur, dans le stockage qu'il conserve pour cette adresse. Si vous ouvrez un dossier de votre ordinateur, OpenDevelop lit et modifie les fichiers qu'il contient, après que le navigateur vous l'a demandé.
- Tant qu'un document a des modifications non enregistrées, le navigateur conserve une copie de son texte dans le même stockage, avec les noms de la solution et des fichiers ouverts et la position du curseur. La copie disparaît quand vous enregistrez ou fermez le document. Le texte qui n'a pas pu être récupéré après un plantage reste jusqu'à ce que vous le supprimiez.
- Cloudflare diffuse la page, comme ce site.
- Quand vous clonez, tirez (pull) ou envoyez (push), votre navigateur envoie les requêtes de Git à ide.opendevelop.net, et un petit programme qui s'y trouve, exécuté chez Cloudflare, les transmet à GitHub. GitHub ne répond pas directement aux pages d'autres sites. Les noms des dépôts, leur contenu et votre connexion passent par ce programme. Le programme lui-même n'a aucun code qui les stocke ou les journalise. Il s'exécute toutefois chez Cloudflare, qui peut conserver des journaux des requêtes, avec votre adresse IP et les noms des dépôts : voir la [politique de confidentialité de Cloudflare](https://www.cloudflare.com/privacypolicy/). Vous pouvez lire [son code](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Vous vous connectez sur la page de GitHub elle-même, avec la GitHub App **OpenDevelop Web** ; nous n'obtenons donc jamais votre mot de passe. GitHub donne à la page une clé valable huit heures au plus. Elle n'est que dans la mémoire de la page et disparaît quand vous la fermez ou la rechargez. Dans vos paramètres sur GitHub, vous pouvez retirer l'autorisation à tout moment. Voir la [déclaration de confidentialité de GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Après votre connexion, votre navigateur obtient directement de GitHub votre nom, votre photo et la liste de vos dépôts.
- Sans Git, vous n'avez besoin d'aucune connexion, et rien de tout cela ne se produit.
- Quand vous restaurez ou recherchez des packages, votre navigateur contacte nuget.org et toute autre source de packages que vous avez ajoutée. Ils reçoivent votre adresse IP et les noms des packages. Voir la [déclaration de confidentialité de Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) pour nuget.org.
- Un programme que vous exécutez peut contacter d'autres serveurs de lui-même.
- Il n'y a pas de Google Analytics dans la version web. Si vous l'avez accepté sur opendevelop.net, votre navigateur envoie aussi ses deux cookies à ide.opendevelop.net ; nous ne les y utilisons pas.

Pour tout supprimer, supprimez les données d'ide.opendevelop.net dans votre navigateur. Les fichiers des dossiers de votre ordinateur restent.

## Questions {#questions}

Ouvrez une issue dans [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Les issues sont publiques ; n'y écrivez donc pas de données personnelles.
