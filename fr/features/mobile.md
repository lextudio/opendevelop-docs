---
title: 'Déboguer des applications .NET Android et iOS dans un IDE gratuit'
description: Générez et déboguez des applications .NET Android et iOS dans un émulateur ou le simulateur iOS avec OpenDevelop, l'IDE gratuit et open source.
---

# Applications Android et iOS

OpenDevelop génère des applications .NET pour Android et iOS, les démarre dans un émulateur ou un simulateur et attache le débogueur. Pour utiliser l'IDE lui-même sur une tablette, voir [Sur les tablettes Android et dans le navigateur](mobile-and-web.md).

![Une application .NET dans l'émulateur Android](../../manual/images/android-hello.png)

## Ce que vous pouvez faire {#what-you-can-do}

- Choisissez un émulateur, un simulateur ou un appareil connecté, puis appuyez sur F5.
- Installez des plateformes Android avec le **Gestionnaire du SDK Android** et créez des émulateurs avec le **Gestionnaire d'appareils**.
- Arrêtez-vous à des points d'arrêt dans l'application.
- Déboguez l'application et son serveur ensemble comme [plusieurs projets de démarrage](../manual/several-projects.md).

## Ce qu'il vous faut {#what-you-need}

| Application | Système | Outils |
|---|---|---|
| Android | macOS est le système qui a été essayé | La charge de travail .NET Android, le SDK Android et le JDK 17 |
| iOS | Un Mac | Xcode et la charge de travail .NET iOS |

Commencez par la visite guidée pour [Android](../manual/android-apps.md) ou [iOS](../manual/ios-apps.md). Chaque page se termine par ce qui a été essayé. Les appareils iOS peuvent être débogués par USB ou Wi-Fi dans la version de développement, testée sur un iPad. Les autres appareils réels ont été peu testés jusqu'à présent.
