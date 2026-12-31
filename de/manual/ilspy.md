# OpenDevelop als Ersatz für ILSpy verwenden

[ILSpy](https://github.com/icsharpcode/ILSpy) ist der Open-Source-Decompiler für .NET. OpenDevelop hat seine Engine und die meisten seiner Funktionen in der IDE, sodass Sie eine kompilierte Bibliothek ohne ein weiteres Programm untersuchen können.

Beginnen Sie mit [Eine Assembly ohne Quellcode lesen](assemblies.md): Dort steht, wie Sie eine Assembly öffnen, ihren Code lesen und speichern. Diese Seite behandelt die Funktionen, die Sie von ILSpy kennen.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [In Code ohne Quelltext hineinsehen](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Was in 6.0 umgezogen ist {#moved}

Vor 6.0 hatte der Decompiler von OpenDevelop einen eigenen Bereich **Assemblys**. Jetzt:

| In ILSpy und vor 6.0 | Ab 6.0.0 |
|---|---|
| Der Baum der Assemblys | Der Bereich **Projekte**. Jede Assembly ist ein schreibgeschütztes Projekt |
| Namespaces, Typen und Member im Baum | [Unter der Assembly](assemblies.md#find-a-type) im Bereich **Projekte** |
| Basistypen und abgeleitete Typen im Baum | Unter jedem Typ. Außerdem **Basissymbole suchen** und **Abgeleitete Symbole suchen** im Menü des Editors |
| **Metadata**, **Verweise** und **Ressourcen** | Unter der Assembly im Bereich **Projekte** |
| Das Menü einer Assembly | Das Menü der Assembly im Bereich **Projekte** |
| Die Bereiche **Suchen** und **Analysieren** | Dieselben Bereiche |

Die Decompiler-Symbolleiste enthält die Suche, die Assemblylisten, die Sprache, die C#-Version und **Optionen**. **Fenster > Fensterlayout anwenden > Decompiler-Layout** legt den Bereich **Suchen** über den Code und den Bereich **Analysieren** darunter.

## Suchen {#search}

Wählen Sie die Suchschaltfläche der Decompiler-Symbolleiste und geben Sie einen Namen ein. Ein Präfix grenzt die Suche ein:

| Präfix | Findet |
|---|---|
| `t:` | Typen, zum Beispiel `t:JsonConvert` |
| `m:` | Member |
| `n:` | Namespaces |
| `a:` | Assemblys |
| `c:` | Konstanten |
| `/.../` | Namen, die zu einem regulären Ausdruck passen |
| `inassembly:` und `innamespace:` | nur in dieser Assembly oder diesem Namespace |

Für die letzte Zeile müssen Sie nicht tippen: Klicken Sie mit der rechten Maustaste in den Code und wählen Sie **Suche auf diese Assembly beschränken** oder **Suche auf diesen Namespace beschränken**. Ein Doppelklick auf ein Ergebnis öffnet die Datei des Projekts an der richtigen Stelle.

Die Suche deckt die geöffneten Assemblys ab. Um die Bibliotheken einzuschließen, die eine Assembly verwendet, klicken Sie mit der rechten Maustaste auf die Assembly und wählen **Abhängigkeiten laden**.

## IL lesen {#read-il}

Klicken Sie im Code mit der rechten Maustaste auf einen Typ oder eine Methode und wählen Sie **IL anzeigen**. Bei einer Methode setzt **IL mit C# anzeigen** außerdem die C#-Anweisungen zwischen die Instruktionen.

Auch die Sprachliste der Decompiler-Symbolleiste enthält **C#**, **IL** und **IL with C#**. Sie gilt für das, was der Decompiler selbst anzeigt; die Dateien eines Projekts bleiben C#.

## Finden, wo etwas verwendet wird {#find-where-something-is-used}

Klicken Sie im Code mit der rechten Maustaste auf einen Typ oder Member und wählen Sie **Analysieren**. Der Bereich **Analysieren** zeigt Gruppen wie **Used By**, **Uses**, **Implements** und **Implemented By**; welche, hängt davon ab, was Sie gewählt haben. Öffnen Sie eine Gruppe, um ihre Suche auszuführen. Die Gruppe zeigt dann die Anzahl der Ergebnisse und die Zeit, etwa **Used By (3 in 57ms)**. Eine Gruppe, die nichts findet, bleibt leer und zeigt keine Zahl.

Ein Doppelklick auf ein Ergebnis öffnet den Code. Um ein Symbol aus dem Bereich zu entfernen, klicken Sie mit der rechten Maustaste darauf und wählen **Entfernen**.

## Metadaten und Ressourcen {#metadata}

Öffnen Sie die Assembly im Bereich **Projekte**. **Metadata** enthält die Header und Tabellen der Datei, und jede öffnet sich als Raster. **Verweise** sagt, aus welcher Datei jede Bibliothek geladen wurde. **Ressourcen** enthält die eingebetteten Dateien.

Eine kompilierte XAML-Ressource (`.baml`) öffnet sich als XAML, auch unter macOS und Linux. Dort liefert das .NET SDK Microsofts Referenzassemblys für WPF und lädt sie beim ersten Mal möglicherweise von NuGet herunter. Sie brauchen das .NET SDK, aber kein Netzwerk: Ohne die Referenzassemblys öffnet sich das XAML trotzdem, nur mit mehr Wörtern als das Original.

Um zu speichern, was ein Element zeigt, klicken Sie mit der rechten Maustaste darauf und wählen **Save Code**. Bei mehreren ausgewählten Verweisen zeigt **Decompile to new tab** sie in einem Dokument.

**Save Code** im Menü einer `.baml`-Ressource speichert die kompilierte Datei, nicht das XAML. Speichern Sie die Assembly als Projekt, um `.xaml`-Dateien zu erhalten.

## Mehr im Menü einer Assembly {#assembly-menu}

| Menüeintrag | Was er tut |
|---|---|
| **Vergleichen mit** | Vergleicht die Assembly mit einer anderen Datei. Bei zwei geöffneten Assemblys wählen Sie beide aus und dann **Vergleichen** |
| **Diagramm erstellen** | Schreibt ein Diagramm der Typen als Webseite |
| **Portable PDB generieren** | Schreibt Symbole für eine Assembly, die keine hat |
| **PDB auswählen** | Verwendet die PDB, die Sie auswählen, und lokale Variablen erhalten ihre Namen |
| **Zielframework festlegen** und **Zielframework zurücksetzen** | Legt fest, für welches Framework die Verweise der Assembly gesucht werden |
| **Alle Paketeinträge extrahieren** | Schreibt die Dateien innerhalb eines Einzeldateiprogramms in einen Ordner. **Extract package entry** schreibt eine |
| **Enthaltenden Ordner im Explorer öffnen** und **Im Terminal öffnen** | Zum Ordner der Datei gehen |
| **Neu laden** | Liest die Datei erneut, zum Beispiel nach einem Build |

## Assemblylisten und Optionen {#toolbar}

Eine Assemblyliste ist eine benannte Menge geöffneter Assemblys. Wählen Sie eine in der Decompiler-Symbolleiste, und OpenDevelop schließt die Assemblys, die nicht darin sind. **Assemblylisten verwalten** fügt Listen hinzu und entfernt sie.

**Optionen** öffnet **Extras > Optionen** auf der Seite **Decompiler**.

## Optionen des Decompilers {#options}

**Extras > Optionen > Decompiler** enthält die C#-Version und jeden Schalter des Decompilers, gruppiert nach der C#-Version, die das Feature eingeführt hat, gefolgt von weiteren Gruppen. Geben Sie etwas in das Feld **Filter** ein, um einen Schalter zu finden. **Auf Standardwerte zurücksetzen** trägt die Standardwerte des Decompilers in die Seite ein, und **OK** speichert sie. Nach **OK** werden die geöffneten Assemblys erneut dekompiliert.

**Extras > Optionen > Decompiler > Anzeige** enthält:

- **Einzug**: Tabulatoren oder Leerzeichen, die Tabulatorbreite und die Einzugsgröße;
- **Optionen für die Dekompilierungsansicht**: Informationen aus Debugsymbolen, die Rohoffsets und -bytes vor jeder Instruktion und dekodierte Blobs benutzerdefinierter Attribute;
- **Optionen für die Strukturansicht**: Metadatentoken, leere Metadatentabellen und geschachtelte Namespaces;
- **Weitere Optionen**: Sortierung der Suchergebnisse nach Eignung.

Zeilennummern, Zeilenumbruch und ähnliche Einstellungen von ILSpy gibt es nicht. Dekompilierter Code öffnet sich im Editor der IDE, der seine eigenen Optionen hat.

## Die Sprache der Oberfläche wählen {#language}

OpenDevelop übernimmt seine Sprache von Ihrem System; Sie können sie auch unter **Extras > Optionen** wählen. Die Funktionen des Decompilers folgen ihr. Die Übersetzungen sind maschinell erstellt, und kein Muttersprachler hat sie geprüft.

## Nicht ausprobiert {#not-tried}

Ich habe die Funktionen unter macOS und Linux ausprobiert, meist über die Automatisierung der IDE. Nicht ausprobiert: die Schaltflächen für Assemblylisten und die Metadatentabellen unter Windows.

## Siehe auch {#see-also}

- [Eine Assembly ohne Quellcode lesen](assemblies.md)
- [Code ohne Quellcode debuggen](debugging.md#decompiled-code)
