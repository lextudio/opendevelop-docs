# SDK Android et émulateurs

Deux fenêtres d'OpenDevelop concernent les outils Android : le **Gestionnaire du SDK Android** installe et supprime les composants du SDK Android, et le **Gestionnaire d'appareils** répertorie les appareils que les concepteurs peuvent cibler, émulateurs Android compris. Tous deux lancent les outils en ligne de commande du SDK Android (`sdkmanager`, `avdmanager`) et montrent ce qu'ils rapportent.

Ces fenêtres ont été essayées sous macOS (puce Apple) avec un SDK Android déjà installé dans `~/Library/Android/sdk`, et avec OpenDevelop 5.9.8 et une version de test de 6.0.0, comme indiqué ci-dessous. Windows et Linux n'ont pas été essayés.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Votre première application mobile](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Ouvrir les fenêtres {#open-the-windows}

Les deux entrées sont dans le menu **Outils** : **Gestionnaire du SDK Android...** et **Gestionnaire d'appareils...**.

## Quel SDK Android est utilisé {#which-android-sdk-is-used}

La génération et le débogage dans l'IDE utilisent le même SDK. L'IDE prend le premier des suivants :

1. `AndroidSdkDirectory`, si votre projet le définit.
2. Une variable d'environnement `AndroidSdkDirectory` avec laquelle l'IDE a été démarré.
3. Le dossier que vous avez choisi dans le Gestionnaire du SDK Android.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Le dossier habituel de votre système, par exemple `~/Library/Android/sdk` sous macOS.

Pour les dossiers des éléments 3 à 6, un dossier sans `platform-tools/adb` ou sans `platforms` est ignoré, sans qu'aucun message le signale. Une génération en ligne de commande ne lit pas le choix fait dans le Gestionnaire du SDK.

Sous macOS avec une puce Apple, une nouvelle application Android s'est générée dans l'IDE sans aucun paramètre de SDK, tandis que `dotnet build` en ligne de commande échouait avec XA5207 sur la même machine. Je n'ai pas essayé l'ordre ci-dessus, ni le débogage.

## Gestionnaire du SDK Android {#android-sdk-manager}

![La fenêtre du Gestionnaire du SDK Android](../../manual/images/android-sdk-manager.png)

La fenêtre s'intitule **SDK et outils Android**. De haut en bas :

- **Emplacement du SDK Android** est une zone avec une liste déroulante et un bouton **...** pour rechercher le dossier. Le SDK de test, dans `~/Library/Android/sdk`, a été trouvé sans aucun paramètre.
- Les onglets **Plateformes** et **Outils**. Chacun est une arborescence avec les colonnes Nom, Version, Taille et État. L'indication au-dessus de l'arborescence dit « Cochez ou décochez des éléments pour les installer ou les supprimer. »
- Un bouton en bas à gauche qui indique, par exemple, « 2 Updates Available », le compteur « Install: 0 » et le bouton **Appliquer les modifications**. **Appliquer les modifications** est grisé sur la capture d'écran, où rien n'est coché.

L'onglet **Plateformes** a un nœud par niveau d'API, par exemple « API Level 36 » et « Android 15.0 (API 35) », et un nœud par préversion. Un carré plein dans la case à cocher signifie qu'une partie seulement des packages sous le nœud est installée.

Sur la machine de test, l'outil a répertorié 613 packages, dont 13 installés : trois plateformes, quatre versions de Build-Tools, les Platform-Tools, deux versions des Command-line Tools, l'Emulator, une image système et un NDK. La lecture de la liste prend quelques secondes.

### Installer et supprimer des packages {#install-and-remove-packages}

Cochez le package, ou décochez un package installé, puis appuyez sur **Appliquer les modifications**. La colonne État affichait « À installer » pendant l'installation, puis « Installé ». Je n'ai pas vu le texte pendant une suppression.

