# Applications Android : générer et exécuter dans l'émulateur

Cette page parcourt une petite application Android, du modèle à un émulateur Android, d'abord avec la ligne de commande puis avec **Déboguer** dans OpenDevelop. Pour installer le SDK Android et créer des émulateurs, voir [SDK Android et émulateurs](android.md).

![L'application du modèle en cours d'exécution dans l'émulateur Android](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Votre première application mobile](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Ce qu'il vous faut d'abord {#what-you-need-first}

- La **charge de travail Android** de .NET : `dotnet workload install android`.
- Le SDK Android (voir [SDK Android et émulateurs](android.md)) avec la plateforme ciblée par le modèle, et un émulateur (AVD).
- Un **JDK 17**. Les outils de génération rejettent certaines autres versions ; la machine utilisée ici avait les JDK 8, 11, 17 et 25 installés, et le 17 a été utilisé.

## Créer et générer l'application {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Cela a échoué au début** avec `error XA5207: Could not find android.jar for API level 37.0`. Le modèle cible le niveau d'API le plus récent, et la génération a cherché le SDK dans `~/Library/Developer/Xamarin/android-sdk-macosx`, et non dans `~/Library/Android/sdk`, où Android Studio et le gestionnaire de SDK d'OpenDevelop le placent. Les générations de l'IDE trouvent ce dossier (voir [Quel SDK Android est utilisé](android.md#which-android-sdk-is-used)) ; en ligne de commande, installez la plateforme nommée dans le message ou indiquez à la génération où se trouve le SDK :

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Cette génération a pris environ une minute et a produit `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` rend l'APK installable avec un simple `adb install` ; sans lui, une version Debug attend le déploiement rapide de l'IDE.

Démarrez un émulateur (**Outils > Gestionnaire d'appareils...** ou `emulator -avd NAME` ; ajoutez `-no-window` pour un émulateur sans fenêtre), puis :

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Le nom de l'activité contient un hachage généré ; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` affiche le vôtre. L'application a affiché « Hello, Android! ».

## L'exécuter depuis OpenDevelop {#run-it-from-opendevelop}

1. Choisissez **Fichier > Ouvrir** et sélectionnez `AndroidApp.csproj` ; OpenDevelop crée un `AndroidApp.sln` à côté.
2. Démarrez l'émulateur. Le choix de l'appareil pour le projet propose **Automatique** et chaque appareil ou émulateur connecté (ici `emulator-5554`).
3. Choisissez **Déboguer > Exécuter** (F5). La sortie **Débogage** a indiqué « Connecting to Android debug adapter... » puis « Connected to Android debug adapter », environ une minute après le démarrage, et l'application s'exécutait dans l'émulateur.

## Ce qui a été essayé {#what-was-tried}

Sous macOS (puce Apple) avec la charge de travail Android 37.2, un émulateur Android 15 arm64 et OpenDevelop 6.0 : la génération, l'installation et le lancement en ligne de commande, et **Déboguer > Exécuter**, qui a connecté l'adaptateur de débogage et exécuté l'application. L'exécution dans l'IDE a eu lieu après la génération en ligne de commande ci-dessus ; le volet **Débogage** n'a donc montré aucune sortie de génération ; on n'a **pas** vérifié si l'IDE génère de lui-même avec le même paramètre de SDK. **Non essayé :** les points d'arrêt dans une application Android, le Rechargement à chaud, les appareils réels, les versions release et la signature, Windows et Linux, les applications Android MAUI.
