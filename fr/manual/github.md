# GitHub

OpenDevelop peut montrer vos dépôts sur GitHub, en cloner et en ouvrir un. Cette page concerne la version de bureau. La [version web](web.md#git) se connecte différemment.

Vous n'avez pas besoin d'un compte GitHub pour utiliser OpenDevelop, et il ne vous demande jamais de vous connecter de lui-même.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Travailler avec GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Ce qu'apporte la connexion {#what-a-sign-in-adds}

| Pour | Sans connexion | Connecté |
|---|---|---|
| Créer, modifier, générer et déboguer des projets | Oui | Oui |
| Cloner des dépôts publics | Oui | Oui |
| Voir et rechercher vos dépôts | Non | Oui |
| Cloner des dépôts privés | Si Git peut se connecter | Oui |
| Pousser des modifications sur GitHub | Si Git peut se connecter | Si Git peut se connecter |

La connexion sert à la liste et au clonage. Quand vous faites ensuite un pull ou un push, `git` utilise sa propre connexion, comme dans un terminal.

## Cloner et ouvrir un dépôt {#clone-and-open-a-repository}

Vous avez besoin de `git` sur votre ordinateur.

1. Choisissez **Fichier > Ouvrir un dépôt GitHub**, ou le bouton de la Page de démarrage.
2. Sélectionnez l'un de vos dépôts. **Rechercher des dépôts** et la liste des propriétaires raccourcissent la liste. Pour tout autre dépôt, saisissez `owner/name` ou son adresse sur github.com dans **Dépôt**.
3. Choisissez une autre **Branche** ou un autre **Dossier** si vous le souhaitez.
4. Choisissez **Cloner**.

**Annuler** arrête un clonage en cours et supprime son nouveau dossier.

OpenDevelop obtient aussi les sous-modules. Puis il ouvre la solution, ou à défaut un projet ou le `README.md`. Si le dépôt est déjà dans le dossier, le bouton est **Ouvrir**.

Un dossier nouveau pour OpenDevelop peut d'abord demander votre [confiance](workspace-trust.md).

## Se connecter {#sign-in}

1. Choisissez **Se connecter** à l'extrémité droite de la ligne de menus. Un tableau montre ce qu'apporte la connexion.
2. Choisissez-y **Se connecter**. OpenDevelop affiche un code.
3. Choisissez **Copier le code et ouvrir GitHub**. Votre navigateur s'ouvre.
4. Saisissez le code sur GitHub et autorisez l'application **OpenDevelop Desktop**. Elle peut seulement lire vos dépôts. La version web utilise une autre application.

Votre image et votre nom remplacent alors **Se connecter**. Ne saisissez qu'un code qu'OpenDevelop vous montre, jamais un code que quelqu'un vous envoie.

OpenDevelop n'obtient jamais votre mot de passe. Il conserve la connexion dans le magasin de secrets de votre système ; vous restez donc connecté après un redémarrage :

| Système | Magasin |
|---|---|
| Windows | Gestionnaire d'informations d'identification |
| macOS | Trousseau |
| Linux | Le trousseau de votre bureau, via le programme `secret-tool`. Sans ce programme, la connexion prend fin avec OpenDevelop |

## S'il manque un dépôt privé {#if-a-private-repository-is-missing}

OpenDevelop ne voit que les dépôts privés auxquels vous avez donné accès à l'application :

1. Cliquez sur votre nom dans la ligne de menus et choisissez **Gérer l'accès aux dépôts**.
2. Sur GitHub, choisissez le compte ou l'organisation, puis les dépôts. Une organisation peut devoir l'approuver.
3. Revenez à **Ouvrir un dépôt GitHub** et choisissez **Actualiser**.

## Se déconnecter {#sign-out}

Cliquez sur votre nom et choisissez **Se déconnecter**. Cela supprime la connexion de votre ordinateur. Pour retirer aussi l'autorisation, supprimez **OpenDevelop Desktop** dans [vos paramètres sur GitHub](https://github.com/settings/apps/authorizations).

Cette page a été écrite à partir du code source. Personne ne s'est encore connecté avec un vrai compte dans la version de bureau, et je n'ai pas non plus essayé les autres étapes.
