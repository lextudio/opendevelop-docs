# Résolution des problèmes

Trouvez le symptôme, puis suivez le lien. Chaque entrée décrit quelque chose qui se produit dans l'OpenDevelop d'aujourd'hui.

## La génération ne démarre pas, ou échoue aussitôt {#the-build-does-not-start-or-it-fails-at-once}

- **La solution est en Mode restreint.** Une solution à laquelle OpenDevelop ne fait pas confiance peut être lue et modifiée, mais pas générée, exécutée,
  déboguée ni testée. Choisissez **Outils > Approbation de l'espace de travail** pour approuver son dossier. Consultez [Votre premier projet](first-project.md#open-a-project-you-already-have).
- **Le projet a besoin d'un .NET plus récent.** La génération utilise le SDK sélectionné dans **Outils > Options > Général > .NET SDK**. Si le projet
  cible une version de .NET que ce SDK ne prend pas en charge, sélectionnez un autre SDK, ou choisissez **Ajouter un chemin personnalisé** pour un SDK situé dans un
  dossier. Consultez [Installer OpenDevelop](installation.md#choose-the-net-sdk) et [Génération](building.md).
- **Le fichier projet est d'un ancien type.** OpenDevelop ne prend en charge que les projets de type SDK. Consultez
  [comment reconnaître et convertir un ancien projet](projects.md#sdk-style).

## La génération s'arrête sur MSB3086 et al.exe {#al-exe}

Sous Windows, avec le [MSBuild de Visual Studio](installation.md#build-tools), un projet avec des ressources dans une deuxième langue, comme `Strings.de.resx`, peut s'arrêter sur `MSB3086: Task could not find al.exe`. L'outil `al.exe` fait partie des outils du SDK .NET Framework. Il en va de même avec MSBuild hors d'OpenDevelop. Faites l'une de ces choses :

- Installez les outils du SDK .NET Framework avec Visual Studio Installer.
- Ajoutez ceci au fichier projet. Le SDK .NET écrit alors lui-même ces fichiers, sans `al.exe` :

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## La première génération est longue {#the-first-build-takes-a-long-time}

La première génération d'un projet télécharge ses packages NuGet, ce qui peut prendre quelques minutes. Un projet qui utilise OpenAvalon
le télécharge aussi. Les générations suivantes sont rapides. Consultez [Génération](building.md#packages).

## L'éditeur signale des erreurs que la génération n'a pas {#the-editor-marks-errors-that-the-build-does-not-have}

Avant la première génération, l'éditeur peut signaler des types et d'autres noms qu'il ne trouve pas encore. La génération
télécharge les packages et crée le code manquant, puis ces marques disparaissent. Générez la solution. Consultez
[Votre premier programme OpenAvalon](../ui-framework/first-program.md).

## Le mode Design est vide ou indique qu'il ne peut pas dessiner {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Un programme qui n'a jamais été généré n'a rien à montrer.** Générez d'abord la solution. Consultez [Concepteurs visuels](designers.md).
- **Sous macOS et Linux, un programme qui utilise le WPF de Microsoft ne peut pas être dessiné.** Le mode Design l'indique. Faites passer le projet à
  OpenAvalon. Consultez [Migrer un programme WPF ou Windows Forms](../ui-framework/migrating.md).
- **Le projet utilise un OpenAvalon plus récent que celui de l'IDE.** Le mode Design vous demande alors de mettre à jour OpenDevelop. Générer et exécuter le programme fonctionne toujours.
  Consultez [Mises à jour](installation.md#updates).
- **Un formulaire Windows montre des rectangles à la place de ses contrôles.** Sur un ordinateur lent, le premier formulaire que vous ouvrez après le démarrage de
  l'IDE peut rester à l'état d'ébauche filaire, dans un projet qui utilise OpenAvalon. Le concepteur dessine le formulaire de lui-même quand son image est prête. Votre code n'est pas affecté.

## Une boîte de message reste à l’écran sous Linux {#message-box-stays}

Avec X11, une boîte de message au-dessus d’une boîte de dialogue peut rester visible après avoir choisi **OK**, jusqu’à l’ouverture de la fenêtre suivante. Elle ne fait plus rien, et rien n’est perdu. C’est une limite connue d’OpenDevelop 6.0.1.

## Les fenêtres scintillent ou restent noires sous Linux avec Wayland {#wayland}

À partir de la 6.0.1, les fenêtres sont affichées d'une nouvelle manière sous Wayland, testée uniquement sur GNOME avec les pilotes Mesa. Si des fenêtres scintillent, restent noires ou cessent de se mettre à jour, démarrez OpenDevelop comme ceci et [indiquez-nous](https://github.com/lextudio/OpenDevelop/issues) votre pilote et votre bureau :

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Avec Wayland, le bouton **Arborescence d'éléments visuels en direct** du badge Hot Reload ne met pas OpenDevelop au premier plan. Passez vous-même à sa fenêtre.

## Un menu ou une touche se comporte bizarrement sous GNOME {#gnome}

- Un menu ouvert reste ouvert après un clic sur le bureau. Appuyez sur Échap pour le fermer.
- GNOME utilise lui-même Ctrl+Alt+F10. Pour **Forcer l'exécution jusqu'au curseur**, choisissez une autre touche dans **Outils > Options > Général > Clavier**.

## Le volet Tests unitaires ne montre aucun test, ou ne peut pas les exécuter {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Le volet n'exécute les tests que par Microsoft.Testing.Platform. Un projet créé avec le modèle xUnit, MSTest ou NUnit de .NET 10
utilise l'ancien exécuteur VSTest. Consultez [Utiliser Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## Un point d'arrêt n'est jamais atteint {#a-breakpoint-is-never-hit}

Générez la configuration Debug, et générez de nouveau si le code a changé depuis la dernière génération. Consultez
[Débogage](debugging.md#if-a-breakpoint-is-not-hit).

## Pas de suggestions, ou pas de couleurs, dans un fichier {#no-suggestions-or-no-colors-in-a-file}

Le langage d'un fichier est reconnu à son extension. Vérifiez-la d'abord. Une solution en Mode restreint n'a qu'une coloration
de base. Consultez [Polices, couleurs et thèmes](appearance.md) et [IntelliSense pour HTML](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Toujours bloqué {#still-stuck}

Ouvrez une issue sur [GitHub](https://github.com/lextudio/OpenDevelop/issues). Indiquez la version que vous utilisez, visible dans **Aide > À propos de...**,
votre système d'exploitation et ce que vous avez fait. Les questions et les idées y sont également les bienvenues.
