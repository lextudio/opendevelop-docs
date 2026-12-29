---
title: 'OpenDevelop im Browser, auf Android-Tablets und iPad'
description: Probieren Sie die kostenlose IDE OpenDevelop in Chrome oder Edge aus, ohne etwas zu installieren. Versionen für Android-Tablets und iPad folgen demnächst. Was jede kann und was ihr fehlt.
---

# Im Browser, auf Android-Tablets und iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop läuft auch **in einer Webseite**: [ide.opendevelop.net](https://ide.opendevelop.net/) bietet eine Vorschau der nächsten Version. Versionen für **Android-Tablets**
und für das **iPad** folgen demnächst. Alle sind die echte IDE und keine verkleinerte Ausgabe: dieselbe Arbeitsumgebung, derselbe Editor und derselbe C#-Dienst wie auf dem Desktop, gezeichnet
von [OpenAvalon](/openavalon/).

::: info Die Versionen für Android und iPad sind noch nicht verfügbar
Sie können heute nicht heruntergeladen werden, und es gibt noch kein Datum. Diese Seite beschreibt, was die Entwicklungsversionen können. Das kann sich vor dem ersten
Release noch ändern.
:::

## Auf einen Blick {#at-a-glance}

| | Desktop | Browser | Android-Tablet | iPad |
|---|---|---|---|---|
| Stand | Veröffentlicht: [installieren](../manual/installation.md) | Vorschau: [öffnen](https://ide.opendevelop.net/) | Demnächst | Demnächst |
| Voraussetzung | Windows, macOS auf Apple Silicon oder Ubuntu, mit .NET 11 | Chrome oder Edge auf einem Computer | Ein ARM64-Tablet mit Android 11 oder neuer | iPadOS 17 oder neuer |
| C# bearbeiten, mit Vervollständigung und Fehlermarkierungen | Ja, auch Visual Basic | Ja, auch Visual Basic | Ja | Ja |
| Erstellen und NuGet-Pakete wiederherstellen | Ja | Ja | Ja | Ja |
| WPF-Designer | Ja | Ja | Ja | Nein |
| Windows Forms-Designer | Ja | Ja | Nein | Nein |
| Konsolen-, WPF- und Windows Forms-Programme ausführen und debuggen | Ja | Ja | Ja | Ja |
| ASP.NET Core-Programme ausführen und debuggen | [Ja](../../manual/web-projects.md) | Nein | Ja | Ja |
| Hot Reload | [Ja](../manual/debugging.md#change-code-while-it-runs) | Nein | Nein | Nein |
| Unit-Tests | [Ja](../../manual/unit-testing.md) | Nein | xUnit.net v3 und MSTest | Nein |
| Ein Programm veröffentlichen | [Ja](../../manual/web-projects.md#publish) | Nein | Nicht ausprobiert | Nicht ausprobiert |
| Git | Ja, mit dem Git Ihres Computers und jedem Server | Ja, Git selbst, mit Repositorys von GitHub | Ja, Git selbst | Ja, mit einem Git, das Teil der App ist |
| Chat mit Coding-Agenten | [Ja](../../manual/chat.md) | Nein | Nein | Nein |
| Terminal | Ja, mit der Shell Ihres Systems | Ja, mit einer kleinen Auswahl an Befehlen | Ja, mit der Shell von Android | Ja, mit einer kleinen Auswahl an Befehlen |

## Im Browser {#in-the-browser}

Öffnen Sie [ide.opendevelop.net](https://ide.opendevelop.net/), und die IDE ist da. Sie müssen nichts installieren, nicht einmal .NET: Ein .NET SDK kommt mit der Seite.

- **Jederzeit eine Idee ausprobieren**, in einem neuen Projekt: einem Konsolenprogramm, einem WPF-Fenster, einem Windows Forms-Formular oder einer Bibliothek, in C#, Visual Basic oder F#. Das geht [ohne Anmeldung und ohne Vorbereitung](../../manual/web.md#make-a-project).
- **C# lernen, ohne einen Computer einzurichten.** Einsteiger können [ein erstes Programm schreiben, ausführen und debuggen](../../manual/web.md#learn-csharp), ohne Visual Studio, ohne Visual Studio Code und ohne .NET SDK.
- **Es ist Open Source,** wie ganz OpenDevelop, unter der MIT-Lizenz. Jeder kann [den Code](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) holen, ändern und
  eine Kopie betreiben.
- **Es arbeitet in der Seite, nicht auf einem Server.** Die IDE, die Compiler und Ihr Programm sind WebAssembly in der Sandbox von Chrome oder Edge. Der Server liefert Dateien aus und
  leitet die Anfragen von Git an GitHub weiter, wenn Sie Git verwenden. Er [speichert nichts](../../manual/web.md#open-source). NuGet-Pakete kommen direkt von nuget.org.
- **Es ist für die gesamte Arbeit an einem Programm gedacht:** anlegen, bearbeiten, entwerfen, erstellen, ausführen und debuggen.
- **Ein GitHub-Repository über seine Adresse öffnen:** `https://ide.opendevelop.net/open/<owner>/<repository>` klont es und öffnet seine Projektmappe. Committen und pushen Sie Ihre Änderungen mit Git.
  Git braucht [eine Anmeldung bei GitHub](../../manual/web.md#github-sign-in); alles andere geht ohne.
- **Konsolenprogramme erstellen, ausführen und debuggen** in C#, Visual Basic und F#. Haltepunkte mit Bedingungen, Einzelschritte, die Aufrufliste, Variablen und
  Ausnahmen funktionieren.
- **Einen Ordner Ihres Computers öffnen.** Änderungen gelangen in beide Richtungen. Dateien, die nicht in einem solchen Ordner liegen, bleiben im Browser, auch nachdem Sie
  die Seite geschlossen haben, bis Sie die Daten der Website löschen.
- **WPF-Fenster und Windows Forms entwerfen**, in Projekten, die [OpenAvalon](/openavalon/) verwenden, und das Programm in einem eigenen Tab oder Fenster ausführen und debuggen.

Was fehlt: Chat, Hot Reload, `dotnet publish` und das Ausführen von ASP.NET Core-Programmen. F#-Dateien haben Farben, aber keine
Vervollständigung. Firefox und Safari werden nicht unterstützt. Der erste Besuch ist ein großer Download, und das SDK folgt, wenn Sie ein Projekt öffnen; der
Browser behält beides für den nächsten Besuch.

[OpenDevelop im Browser](../../manual/web.md) im Handbuch sagt, wie Sie beginnen, welche Projekte es ausführen kann und wo Ihre Dateien liegen. Um selbst zu
bestimmen, wann sich etwas ändert, können Sie [die Webversion auf dem eigenen Server](../../manual/web-server.md) betreiben.

## Auf einem Android-Tablet {#on-an-android-tablet}

- **Bearbeiten und erstellen** Sie C#-Projekte auf dem Tablet selbst, mit NuGet-Paketen. Das Erstellen braucht keinen Computer und keinen Server.
- **WPF-Fenster entwerfen** Sie durch Berühren: Ziehen Sie ein Steuerelement aus der Toolbox, verschieben Sie es und ändern Sie seine Eigenschaften.
- **Ausführen und debuggen** können Sie Konsolen-, WPF-, Windows Forms- und ASP.NET Core-Programme sowie Unit-Tests von xUnit.net v3 und MSTest. Ein Programm mit Fenstern verdeckt die IDE, solange es läuft.
- **Verwenden Sie Git selbst**, in der IDE und im Terminal.
- **Das Terminal verwenden** Sie mit einer Tastenreihe wie Esc, Tab und Strg, die der Bildschirmtastatur fehlt.

Es fehlen der Windows Forms-Designer, F#-Projekte, Hot Reload, Chat sowie C# und F# Interactive.

Hier geht es um die IDE auf einem Tablet. Wie Sie mit der Desktop-IDE Apps **für** Android entwickeln, lesen Sie unter [Android- und iOS-Apps](../../features/mobile.md).

## Auf dem iPad {#on-the-ipad}

- **Bearbeiten, erstellen und ausführen** können Sie Konsolen-, WPF-, Windows Forms- und ASP.NET Core-Programme auf dem iPad selbst. NuGet-Pakete funktionieren, und das Erstellen braucht keinen Computer und keinen Server.
- **Debuggen** Sie sie mit Haltepunkten, Einzelschritten, der Aufrufliste und Variablen. Ein Programm mit Fenstern öffnet sich in einem eigenen Fenster neben der IDE.
- **Verwenden Sie Git** in der IDE und im Terminal. Es ist Teil der App.
- **Öffnen Sie Ordner der App „Dateien“** und ändern Sie die Dateien dort.
- **Bearbeiten Sie XAML** mit Vervollständigung.

Auf einem iPad muss alles in einer einzigen App laufen. Deshalb gibt es keine Designer, keine F#-Projekte, keine Unit-Tests, kein Hot Reload und keinen Chat, und Sie können keine Add-Ins installieren.

## Was ausprobiert wurde {#what-was-tried}

Die Entwicklungsversionen für Android liefen auf einem Emulator, noch nicht auf einem echten Tablet, und die für das iPad auf einem iPad mit iPadOS 17. Das sind die Ergebnisse der Entwickler; ich habe
die beiden Versionen für diese Seite nicht verwendet. Die öffentliche Website der Webversion habe ich auf einem Mac mit Apple Silicon ausprobiert, in einem
Browser auf Basis von Chromium: Ich habe Konsolen- und WPF-Programme in C# erstellt, ausgeführt und debuggt und je ein Formular in C# und in Visual Basic entworfen.
