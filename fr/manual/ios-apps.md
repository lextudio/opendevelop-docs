# Applications iOS : générer et exécuter dans le simulateur

Cette page parcourt une petite application iOS, du modèle au simulateur iOS, d'abord avec la ligne de commande puis avec **Déboguer** dans OpenDevelop. Il faut un Mac : les outils iOS utilisent Xcode.

![L'application du modèle en cours d'exécution dans le simulateur iOS](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Votre première application mobile](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Ce qu'il vous faut d'abord {#what-you-need-first}

- Un Mac avec **Xcode** installé et ouvert une fois, afin qu'il ait accepté sa licence et installé les simulateurs.
- La **charge de travail iOS** de .NET : `dotnet workload install ios`. Vérifiez avec `dotnet workload list`.
- OpenDevelop n'a pas besoin d'identité de signature ni de compte Apple pour le simulateur. Un appareil réel, si : voir [Déboguer sur un iPhone ou un iPad](#debug-on-an-iphone-or-ipad).

## Créer et générer l'application {#create-and-build-the-app}

Dans un terminal :

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

La première génération a pris environ une minute. Elle a affiché un avertissement, indiquant que le fichier de paramètres Xamarin `Settings.plist` est obsolète ; la génération a tout de même réussi. L'application est dans `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Sur un Mac Intel, utilisez `iossimulator-x64`.

Pour la placer à la main sur un simulateur :

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

L'application a affiché « Hello, iOS! ».

## L'exécuter depuis OpenDevelop {#run-it-from-opendevelop}

1. Choisissez **Fichier > Ouvrir** et sélectionnez `IosApp.csproj`. OpenDevelop crée un `IosApp.sln` à côté.
2. Sous **Déboguer > iOS Simulator**, les choix sont **Automatique** et chaque simulateur que `xcrun simctl` répertorie, chacun avec sa version d'iOS. Celui qui est démarré a un point. Choisissez-en un ou laissez **Automatique**.
3. Choisissez **Déboguer > Exécuter** (F5). La sortie **Débogage** montre la génération, puis « Installing on iPhone 17 (iOS 27.2)... », et l'application démarre dans le simulateur avec le débogueur attaché.

**Soyez patient la première fois.** Avec **Automatique**, OpenDevelop a choisi un iPhone 17 sous iOS 27.2 qui n'avait jamais été démarré. L'étape d'installation a pris environ cinq minutes avant que l'application n'apparaisse, et la sortie **Débogage** ne montrait rien de nouveau entre-temps. Un simulateur déjà démarré auparavant et une deuxième exécution étaient beaucoup plus rapides : la génération seule a pris sept secondes. Si l'attente vous inquiète, démarrez vous-même le simulateur une fois (`xcrun simctl boot ...` et `xcrun simctl bootstatus ... -b`) avant la première exécution.

## Déboguer sur un iPhone ou un iPad {#debug-on-an-iphone-or-ipad}

L'application n'y est pas un processus de votre Mac ; le débogueur ne peut donc pas s'y attacher de l'extérieur. OpenDevelop place un petit agent (`SharpDbg.IosAgent`) dans l'application. L'agent s'exécute à l'intérieur de l'application et communique avec l'IDE par le câble USB ou par Wi-Fi.

**Ce qu'il vous faut.**

- Tout ce qui précède, et l'appareil appairé avec le Mac. Connectez-le avec un câble USB, ou mettez-le sur le même réseau que le Mac.
- Un compte Apple avec lequel Xcode est connecté. Un compte gratuit suffit pour essayer votre application : voir [Signer l'application](#sign-the-app).

**Étapes.**

1. Sous **Déboguer > Appareil iOS**, ou dans la liste déroulante à côté de **Exécuter** sur la barre d'outils, les appareils appairés que connaît `devicectl` sont répertoriés à côté des simulateurs. Un point marque ceux qui sont joignables, par câble ou Wi-Fi. Choisissez votre appareil. Le choix est enregistré avec le projet. Si l'application n'a pas encore de profil de provisionnement valide pour l'appareil, OpenDevelop demande [comment la signer](#sign-the-app) quand vous appuyez sur F5.
2. Appuyez sur F5. OpenDevelop génère l'application pour `ios-arm64` avec l'agent à l'intérieur, de sorte que le SDK iOS signe les deux. Il démarre l'application avec `devicectl` et se connecte à l'agent. Si un câble est branché, il utilise le câble. La sortie de l'application apparaît dans le volet **Débogage**.
3. Définissez des points d'arrêt, avancez pas à pas et consultez les variables. **Déboguer > Arrêter le processus** termine l'application sur l'appareil.

**Bon à savoir.**

- **iOS termine une application qui met environ 20 secondes à démarrer,** et le temps passé à un point d'arrêt compte. Quand je me suis arrêté dans `FinishedLaunching` plus longtemps que cela, l'application avait disparu et la session de débogage s'est terminée. Après le démarrage, il n'y a plus de telle limite : j'ai retenu l'application à un point d'arrêt dans un minuteur pendant 40 secondes, et elle a continué.
- **Automatique** désigne toujours un simulateur. Un appareil que vous avez choisi et qui n'est pas connecté provoque une erreur. OpenDevelop n'en choisit jamais un autre à votre place.
- L'application attend jusqu'à 15 secondes que l'IDE se connecte, car iOS termine une application trop longue à démarrer.
- Par Wi-Fi, le débogueur utilise le tunnel chiffré que macOS maintient entre le Mac et un appareil appairé. Le port de débogage n'est pas ouvert aux autres sur le réseau.
- L'attachement à une application déjà en cours d'exécution sur l'appareil n'est pas pris en charge.
- Si F5 juste après l'ouverture de la solution échoue avec `NETSDK1047`, appuyez de nouveau. Cela m'est arrivé une fois.

**Ce qui fonctionne et ce qui ne fonctionne pas.** J'ai essayé sur un iPad Pro (10,5 pouces) sous iOS 17.7 par USB, depuis un Mac à puce Apple avec Xcode 27.2, sur une version de développement.

| Fonctionne | Ne fonctionne pas sur un appareil |
|---|---|
| Points d'arrêt, y compris un ajouté pendant que l'application s'exécute, points d'arrêt sur fonction et message de journal sur un point d'arrêt | Une nouvelle valeur dans la fenêtre **Variables locales** |
| Pas-à-pas principal, détaillé et sortant, et **Interrompre** | Définir l'instruction suivante |
| Variables locales, membres d'un objet, Automatique et valeurs dans l'éditeur | Mémoire, Registres et Code Machine |
| Évaluation d'une expression, y compris qui appelle une méthode ou affecte une valeur, comme `count = 5` | |
| Pile des appels, threads, piles parallèles et modules chargés | |
| Arrêt sur une exception gérée, avec son type et son message sur une carte | |
| Sortie de l'application, **Exécuter sans débogueur**, et redémarrage d'une application déjà en cours | |
| **Redémarrer**, qui régénère le projet et redémarre l'application. Cela a pris 100 secondes | |

**Par Wi-Fi**, ces éléments ont été testés sur un iPad sous iOS 17.7 : démarrage, un point d'arrêt, variables locales, un message de journal sur un point d'arrêt, **Redémarrer** et **Arrêter le processus**.

**Non essayés :** un iPhone, des versions plus récentes d'iOS, la configuration Release, les conditions sur les points d'arrêt et un appareil non connecté.

## Signer l'application {#sign-the-app}

Apple ne laisse une application s'exécuter sur un appareil que si une équipe l'a signée. Les équipes proviennent des comptes de Xcode, car Apple ne permet qu'à Xcode de se connecter à un compte Apple.

**Outils > Options > Outils > Signature iOS** répertorie les équipes de Xcode. Si la vôtre n'y est pas, cliquez sur le bouton **Se connecter via Xcode** à côté de **Équipes**. La fenêtre vous guide pendant la connexion et se termine quand Xcode a une nouvelle équipe. Vous saisissez le mot de passe dans Xcode ; OpenDevelop ne le voit pas. Pour retirer une équipe, déconnectez-vous dans Xcode.

| Compte | Bon à savoir |
|---|---|
| Gratuit | Un profil est valide 7 jours, et au plus 3 applications de ce type peuvent être sur un appareil |
| Une équipe de l'Apple Developer Program (payant) | OpenDevelop crée aussi un certificat de développement et enregistre l'appareil quand ils manquent |

Quand vous démarrez une application qui n'a pas de profil valide pour l'appareil, la fenêtre **Signer pour un appareil iOS** s'ouvre :

1. Choisissez l'équipe.
2. Vérifiez l'**Identifiant d'application**, par exemple `com.example.app`. Il ne doit pas appartenir à une autre équipe.
3. Choisissez **Créer et continuer**.

Cela crée l'identifiant d'application et un profil de développement dans votre compte Apple. **Utiliser un simulateur** démarre plutôt l'application dans le simulateur cette fois.

- Avec **Renouveler automatiquement à l'expiration**, OpenDevelop crée un nouveau profil au démarrage suivant après l'expiration de l'ancien. Pour l'empêcher de créer des profils, choisissez **Utiliser uniquement les profils existants** sous **Profils de provisionnement** dans les options.
- OpenDevelop conserve l'équipe et l'identifiant d'application dans vos propres paramètres du projet, et non dans le fichier projet.
- Un projet qui nomme son propre `CodesignKey` ou `CodesignProvision` est laissé tel quel.
- Une clé App Store Connect n'est pas nécessaire ici. Elle ne sert qu'aux [applications Mac](publishing.md#macos).

La connexion avec Xcode a été essayée sur un Mac. Les développeurs ont aussi fait créer un profil pour une application qui s'est ensuite exécutée sur un iPad. Ils l'ont fait avec une commande, et non avec F5 et la fenêtre **Signer pour un appareil iOS**, qui n'a pas été essayée.

## Ce qui a été essayé {#what-was-tried}

Sous macOS (puce Apple) avec Xcode 27.2, la charge de travail iOS 27.2, OpenDevelop 6.0 et le modèle ci-dessus : la génération, l'installation et le lancement en ligne de commande sur un simulateur iOS 26.5 ; et **Déboguer > Exécuter** dans l'IDE, qui a généré, installé sur un simulateur iOS 27.2 et atteint « debugging » avec l'application en cours d'exécution. **Non essayés :** les points d'arrêt dans une application iOS du simulateur, le Rechargement à chaud, les versions release et l'App Store, un Mac Intel, les applications iOS MAUI (voir [Concepteurs](designers.md) pour le concepteur MAUI).
