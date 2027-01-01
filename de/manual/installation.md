---
description: OpenDevelop unter Windows, macOS oder Ubuntu herunterladen und installieren und die benötigte .NET-Laufzeit und das .NET SDK wählen.
---

# OpenDevelop installieren

Um OpenDevelop ohne Installation auszuprobieren, öffnen Sie die [Webversion](web.md) in Chrome oder Edge. Sie ist eine Vorschau und
nicht so stabil wie die Version, die Sie installieren.

## Was Sie brauchen {#what-you-need}

- Einen Computer mit Windows, macOS oder Ubuntu. Siehe [Unterstützte Systeme](#supported-systems). Versionen für [Android-Tablets](../features/mobile-and-web.md#on-an-android-tablet) und [iPad](../features/mobile-and-web.md#on-the-ipad) folgen demnächst.
- Die [.NET 11-Laufzeit](https://dotnet.microsoft.com/download/dotnet/11.0), mit der OpenDevelop selbst läuft.
- Ein .NET SDK, das Ihre Projekte erstellt. Das Installationsprogramm des SDK enthält die passende Laufzeit, das .NET 11 SDK deckt also beides ab.
  Neue Projekte verwenden .NET 10 als Ziel, wenn dessen Laufzeit ebenfalls installiert ist, sonst die neueste Version, die Sie haben.
- Für Projekte, die Sie schon haben: Sie müssen [im SDK-Stil](projects.md#sdk-style) sein. Ältere Projektdateien werden nicht unterstützt.

## Unterstützte Systeme {#supported-systems}

| System | Prozessor | Unterstützung |
|---|---|---|
| Windows | x64, ARM64 | Offiziell |
| macOS | Apple Silicon | Offiziell |
| Ubuntu 26.04 oder neuer | x64, ARM64 | Offiziell |
| Andere Linux-Distributionen | x64, ARM64 | Nach bestem Bemühen |

**Offiziell** bedeutet, dass wir OpenDevelop für dieses System erstellen und testen und an den Fehlern arbeiten, die dort auftreten.

**Nach bestem Bemühen** bedeutet, dass OpenDevelop dort laufen kann, wir es aber nicht testen. Die Distribution braucht glibc 2.43 oder neuer. Sie können
einen Fehler melden, aber wir versprechen keine Behebung. Wenn der Fehler auch unter Ubuntu auftritt, schreiben Sie das in die Meldung.

Was dieses Handbuch über die IDE unter Linux sagt, gilt für Ubuntu.

## Herunterladen und starten {#download-and-start}

Laden Sie die Datei für Ihr System von der [Seite mit den Releases](https://github.com/lextudio/OpenDevelop/releases) herunter, und lesen Sie die
bekannten Probleme in den Versionshinweisen.

**Windows.** Entpacken Sie `OpenDevelop-win.7z`. Windows 11 öffnet `.7z`-Dateien selbst; ältere Versionen brauchen 7-Zip. Starten Sie
`OpenDevelop.exe`, oder `OpenDevelopARM64.exe` auf einem ARM64-Computer.

Zu den Releases gehört auch `OpenDevelop-setup.exe` für Windows 11. Das Programm lädt
OpenDevelop herunter, fragt nach einem Ordner und installiert es dort. Es nimmt das neueste Release. Ein Ordner in Ihrem Benutzerprofil braucht keine Administratorrechte. Das Setup installiert .NET nicht: Es warnt,
wenn die Laufzeit fehlt. Wenn die IDE nicht startet, siehe
[OpenDevelop unter Windows starten (englisch)](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md).

**macOS.** Öffnen Sie `OpenDevelop-macos.dmg` und kopieren Sie OpenDevelop in den Ordner „Programme“. Beim ersten Mal fragt macOS, ob ein Programm aus dem Internet geöffnet werden soll: Wählen Sie **Öffnen**. Ab Version 6.0.0 ist OpenDevelop signiert, und Apple hat es geprüft.

Wenn macOS sich weigert, eine ältere Version zu öffnen, entfernen Sie die Quarantänemarkierung und starten sie noch einmal:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu und andere Linux-Distributionen.** Entpacken Sie `OpenDevelop-linux-x64.tar.xz` oder `OpenDevelop-linux-arm64.tar.xz` und starten Sie die darin enthaltene Datei `OpenDevelop`.
Wenn sie nicht startet, finden Sie unter [OpenDevelop unter Linux starten (englisch)](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) die
Bibliotheken, die sie braucht.

Ab 6.0.1 findet das Startskript `OpenDevelop` auch ein .NET SDK, das nicht in Ihrem `PATH` liegt, zum Beispiel in `~/.dotnet`. Findet es keine .NET-11-Laufzeit, sagt es, was zu installieren ist.

Die Dialoge zum Öffnen und Speichern von Dateien und Ordnern verwenden `zenity` oder `kdialog`. Ist keines davon installiert, erscheint kein solcher Dialog.
Unter Ubuntu installieren Sie eines mit `sudo apt install zenity`.

## Das .NET SDK wählen {#choose-the-net-sdk}

OpenDevelop kompiliert, debuggt und testet Ihre Projekte mit dem SDK, das unter **Extras > Optionen > Allgemein > .NET SDK** ausgewählt ist.
Voreingestellt ist das SDK, das für das ganze System installiert ist.

Die Seite listet die SDKs auf, die OpenDevelop findet, bis .NET SDK 11. Um ein anderes zu verwenden, etwa ein neueres SDK oder eines, das Sie
in einen Ordner entpackt haben, wählen Sie **Benutzerdefinierten Pfad hinzufügen...**.

### Buildtools unter Windows {#build-tools}

Unter Windows hat dieselbe Seite die Gruppe **Buildtools**. Sie legt fest, welches Programm Ihre .NET-Projekte erstellt:

- **.NET-Projekte mit der .NET-CLI erstellen**, die Voreinstellung.
- **.NET-Projekte mit dem MSBuild von Visual Studio erstellen**. Wiederherstellen, Erstellen, Neu erstellen, Bereinigen und Veröffentlichen laufen dann mit diesem Programm, mit dem SDK, das Sie oben gewählt haben. Das Veröffentlichen wurde mit dieser Einstellung noch nicht ausprobiert.

Darunter wählen Sie das zu verwendende Visual Studio oder die Build Tools: **Automatisch**, was das neueste nimmt, einen Eintrag aus der Liste oder einen Ordner, den Sie auswählen. [C++-Projekte](cpp-projects.md) und Projekte, die auf eines verweisen, benötigen es immer, unabhängig von der Wahl oben. Ist das ausgewählte nicht mehr vorhanden, erhalten Sie eine Meldung. OpenDevelop nimmt nicht stattdessen ein anderes. Eine Änderung gilt sofort, ohne Neustart.

Beachten Sie mit MSBuild Folgendes:

- F#-Projekte benötigen den F#-Compiler, den Sie mit dem Visual Studio Installer hinzufügen. Ohne ihn verwenden Sie die .NET-CLI.
- Ist das Visual Studio für das gewählte SDK zu alt, nimmt OpenDevelop aus demselben Ordner das neueste ältere SDK, das dieses Visual Studio verwenden kann und das für Ihre Projekte neu genug ist. Gibt es keines, oder legt `global.json` das SDK fest, erscheint eine Meldung. Dieser Fall wurde noch nicht ausprobiert.
- Ein Projekt mit OpenAvalon benötigt die OpenAvalon-Version, die mit OpenDevelop 6.0.1 kommt, oder eine neuere. Ältere Versionen lassen sich nicht mit MSBuild erstellen.
- Ein Projekt mit Ressourcen in einer zweiten Sprache kann mit `MSB3086` abbrechen. Siehe [Problembehandlung](troubleshooting.md#al-exe).

## Updates {#updates}

**Hilfe > Nach Updates suchen** sucht nach einem neueren Release. Zum Aktualisieren laden Sie die neue Version herunter und ersetzen die alte. Ihre
Einstellungen liegen in einem Ordner Ihres Benutzerkontos, nicht im Programmordner.

::: tip Wenn Sie einen Release Candidate von 6.0.0 haben
**Nach Updates suchen** bietet ab RC9 die neueste Version an. In RC8 und älter meldet es, dass Sie die neueste Version haben: Laden Sie die neueste selbst von der [Seite mit den Releases](https://github.com/lextudio/OpenDevelop/releases) herunter.
:::

Wenn Sie OpenDevelop unter Windows mit `OpenDevelop-setup.exe` installiert haben, führen Sie es zum Aktualisieren noch einmal aus. Entfernen können Sie OpenDevelop in
Windows unter **Einstellungen > Apps**.

## Sprache der IDE {#language-of-the-ide}

Wählen Sie die Sprache der Menüs und Fenster unter **Extras > Optionen > Allgemein > Sprache der Benutzeroberfläche**. Neben Englisch gibt es 21 Sprachen:
Chinesisch (vereinfacht und traditionell), Deutsch, Finnisch, Französisch, Italienisch, Japanisch, Koreanisch, Niederländisch, Norwegisch,
Polnisch, Portugiesisch (Portugal und Brasilien), Rumänisch, Russisch, Schwedisch, Spanisch (Spanien und Mexiko), Tschechisch, Türkisch und Ungarisch.

Ab OpenDevelop 6.0.2 können Sie auch die Sprachschaltfläche am rechten Ende der Menüzeile verwenden, links von **Anmelden** oder von Ihrem GitHub-Konto. Sie listet die Sprachen mit ihren eigenen Namen auf, mit einem Häkchen bei der aktuellen, und Ihre Wahl gilt sofort. Die Schaltfläche ist für die Maus gedacht. Mit der Tastatur verwenden Sie die Optionsseite.

Viele Texte sind KI-Übersetzungen, die noch
kein Muttersprachler gelesen hat. Sagen Sie uns im
[Issue Ihrer Sprache](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22), was falsch ist.

Weiter: [Ihr erstes Projekt](first-project.md).
