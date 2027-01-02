# AddIns supplémentaires (préversion)

Le dépôt [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publie des AddIns qui ne sont pas livrés dans le package d'OpenDevelop. Installez-les depuis le **Gestionnaire d'AddIns** quand vous en avez besoin.

> **Moins stables, moins de support.** Ces AddIns sont moins stables que ceux livrés avec OpenDevelop. Ils bénéficient aussi de moins de support. Attendez-vous à des éléments manquants, des libellés non traduits et des fonctionnalités qui ne marchent pas sur toutes les plateformes. Signalez les problèmes dans les [issues d'OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Les installer {#install-them}

OpenDevelop 6.0 approuve `lextudio/opendevelop-addins` d'emblée. Ses AddIns sont répertoriés sous **Disponible** dans **Outils > Gestionnaire d'AddIns**. Ils proviennent des releases GitHub de ce dépôt sous forme de fichiers `.odaddin`.

1. Ouvrez **Outils > Gestionnaire d'AddIns**.
2. Sélectionnez un AddIn dans **Disponible** et choisissez **Installer**. Aucune boîte de dialogue de confirmation n'apparaît.
3. Redémarrez OpenDevelop. L'AddIn est chargé après le redémarrage.

Le gestionnaire propose la release la plus récente du dépôt. S'il en montre encore une plus ancienne, ou n'affiche pas un nouvel AddIn, choisissez **Actualiser** : la liste peut provenir d'une visite antérieure.

La release actuelle est `v6.0.2`, et elle fonctionne avec OpenDevelop 6.0.0 et version ultérieure. Elle ajoute neuf AddIns : Python, PowerShell, le débogueur Firefox, le concepteur .NET MAUI, Aspire, Azure Functions, AWS Lambda, Google Cloud et Copilot CLI for Chat. Les autres AddIns sont les mêmes que dans la `v6.0.1`. Les notes de version de [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) et de [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) énumèrent les changements et les problèmes connus.

Un AddIn qui ne prend pas en charge votre système n'est pas installé. Sous macOS, **C++ Binding** affiche « Cpp Binding cannot be installed here: it supports only windows, and this is macos. » **File Type Registerer** n'est pas non plus installé sous macOS.

Les 29 AddIns de `v6.0.2` représentent ensemble un téléchargement d'environ 330 Mo. Le concepteur Uno et WinUI en représente 117 Mo, le concepteur .NET MAUI 87 Mo et Stride Game Studio 70 Mo.

## Les AddIns {#the-addins}

J'ai installé 14 AddIns de `v6.0.1` dans OpenDevelop 6.0.1 sous macOS (puce Apple) : tous sauf Profileur, Couverture de code, Container Manager, File Type Registerer, Stride Game Studio et C++ Binding. Tous se sont chargés. Là où la dernière colonne mentionne `v6.0.1`, je l'ai constaté avec cette release. Le reste vient de versions de test et de release candidates antérieures, sous macOS si aucun autre système n'est mentionné. Sous Windows, les développeurs ont installé trois AddIns de la release `v6.0.0-rc12` avec le Gestionnaire d'AddIns, dans une version de test tardive de 6.0.0 : C++ Binding, Reporting et Workflow Designer. Tous trois se sont chargés. Des versions légèrement plus anciennes des autres s'y chargeaient aussi. Sous Ubuntu, les développeurs ont installé Workflow Designer et Code Coverage avec le Gestionnaire d'AddIns : Workflow Designer a été utilisé, avec ses boîtes de dialogue au-dessus d'une fenêtre flottante, et Code Coverage s'est seulement chargé.

| AddIn | Ce qu'il fait | Où le trouver | Ce qui a été observé |
|---|---|---|---|
| [Python](python.md) | Complétion, exécution, débogage et tests pour Python | Ouvrir un fichier `.py` | Les couleurs et le message concernant ty |
| [PowerShell](powershell.md) | Complétion, exécution et débogage de scripts | Ouvrir un fichier `.ps1` | La complétion fonctionne |
| [Débogueur Firefox](web-projects.md#debug-in-firefox) | Débogue les pages dans Firefox | Une configuration `launch.json` de type `firefox` | Est proposé pour un dossier |
| [Concepteur .NET MAUI](maui-designer.md) | Conçoit des pages MAUI | Ouvrir un fichier MAUI `.xaml` | Fonctionne, avec des lacunes |
| [Copilot CLI for Chat](chat.md#github-copilot) | Ajoute GitHub Copilot à Chat | **Affichage > Chat** | Figure parmi les agents |
| HTTP Client | Envoie des requêtes depuis des fichiers `.http` | **Outils > HTTP Client** | Fonctionne |
| Editeur de ressources | Modifie les fichiers `.resx` | Ouvrir un fichier `.resx` | Fonctionne |
| Boîte à outils Expressions Rationnelles | Teste des expressions régulières | **Outils > Boîte à outils Expressions Rationnelles** | Fonctionne |
| [Hex Editor](#hex-editor) | Affiche les fichiers binaires en hexadécimal | **Ouvrir avec...** sur un fichier dans **Projets** | Fonctionne |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Conçoit des activités Windows Workflow Foundation (CoreWF) | Ouvrir un fichier `.xaml` de workflow | Fonctionne |
| MewUI Designer | Conçoit des fenêtres Aprillz.MewUI | Ouvrir un fichier `.mxaml` | Fonctionne |
| [GTK Designer](#gtk-designer) | Conçoit des fenêtres pour GTK 4 | Ouvrir un fichier `.ui` pour GTK 4 | Fonctionne sous Windows ; `v6.0.1` sous macOS aussi |
| [Concepteur Uno et WinUI](#uno-and-winui-designer) | Conçoit du XAML pour Uno Platform et WinUI | Ouvrir un fichier `.xaml` d'un tel projet | Nouveau dans `v6.0.1` |
| Diagramme de classes | Dessine les types d'un projet | **Diagramme de classes** dans le menu contextuel du projet | Fonctionne, avec des lacunes |
| Profileur | Enregistre des profils de processeur et d'allocations | **Analyses > Profileur** | Fonctionne, avec des lacunes |
| Couverture de code | Montre quel code les tests ont exécuté | **Analyses > Test > Lancer tous les tests sous couverture de code** | Fonctionne, avec des lacunes |
| Container Manager | Répertorie les conteneurs et les images | **Affichage > Conteneurs** | Partiellement |
| [Google Cloud](google-cloud.md) | Montre `gcloud`, les services Cloud Run et leurs journaux, et déploie sur Cloud Run | **Outils > Google Cloud...** | S'ouvre |
| [AWS Lambda](aws-lambda.md) | Montre `aws`, les fonctions Lambda et leurs journaux, et déploie sur Lambda | **Outils > AWS Lambda...** | S'ouvre |
| [Azure Functions](azure-functions.md) | Crée et exécute localement des projets Azure Functions | **Outils > Azure Functions...** | S'ouvre |
| [Aspire](aspire.md) | Crée des applications Aspire, exécute l'AppHost et attache le débogueur | **Outils > Aspire...** | Fonctionne, avec des lacunes |
| Explorateur de bases de données | Parcourt les connexions aux bases de données | **Affichage > Explorateur de bases de données** | Le volet s'ouvre |
| Code Quality | Montre des matrices de dépendances d'assemblys | **Analyses > Analyser la qualité du code** | S'ouvre |
| Icon Editor | Modifie les fichiers `.ico` | Ouvrir un fichier `.ico` | Fonctionne sous Windows ; `v6.0.1` affiche une icône sous macOS aussi |
| AddIn Scout | Parcourt l'arbre AddIn chargé | **Outils > AddIn Scout** | Fonctionne dans `v6.0.1` |
| File Type Registerer | Enregistre les types de fichiers d'OpenDevelop | **Outils > Options > Général > Association de fichiers** | Windows uniquement |
| [Reporting](#report-designer) | Conçoit des rapports | Ouvrir un fichier `.srd` | Fonctionne sous Windows, avec des lacunes ; `v6.0.1` en ouvre un sous macOS |
| [Stride Game Studio](#stride-game-studio) | Héberge les éditeurs de ressources et de scènes de Stride | Ouvrir le fichier `.sdpkg` d'un jeu Stride | Fonctionne, avec des lacunes |
| [C++ Binding](cpp-projects.md) | Ouvre et génère des projets C++ | Ouvrir un fichier `.vcxproj` | Fonctionne sous Windows, avec des lacunes. Windows uniquement |

Pour les neuf AddIns nouveaux de la `v6.0.2`, les développeurs les ont tous installés avec le Gestionnaire d'AddIns dans OpenDevelop 6.0.2 sous Ubuntu (ARM64). Tous ont été répertoriés et chargés. La dernière colonne indique ce qui y a été constaté. Les pages des AddIns en disent davantage.

## Notes par AddIn {#notes-per-addin}

### HTTP Client {#http-client}

Les fichiers `.http` reçoivent la coloration syntaxique. Placez le point d'insertion sur une requête et choisissez **Outils > HTTP Client > Send HTTP Request**, ou la même commande dans le menu du clic droit. La réponse s'ouvre dans un nouveau document avec la ligne d'état, les en-têtes et le corps.

Toutes les commandes de cet AddIn sont dans **Outils > HTTP Client**.

Cela fonctionne bien avec un projet ASP.NET Core. Le modèle `webapi` crée `Api.http` avec une requête `GET {{Api_HostAddress}}/weatherforecast/` :

1. Exécutez le projet avec **Exécuter ce projet sans débogueur**. La fenêtre Sortie affiche l'adresse, par exemple `Now listening on: http://localhost:5104`. `@Api_HostAddress`, en haut de `Api.http`, a la même adresse.
2. Placez le point d'insertion sur la ligne `GET` et envoyez-la. La réponse montre `HTTP/1.1 200 OK` et les prévisions au format JSON.

Le document de réponse s'ouvre comme non modifié ; **Enregistrer Tout** et les générations ne vous demandent donc pas de l'enregistrer.

Une requête qui échoue affiche une fenêtre d'erreur avec la raison, par exemple « Request failed: Connection refused (127.0.0.1:18766) ». Choisissez **Continuer** pour la fermer.

### Editeur de ressources {#resource-editor}

Il montre le **Nom**, le **Type**, le **Contenu** et le **Commentaire** de chaque ressource, avec une zone **Filtre**.

### Hex Editor {#hex-editor}

Un fichier binaire s'ouvre dans l'éditeur de texte. Pour le voir en hexadécimal, faites un clic droit dessus dans le volet **Projets**, choisissez **Ouvrir avec...** puis **Hex editor**.

L'éditeur hexadécimal montre le décalage, les octets et le texte, 16 octets par ligne, avec les libellés de colonnes `0` à `F`. Quand l'éditeur est étroit, une barre de défilement horizontale déplace les octets et le texte, et la colonne de décalage reste en place.

La colonne de texte montre un caractère par octet : les caractères ASCII imprimables tels quels, et un point pour tout autre octet.

Faites glisser sur les octets dans l'une ou l'autre colonne pour les sélectionner. La sélection est surlignée dans cette colonne et entourée dans l'autre. Cliquer sur un octet y place le point d'insertion, et un cadre en pointillés marque le même octet dans l'autre colonne. Les deux fonctionnent quand la vue a défilé. La copie d'octets n'a pas été essayée.

### Workflow Designer et MewUI Designer {#workflow-designer-and-mewui-designer}

Tous deux s'ouvrent avec une vue **Design** et une vue source côte à côte, et une boîte à outils.

- **Workflow Designer :** créez un workflow à partir de l'un de ses modèles, ou ouvrez un fichier `.xaml` qui en contient un. Dans un projet console, la boîte à outils de `v6.0.1` répertorie 43 activités, et la ligne d'état indique le nombre d'activités du workflow.
- **MewUI Designer :** l'aperçu dessine la fenêtre.

Avec `v6.0.1` sous macOS, j'ai ajouté un workflow issu du modèle à un projet console, ajouté une activité **WriteLine** et exécuté le workflow jusqu'au bout. J'ai aussi ouvert un fichier `.mxaml`.

**Trouver une panne dans un workflow.** Sélectionnez une activité et choisissez le bouton **Point d'arrêt** au-dessus du design (Ctrl+E, B), puis **Exécuter**. Les boutons à côté permettent de poursuivre :

| Bouton | Ce qu'il fait | Touches |
|---|---|---|
| **Continuer** | Poursuit jusqu'au point d'arrêt suivant | Ctrl+E, D |
| **Step** | Passe à l'activité suivante, y compris une activité interne | Ctrl+E, S |
| **Pas-à-pas principal** | Passe à l'activité suivante de même niveau et exécute les activités internes sans arrêt | |
| **Pas-à-pas sortant** | Exécute jusqu'à la sortie de l'activité qui englobe celle-ci | |

Un point d'arrêt s'arrête avant l'exécution de son activité, et il reste lié à l'activité quand vous modifiez le workflow. Les étapes d'un organigramme qui ne sont pas reliées sont aussi montrées. Les développeurs ont essayé un point d'arrêt et **Pas-à-pas principal** avec la release `v6.0.0-rc12` sous Windows. Les autres boutons et le reste de ce paragraphe suivent les notes de la release et le code source.

Le design montre l'activité à laquelle une exécution s'arrête.

Le moteur qui exécute le workflow vient de [Rehosted Workflow Designer](/fr/openavalon/showcase#rehosted-workflow-designer) d'Andrei Oros.

### GTK Designer {#gtk-designer}

Il ajoute un onglet **Design** aux fichiers `.ui` créés pour GTK 4. Les fichiers pour GTK 3 ne s'ouvrent que dans l'éditeur de texte. GTK 4 doit être installé sur votre ordinateur.

Un objet que vous renommez dans le concepteur reçoit aussi le nouveau nom dans le code, et **Défaire** annule les deux. Les développeurs ont ouvert une fenêtre avec le concepteur sous Windows. Je ne l'ai pas essayé.

Pendant que vous faites glisser un contrôle dans une boîte, une ligne montre où il ira. Cela nécessite OpenDevelop 6.0.1.

### Concepteur Uno et WinUI {#uno-and-winui-designer}

C'est le concepteur XAML pour les projets Uno Platform sous Windows, macOS et Linux, et pour les projets WinUI sous Windows, avec Hot Reload. Générez le projet avant d'ouvrir son XAML. L'aperçu d'un projet WinUI est toujours clair. Dans **Outils > Options**, conservez le Surface host, qui est le choix par défaut : le Microsoft WinUI host ne fait pas partie de l'AddIn. J'ai installé cet AddIn, mais je n'ai pas ouvert de projet avec lui.

### Concepteur de rapports {#report-designer}

L'AddIn **Reporting** conçoit des rapports, qui sont des fichiers `.srd`. Choisissez **Fichier > Nouveau > Fichier** et recherchez `report` pour en créer un vide. Un rapport a trois onglets : le design, son XML dans **XmlView** et un aperçu dans **WpfPreview**.

Vous travaillez à la souris :

- **Ajouter un élément :** faites-le glisser du volet **Boîte à outils** sur une section, ou sélectionnez-le là et dessinez-le. Il y a `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` et `Image`.
- **Le modifier :** déplacez-le, y compris dans une autre section, ou faites glisser ses poignées. Tracez un cadre autour de plusieurs éléments pour les sélectionner. Le volet **Propriétés** montre ce qu'ils ont en commun.
- **Autres commandes :** faites un clic droit sur un élément pour **Couper**, **Copier**, **Coller**, **Supprimer** et **Afficher Code**. Sur un endroit vide d'une section, seul **Coller** est présent. Les sections elles-mêmes ne peuvent pas être supprimées.

Un rapport de SharpDevelop 4 conserve ce que ce concepteur ne connaît pas quand vous l'enregistrez.

**Les groupes et le tri** se modifient dans **Propriétés** ou dans une boîte de dialogue. L'aperçu affiche des lignes d'exemple, et non les données de votre base de données, et il exporte au format PDF.

Ce qui ne fonctionne pas comme vous pourriez vous y attendre :

- `sum()` dans le pied de page additionne toutes les lignes du rapport, et non celles de la page, comme dans SharpDevelop 4.
- Un élément dont le texte dépasse 200 caractères peut ne pas pouvoir être supprimé.
- **Fichier > Ouvrir** par ses touches, Ctrl+O, ne fait rien tant que le design a le focus. Cliquez d'abord sur un autre volet.

Avec `v6.0.1` sous macOS, j'ai ouvert dans le concepteur un rapport créé à partir du modèle. Je ne l'ai pas modifié.

Les développeurs ont essayé le reste sous Windows avec leurs propres versions d'OpenDevelop et de l'AddIn. Avec la release `v6.0.0-rc12`, ils ont déplacé un élément, enregistré le rapport et ouvert le menu du clic droit. Les deux derniers points de la liste ont été constatés avec cette release.

### Stride Game Studio {#stride-game-studio}

Les développeurs d'OpenDevelop ont ouvert des scènes avec la release `v6.0.0-rc9` sous macOS. Un seul jeu Stride peut être ouvert à la fois.

Un jeu créé avec une version plus ancienne de Stride doit être mis à niveau, par exemple de 4.3 vers 4.4. OpenDevelop demande d'abord et énumère ce qui change :

- **Skip** ne change rien. Le jeu ne s'ouvre pas.
- **Upgrade** modifie le projet et ouvre le jeu. Le fichier projet d'origine est conservé dans un dossier `.stride-backup-` suivi de l'heure, à côté du jeu.

Une mise à niveau peut casser des ressources ; validez ou copiez donc le jeu auparavant. Redémarrez OpenDevelop après **Skip** : dans la release `v6.0.0-rc9`, aucun jeu Stride ne s'ouvre d'ici là, bien que le message indique que vous pouvez fermer le fichier et le rouvrir.

J'ai essayé les deux réponses avec un petit jeu sans ressources, dans une version de test d'OpenDevelop 6.0.0 sous macOS avec une puce Apple.

### Diagramme de classes {#class-diagram}

Choisissez **Diagramme de classes** dans le menu contextuel d'un projet dans le volet **Projets**. Cela crée `<project>.cd` et dessine les types du projet. La ligne d'état compte les types et leurs relations.

Les propriétés qu'un `record` déclare dans son constructeur principal ne sont pas montrées. Seules les propriétés du corps du record apparaissent.

### Profileur {#profiler}

**Analyses > Profileur > Profiler le projet actuel (CPU)** démarre le projet de démarrage et affiche une petite fenêtre, « Collecting samples... ». Utilisez le programme, puis choisissez **Arrêter et afficher le rapport**. Le rapport s'ouvre sous la forme `cpu.nettrace`, avec une chronologie et une **Arborescence des appels**. Ses fichiers sont conservés dans le dossier `.od/profiling` de la solution.

Pour un projet ASP.NET Core, l'essentiel de l'arborescence des appels était le processus `dotnet run` (`Microsoft.DotNet.Cli...`), et non l'application web. Le profileur n'a pas été essayé avec un projet console ou de bureau.

### Couverture de code {#code-coverage}

**Analyses > Test > Lancer tous les tests sous couverture de code** génère les tests, les exécute avec AltCover et ouvre le volet **Couverture de code**.

Avec un projet xUnit créé à partir du modèle `xunit`, le volet répertoriait les assemblys du framework de test (`xunit.core`, `Microsoft.TestPlatform...`) et signalait qu'aucun de leur code n'avait été visité. Le modèle n'a pas de projet testé. La couverture d'un projet testé distinct n'a pas été essayée.

### Container Manager {#container-manager}

Le volet **Conteneurs** a trouvé l'outil en ligne de commande `container` d'Apple et a affiché sa version et un compte, par exemple « 1 containers (1 running), 8 images ». La liste elle-même est restée vide. **Outils > Container Manager...** n'a pas été essayé.

L'AddIn colore aussi les Dockerfile. Voir [Coloration et complétion des Dockerfile](dockerfile.md).

**Déboguer un projet .NET dans un conteneur.** Je ne l'ai pas essayé. Le projet doit cibler .NET 10 ou plus récent.

- **Add Container Launch Profile**, dans le menu contextuel d'un projet, écrit un profil de lancement avec `"commandName": "Docker"`. Avec ce profil, F5 débogue le projet dans un nouveau conteneur Linux, et Ctrl+F5 l'y exécute. Le conteneur est supprimé quand le programme se termine.
- **Attach Debugger**, dans la liste des conteneurs, connecte le débogueur à un programme .NET dans un conteneur en cours d'exécution.
- Le [Rechargement à chaud](debugging.md#change-code-while-it-runs) C# fonctionne dans un conteneur. Avec F5, il n'a besoin de rien de plus. Avec **Attach Debugger**, le conteneur doit avoir été démarré avec `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` et doit exécuter la même version que celle du dossier de sortie du projet. Sinon, la sortie **Débogage** contient une ligne commençant par « No Hot Reload: » qui donne la raison, et vous pouvez déboguer sans lui.
- Juste après l'ouverture d'un projet, ses références sont encore en cours de chargement. OpenDevelop peut alors vous demander de réappliquer la modification un instant plus tard.

Le Rechargement à chaud a été testé avec une application console .NET 10 dans `container` d'Apple sous macOS avec une puce Apple. Les projets web, Docker, Podman, Windows et Linux n'ont pas été testés.

### Explorateur de bases de données {#database-explorer-and-chat}

Le volet affiche **Ajouter une connexion...** et un nœud **Bases de données**. Les développeurs ont établi une connexion à SQLite sous Linux et macOS. Je n'en ai essayé aucune.

[Chat](chat.md) fait partie d'OpenDevelop et n'est pas un AddIn que vous installez.

### Code Quality {#code-quality}

Il ouvre le **Code Quality Analyzer** avec un onglet **Matrice de dépendances**, les boutons **Ajouter un assembly** et **Ajouter l'assembly du projet actuel**, et « Please select an assembly ». Le chargement d'un assembly n'a pas été essayé.

### Boîte à outils Expressions Rationnelles {#regular-expressions-toolkit}

Il s'ouvre comme un onglet de document. Saisissez un motif dans **Regex** et du texte dans la zone en dessous, puis choisissez **Rechercher**. Les correspondances sont répertoriées avec leur **Valeur**, **Index**, **Fin**, **Longueur** et **Groupes**. Seul **Rechercher** a été essayé.

### AddIn Scout {#addin-scout}

L'onglet s'ouvre avec la liste des AddIns et de leurs chemins à gauche et les détails à droite.

### Icon Editor {#addins-that-did-not-work}

Il montre les images d'une icône dans toutes les tailles et profondeurs de couleur. Les développeurs l'ont essayé sous Windows, et j'ai ouvert une icône avec `v6.0.1` sous macOS.

### Règles StyleCop {#stylecop}

L'AddIn Source Analysis, qui vérifiait le code avec StyleCop, n'est plus publié. Si vous l'avez, supprimez-le dans le **Gestionnaire d'AddIns**. Il n'est pas nécessaire : [ajoutez le package NuGet](packages.md#add-a-package) `StyleCop.Analyzers` à votre projet C#. Quand vous générez, le compilateur signale les règles sous forme d'avertissements avec des numéros tels que SA1300. J'ai essayé la version 1.2.0-beta.556 du package avec un petit projet console sous macOS et `dotnet build`, pas dans l'IDE.

## Supprimer un AddIn {#remove-an-addin}

Sélectionnez-le dans **Installé** et choisissez **Désinstaller** ou **Désactiver**, puis redémarrez. Voir [AddIns](addins.md).
