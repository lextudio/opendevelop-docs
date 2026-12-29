# Page de démarrage et menu Aide

La **Page de démarrage** s'ouvre quand OpenDevelop démarre sans solution ni fichier à ouvrir. Elle énumère les solutions que vous avez déjà ouvertes.
Le menu **Aide** contient les liens vers les pages web du projet, la recherche de mises à jour et la fenêtre À propos.

Ces parties ont été essayées avec des versions de test de 6.0.0 sous Windows et sous macOS (puce Apple).

## La Page de démarrage {#the-start-page}

![La Page de démarrage avec quatre solutions récentes](../../manual/images/start-page.png)

La page est un onglet de la zone de documents, avec les parties suivantes :

- Une bannière avec le logo, le nom du produit, les mots **The .NET Workbench** et, à droite, la version.
- Le cadre **Choix du projet**. Il énumère vos solutions récentes. Chaque entrée montre le nom, la date de la dernière modification et le chemin. Les solutions qui n'existent plus
  sur le disque n'y figurent pas.
- Les boutons **Ouvrir une solution**, **Nouvelle solution** et **Ouvrir un dépôt GitHub...** sous la liste. Si vous vous êtes connecté à [GitHub](../../manual/github.md), votre nom figure à côté.
- La section **Apprendre**. Elle montre les premières [visites guidées](walkthroughs.md) que vous n'avez pas terminées, autant que la fenêtre peut en contenir. Choisissez-en une pour ouvrir ses étapes dans le volet **Visites guidées**, ou **Toutes les visites guidées** pour la liste complète. **Masquer** retire la section. Pour la retrouver, choisissez **Aide > Visites guidées** et cochez **Afficher sur la page de démarrage** en bas du volet.
- En bas, la mention de copyright et l'indication qu'OpenDevelop est sous licence MIT.

### Rouvrir la page {#open-the-page-again}

Choisissez **Affichage > Afficher la page de démarrage**. La page ne s'ouvre au démarrage que si rien d'autre n'est chargé. D'après le code du programme, une solution ou un fichier que
vous passez en ligne de commande compte comme chargé, et il n'y a alors pas de Page de démarrage ; je ne l'ai pas essayé. Je n'ai pas trouvé de paramètre qui désactive la page.

### Ouvrir une solution récente {#open-a-recent-solution}

Cliquez sur le nom de la solution, ou sélectionnez son entrée et appuyez sur Entrée. La solution s'ouvre et la Page de démarrage se ferme d'elle-même. Si vous n'avez pas encore approuvé le dossier, OpenDevelop demande d'abord si vous [faites confiance à ses auteurs](../../manual/workspace-trust.md).

Un clic droit sur une entrée ouvre un menu avec deux commandes :

- **Ouvrir le dossier conteneur dans l'Explorateur** montre le dossier de la solution dans le gestionnaire de fichiers de votre système.
- **Supprimer de la liste des projets récents** retire l'entrée de la liste. Les fichiers de la solution restent.

### Non essayé {#not-tried}

**Ouvrir le dossier conteneur dans l'Explorateur**, la page après la connexion à GitHub, et la page sous Linux.

## Le menu Aide {#the-help-menu}

Le menu contient les entrées suivantes :

| Entrée | Effet |
|---|---|
| Aide contextuelle (F1) | Grisée lors de l'essai, où rien n'était ouvert. Non essayée dans d'autres cas. |
| Rubriques d'aide (Alt+F1) | Ouvre `https://github.com/lextudio/OpenDevelop/blob/master/README.md` dans votre navigateur, d'après la définition du menu. Je n'ai pas cliqué dessus. |
| Visites guidées | Ouvre le volet contenant toutes les [visites guidées](walkthroughs.md). |
| Web | Une liste de liens, voir ci-dessous. |
| Rechercher des mises à jour… | Cherche une version plus récente. Consultez [Installation](installation.md#updates). |
| À propos de... | Ouvre la fenêtre À propos. |

OpenDevelop n'a pas de visionneuse d'aide : l'entrée **Rubriques d'aide** ouvre une page web.

### Le sous-menu Web {#the-web-submenu}

Les liens mènent à OpenDevelop sur GitHub, à la documentation, aux téléchargements, au signalement d'un problème, aux informations pour contribuer, aux mentions relatives aux tiers et au parrainage d'OpenDevelop, puis
aux projets sur lesquels OpenDevelop s'appuie : AvalonEdit, AvalonDock, ILSpy, LibreWPF et SharpDbg. Les entrées et leurs adresses web viennent
de la définition du menu. Je ne les ai pas ouvertes.

### La fenêtre À propos {#the-about-window}

**Aide > À propos de...** ouvre **À propos d'OpenDevelop**. Son onglet **À propos** dit ce qu'est OpenDevelop et indique la version, la version de .NET,
le système d'exploitation, la culture, si le processus est en 32 ou 64 bits, et la mémoire utilisée. L'onglet **Informations de version** n'a pas été ouvert.
Sous les onglets, la fenêtre montre la version et le copyright. Citez cette fenêtre quand vous signalez un problème ; consultez
[Résolution des problèmes](troubleshooting.md).
