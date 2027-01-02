# Aspire

[Aspire](https://aspire.dev/) démarre un ensemble de services à partir d'un seul projet C#, l'**AppHost**. L'AddIn Aspire crée de telles applications et les exécute depuis OpenDevelop, avec votre propre outil en ligne de commande `aspire`.

> **Nouveau et en préversion.** L'AddIn fait partie de la release `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) et fonctionne avec OpenDevelop 6.0.0 et version ultérieure. Installez-le depuis le **Gestionnaire d'AddIns**, comme le décrit [AddIns supplémentaires](extra-addins.md).

## Ce qu'il vous faut {#what-you-need}

- La **CLI Aspire**. Voir [comment l'installer](https://aspire.dev/get-started/install-cli/). J'ai utilisé la version 17.0.2.
- Le SDK .NET.
- Docker ou Podman uniquement pour les ressources qui s'exécutent dans des conteneurs, comme un cache Redis.

OpenDevelop cherche `aspire` dans le chemin de **Outils > Options > Outils > Aspire**, puis dans la variable `OD_ASPIRE`, puis dans le `PATH` et les dossiers d'installation habituels. La CLI utilise le SDK .NET que vous avez choisi dans **Outils > Options > .NET SDK**. Dans un dossier que vous n'approuvez pas, **Add Aspire Support**, **Run** et **Add an Integration** ne s'exécutent pas.

## Démarrer avec Aspire {#start-with-aspire}

**Une nouvelle application.** Choisissez **Fichier > New Aspire App...**, ou le même bouton dans la fenêtre Aspire. Indiquez un dossier et un nom. OpenDevelop crée la solution de démarrage Aspire (un AppHost, des paramètres de service par défaut, un front-end web et une API), l'ouvre et fait de l'AppHost le projet de démarrage. La première fois, les modèles sont aussi téléchargés.

**Une solution existante.** Choisissez **Add Aspire Support...** dans le menu contextuel de la solution ou d'un projet web, et sélectionnez les projets qu'Aspire démarre. Un nouveau projet AppHost est ajouté à la solution et devient le projet de démarrage. Si la solution a déjà un AppHost, les projets y sont ajoutés. Vos projets de service ne sont pas modifiés. Pour connecter un service à un autre, utilisez vous-même `WithReference` dans le code de l'AppHost.

## Exécuter avec F5 {#run-with-f5}

Avec l'AppHost comme projet de démarrage, **F5** démarre l'AppHost et ses services .NET depuis l'IDE, sans la commande `aspire`. Les conteneurs et les autres programmes sont toujours démarrés par Aspire.

- Le débogueur s'attache, dès le démarrage du programme, à chaque service qui a un point d'arrêt ou qui utilise une bibliothèque qui en a un. Il débogue l'AppHost si l'AppHost a un point d'arrêt. Sans point d'arrêt, rien n'est débogué et la fenêtre Aspire l'indique.
- Pour ne déboguer qu'un seul projet, faites un clic droit dessus dans la fenêtre Aspire et choisissez **Debug This Project on F5**.
- Quand plusieurs programmes sont débogués, voir [Déboguer plusieurs programmes](debugging.md#debug-several-programs).
- **Ctrl+F5** exécute tout sans le débogueur. **Maj+F5** arrête l'AppHost et tous les services.
- Un service situé hors de la solution, ou un fichier C# seul, s'exécute mais n'est pas débogué.
- Le navigateur ne s'ouvre pas tout seul. Utilisez **Open the Aspire Dashboard** dans la fenêtre Aspire.
- La sortie de l'AppHost est dans le volet Sortie, catégorie **Aspire**. Si vous déboguez l'AppHost, la sortie Débogage la contient aussi, avec le jeton de connexion du tableau de bord. Supprimez le jeton avant de partager cette sortie.

## La fenêtre Aspire {#the-aspire-window}

Ouvrez-la avec **Outils > Aspire...**. La ligne sous la barre d'outils indique la version de la CLI, l'AppHost et s'il s'exécute.

| Bouton ou élément de menu | Ce qu'il fait |
|---|---|
| **Run** | Exécute `aspire run` dans le Terminal. La liste montre ensuite les ressources avec leur état, leur intégrité et leurs points de terminaison. |
| **Stop** | Arrête l'AppHost et ses ressources. |
| **Attach the Debugger** | S'attache au projet .NET sélectionné. Les points d'arrêt fonctionnent à partir de ce moment, et non dès le démarrage du programme. |
| **Follow the Selected Resource's Logs** | Ouvre un onglet du Terminal avec les journaux. |
| **Add an Integration** | Exécute `aspire add` dans le Terminal. |
| **Check Environment** | Exécute `aspire doctor` et affiche le résultat dans un message. |
| **Open the Aspire Dashboard** | Ouvre le tableau de bord dans votre navigateur. |

Le menu contextuel d'une ressource permet aussi de l'ouvrir dans le navigateur et de la démarrer, l'arrêter, la redémarrer ou la regénérer.

## Le certificat de développement HTTPS {#the-https-development-certificate}

**Run** ne change jamais ce à quoi votre ordinateur fait confiance. Si le Terminal indique que le certificat de développement HTTPS n'est pas approuvé et que vous voulez l'approuver, exécutez ceci vous-même. Votre système vous demande votre mot de passe.

```bash
aspire certs trust
```

## Secrets {#secrets}

La commande `aspire describe` affiche l'environnement complet de chaque ressource, secrets compris. Relisez sa sortie avant de la copier dans un rapport de bogue.

## Ce qui a été essayé {#what-was-tried}

Sous macOS avec une puce Apple, une version de test de 6.0.0 et la CLI Aspire 17.0.2, sans runtime de conteneurs, au moyen de l'automatisation de l'IDE. Les vérifications se trouvent dans `tests/check-aspire.py`.

- **Add Aspire Support** sur une solution avec deux projets web, **Run**, attachement du débogueur et arrêt à un point d'arrêt, et **Stop**.
- **Fichier > New Aspire App**, exécuté comme commande et non cliqué à la souris.
- **Follow Logs** et **Add an Integration** ont ouvert leurs onglets du Terminal. Je n'ai pas lu les journaux ni ajouté d'intégration.

Avec une version de test ultérieure, F5 avec un point d'arrêt dans chacun de deux services a aussi été essayé : les deux ont été débogués et se sont arrêtés à leur ligne, et **Stop** les a terminés. Le reste de [Exécuter avec F5](#run-with-f5) n'a pas été essayé.

Non essayés : le bouton pour une nouvelle application, le menu d'un projet seul, les boutons du tableau de bord et des points de terminaison, le résultat de **Check Environment**, le démarrage et l'arrêt de ressources individuelles, la page d'options, les ressources dans des conteneurs, Windows et Linux.
