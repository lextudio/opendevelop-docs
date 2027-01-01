# Das Fenster „Optionen“

**Extras > Optionen** öffnet das Fenster mit den Einstellungen von OpenDevelop. Ein Baum links listet die Seiten in Kategorien auf, und die ausgewählte Seite erscheint rechts. In diesem Handbuch bedeutet **Extras > Optionen > Text-Editor > Allgemein**: Öffnen Sie das Fenster, wählen Sie **Text-Editor** und dann **Allgemein**.

Welche Seiten Sie sehen, hängt von Ihrem System und den [Add-Ins](addins.md) ab, die Sie haben. **macOS Window** gibt es zum Beispiel nur unter macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [OpenDevelop kennenlernen](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Allgemein {#general}

| Seite | Was sie festlegt |
|---|---|
| **Sprache der Benutzeroberfläche** | Die Sprache der Menüs und Fenster. Ab 6.0.1 hat jede Sprache in der Liste ihren eigenen Namen. Ab 6.0.2 bietet eine [Schaltfläche in der Menüzeile](installation.md#language-of-the-ide) dieselbe Auswahl. |
| **Visueller Stil** | Der visuelle Stil, die Statusleiste und die Symbolleisten und wo die Dokumentregisterkarten sind. |
| **IDE-Design** | Das helle, dunkle oder blaue Design der Fenster. Siehe [Schriftarten, Farben und Designs](appearance.md). |
| **Tastatur** | Die Tastenkombinationen und ab 6.0.1 das Tastaturschema. Siehe [Tastenkombinationen](shortcuts.md). |
| **Projekte und Projektmappen** | Wie Projekte erstellt werden. Siehe [Erstellen](building.md#build-options). |
| **.NET SDK** | Das SDK, das Ihre Projekte erstellt, debuggt und testet. Siehe [OpenDevelop installieren](installation.md#choose-the-net-sdk). |
| **Laden/Speichern** | Laden von Benutzerdaten, Erkennen von Änderungen außerhalb der IDE, die Standarddateicodierung und ob gelöschte Dateien in den [Papierkorb](projects.md#delete) wandern. |
| **Ausgabefenster** | Format, Zeilenumbruch und Schriftart des Bereichs **Ausgabe**. |
| **Aufgabenliste** | Die Kommentartags, die der Bereich **Aufgabenliste** sammelt. |
| **Updates** | Die Suche nach neueren Versionen. Siehe [OpenDevelop installieren](installation.md#updates). |

Eine neue **Sprache der Benutzeroberfläche** gilt ohne Neustart für die Menüleiste, die Titel der Bereiche, die Statusleiste, den Assembly-Browser und den Bereich **Chat**. Ich habe unter macOS zwischen Englisch, vereinfachtem Chinesisch und Japanisch gewechselt. Einige Texte behalten bis zum Neustart die alte Sprache, etwa die bereits in der Statusleiste angezeigte Meldung zum eingeschränkten Modus und die Summe im Bereich **Unit-Tests**.

**macOS Window** und **Terminal** werden in [Schriftarten, Farben und Designs](appearance.md) beschrieben. Die Kategorie enthält außerdem **Vorschaufeatures**.

## Programmierung {#coding}

**Codeerzeugung**, **Standardheader editieren** und **Codevorlagen**. Die Vorlagen werden in [Code bearbeiten](editor.md#code-templates) beschrieben.

## Text-Editor {#text-editor}

**Codevervollständigung**, **Allgemein**, **Markierungen und Liniale** und **Verhalten** werden in [Code bearbeiten](editor.md#display-options) beschrieben. **Syntaxdesign** und **Hervorhebung** werden in [Schriftarten, Farben und Designs](appearance.md) beschrieben. Die Kategorie enthält außerdem **Schriftarten und Farben**, **XML-Optionen**, **XML-Schemas** und **WPF-Editor**.

## Tools {#tools}

**iOS-Signierung**, **Android-Signierung** und **Windows-Signierung** verwahren Ihre Teams, Schlüssel und Zertifikate. Siehe [Ein Programm veröffentlichen](publishing.md#signing) und [Eine iOS-App signieren](ios-apps.md#sign-the-app).

**Externe Werkzeuge** listet Programme auf, die Sie aus OpenDevelop starten. **Dienstverweise** legt den Pfad des Werkzeugs fest, das Dienstverweise erstellt. **Unit-Tests** enthält die Optionen des [Bereichs „Unit-Tests“](unit-testing.md).

## Paketverwaltung {#package-management}

**Allgemein** und **Paketquellen**. Siehe [Erstellen](building.md#packages).

## Add-Ins {#addins}

**Allgemein** und **Vertrauenswürdige Repositorys**. Siehe [Add-Ins](addins.md).

## Debuggen {#debugging}

**Allgemein** kann Hot Reload-Änderungen bei jedem Speichern anwenden; siehe [Debuggen](debugging.md#change-code-while-it-runs). Die Kategorie enthält außerdem **Symbole**.

## Designer und Versionsverwaltung {#designers-and-version-control}

**Windows Forms-Designer** hat die Seiten **Allgemein**, **Rasteroptionen** und **Lokalisierungsmodell**. **Designer-Oberfläche** enthält die Optionen des WPF-Designers und **Git AddIn** die der Git-Befehle. Siehe [Visuelle Designer](designers.md) und [Git](git.md).
