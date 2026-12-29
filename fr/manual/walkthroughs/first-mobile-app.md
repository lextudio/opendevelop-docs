<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Votre première application mobile

Installez les outils pour Android ou iOS, puis générez, exécutez et déboguez une application.

Ceci est la visite guidée **Votre première application mobile** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Installer la charge de travail .NET {#workload}

Ouvrez le volet « Terminal » et exécutez cette ligne pour Android :

```bash
dotnet workload install android
```

Pour iOS, il vous faut un Mac et cette ligne :

```bash
dotnet workload install ios
```

Si la commande demande des droits d'administrateur, placez sudo devant sous macOS et Linux, ou exécutez-la en tant qu'administrateur sous Windows.

## 2. Installer les outils de la plateforme {#tools}

Android : installez un JDK 17. Choisissez ensuite Outils > Gestionnaire du SDK Android, cochez la plateforme la plus récente, ainsi que Platform-Tools, Build-Tools et Emulator dans l'onglet Tools, puis appuyez sur « Appliquer les modifications ».

iOS : installez Xcode depuis l'App Store et ouvrez-le une fois.

## 3. Préparer un appareil {#device}

Ouvrez le Gestionnaire d'appareils, créez un émulateur Android ou un simulateur iOS et démarrez-le. Le premier démarrage prend quelques minutes.

Bouton dans l'IDE : **Gestionnaire d'appareils**

## 4. Créer l'application {#create}

Choisissez Fichier > Nouveau > Solution, puis « Android Application » ou « iOS Application ». Entrez un nom et créez la solution.

## 5. Choisir où elle s'exécute {#target}

La liste à côté du bouton Exécuter de la barre d'outils contient les appareils, émulateurs et simulateurs. « Automatique » en prend un qui est prêt.

## 6. Exécuter l'application {#run}

Appuyez sur F5. OpenDevelop génère l'application, l'installe sur l'appareil et la démarre. La première fois prend quelques minutes ; le volet « Sortie » indique l'avancement.

## 7. S'arrêter à un point d'arrêt {#breakpoint}

Placez un point d'arrêt dans MainActivity.cs, dans la méthode OnCreate, ou pour iOS dans AppDelegate.cs, dans la méthode FinishedLaunching. Appuyez de nouveau sur F5. Le débogueur fonctionne comme avec un programme sur cet ordinateur.

## 8. Modifier l'application {#change}

Recherchez "Hello, Android!" ou "Hello, iOS!" dans le projet, écrivez votre propre texte et appuyez sur F5.

## 9. L'exécuter sur votre téléphone {#phone}

Android : activez le débogage USB dans les options pour les développeurs du téléphone, puis connectez-le.

iOS : jumelez l'iPhone ou l'iPad avec le Mac. Le projet a aussi besoin d'une identité de signature et d'un profil de provisionnement.

Le téléphone apparaît alors dans la liste à côté du bouton Exécuter.

[En savoir plus sur les appareils iOS](../../../manual/ios-apps.md)

## En savoir plus {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