J'ai essayé avec le petit package `sources;android-30` (« Sources for Android 30 »). Il a affiché « À installer », puis « Installé » après environ 20 secondes, et le dossier `~/Library/Android/sdk/sources/android-30` existait. Je l'ai supprimé de la même façon, et le dossier avait disparu. C'était dans une version de test de 6.0.0. Les développeurs d'OpenDevelop indiquent que l'installation d'un package dans 5.9.8 pouvait échouer avec « Broken pipe » ; je ne l'ai pas essayé dans 5.9.8. Les packages plus gros et les images système n'ont pas été essayés.

Non essayés : l'onglet **Outils**, le bouton **...**, le choix d'un autre emplacement du SDK et le bouton « Updates Available ».

## Gestionnaire d'appareils {#device-manager}

![La fenêtre du Gestionnaire d'appareils](../../manual/images/android-device-manager.png)

La fenêtre s'intitule **Gérer les appareils**. Elle comporte une liste pour chaque sorte d'appareil :

- **Cet ordinateur**,
- **Simulateurs iOS**, avec leur runtime et leur état,
- **Émulateurs Android**, avec leur niveau d'API et leur état.

Une ligne au-dessus de la liste indique si chaque source est prête, par exemple « iOS simulators: ready   Android emulators: ready ». La liste des émulateurs Android apparaît quelques secondes après l'ouverture de la fenêtre. La fenêtre la lit en exécutant `avdmanager list avd`. Sur la machine de test, elle montrait le seul appareil virtuel existant, `maui_preview_35`, avec le runtime « Android API 35 » et l'état Shutdown. J'ai vérifié qu'`avdmanager` répertorie le même appareil.

Les boutons à droite sont **Démarrer**, **Arrêter**, **Modifier...**, **Supprimer...** et **Masquer dans les sélecteurs**, puis **New iOS simulators...** et **Nouvel émulateur Android...**, et **Actualiser**. Les cinq premiers agissent sur la ligne sélectionnée et sont grisés tant que rien n'est sélectionné. **Actualiser** relit toutes les sources ; il a été essayé et la liste est restée la même.

Je n'ai pas pu sélectionner une ligne à la souris lors du test ; **Démarrer**, **Arrêter**, **Modifier...**, **Supprimer...** et **Masquer dans les sélecteurs** n'ont donc pas été essayés.

### Nouvel émulateur Android {#new-android-emulator}

![La fenêtre Create Android Virtual Device](../../manual/images/android-new-emulator.png)

**Nouvel émulateur Android...** ouvre la fenêtre **Create Android Virtual Device** :

- À gauche : **Nom**, **Appareil de base**, **Processeur**, **Système** et les cases à cocher **Google APIs** et **Google Play Store**.
- Au milieu : un tableau de propriétés avec une valeur pour chacune (Battery, caméras, cœurs de processeur, GPS, mode d'émulation GPU, densité LCD, mémoire (RAM), taille de la carte SD, etc.), un bouton à la fin de chaque ligne pour la supprimer, et **Ajouter une propriété** avec un bouton **Ajouter** pour en ajouter.
- À droite : **Détails**.
- **Annuler** et **Enregistrer** en bas.

Lors du test, les zones **Appareil de base** et **Système** étaient vides à l'ouverture de la fenêtre, et **Processeur** affichait `x86_64` alors que le Mac a un processeur arm64 et que l'image système installée est destinée à arm64. La seule image installée était `arm64-v8a` ; je n'ai pas vérifié si la fenêtre la propose. Je n'ai pas rempli le formulaire, ni appuyé sur **Enregistrer**, ni démarré d'émulateur.

## Ce qui n'a pas été essayé {#what-was-not-tried}

- La création, la modification, le démarrage, l'arrêt et la suppression d'un appareil virtuel.
- Le Gestionnaire d'appareils sous Windows et Linux, et le Gestionnaire du SDK Android sur tout système autre que macOS.
- L'exécution d'un programme sur un émulateur ou un téléphone.
