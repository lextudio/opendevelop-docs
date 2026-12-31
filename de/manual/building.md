# Erstellen

## Befehle zum Erstellen {#build-commands}

| Dazu | Befehl | Tastenkombination |
|---|---|---|
| Geändertes kompilieren | **Erstellen > Projektmappe erstellen** | Strg+Umschalt+B (unter macOS Cmd+Umschalt+B) |
| Alles neu kompilieren | **Erstellen > Projektmappe neu erstellen** | Alt+F8 (unter macOS Option+F8) |
| Die Build-Ausgabe löschen | **Erstellen > Projektmappe säubern** | |
| Einen laufenden Build abbrechen | **Erstellen > Erstellen abbrechen** | |

**Erstellen abbrechen** beendet `dotnet build` und alles, was es gestartet hat. Den Befehl habe ich für diese Seite nicht ausprobiert.

Wenn ein Projekt ausgewählt ist, hat das Menü **Erstellen** auch Befehle für dieses Projekt allein: Strg+B (unter macOS Cmd+B) erstellt es, und Alt+F9 (unter macOS Option+F9) erstellt es neu.

Der Build verwendet MSBuild aus dem .NET SDK, das unter **Extras > Optionen > Allgemein > .NET SDK** ausgewählt ist. Wenn ein Projekt eine .NET-Version als Ziel hat, die dieses SDK nicht unterstützt, wählen Sie ein anderes. Unter Windows können Sie stattdessen mit dem MSBuild von Visual Studio erstellen, siehe [Build Tools unter Windows](installation.md#build-tools).

## Konfigurationen {#configurations}

Eine Projektmappe hat normalerweise eine Debugkonfiguration, die sich am besten zur Fehlersuche eignet, und eine Releasekonfiguration, die optimiert ist. Wählen Sie eine unter **Erstellen > Konfiguration festlegen** und die Plattform unter **Erstellen > Plattform festlegen**. Um sie hinzuzufügen oder zu ändern, wählen Sie **Erstellen > Konfigurationen/Plattformen bearbeiten**.

## Fehler und Ausgabe {#errors-and-output}

Der Bereich **Fehlerliste** listet Fehler, Warnungen und Meldungen auf. Doppelklicken Sie auf einen Eintrag, um zum Code zu gelangen. Der Bereich **Ausgabe** enthält den vollständigen Text des Builds; wählen Sie die Kategorie **Erstellen**, wenn er etwas anderes anzeigt. Ist ein Bereich nicht sichtbar, öffnen Sie ihn mit **Ansicht > Fehlerliste** oder **Ansicht > Ausgabe**.

![Der Bereich „Fehlerliste“ zeigt einen Fehler in Program.cs](../../manual/images/error-list.png)

## Pakete {#packages}

**Projekt > Pakete verwalten** sucht, installiert, aktualisiert und entfernt NuGet-Pakete. Es zeigt auch, welche Pakete veraltet sind oder bekannte Sicherheitslücken haben. **Projekt > Pakete wiederherstellen** lädt die Pakete herunter, auf die das Projekt bereits verweist; ein Build tut dies bei Bedarf ebenfalls.

Woher die Pakete kommen, wird unter **Extras > Optionen > Paketverwaltung > Paketquellen** festgelegt. Die Schritte stehen unter [NuGet-Pakete](packages.md).

## Buildoptionen {#build-options}

**Extras > Optionen > Allgemein > Projekte und Projektmappen** legt fest,

- wie viele Projekte gleichzeitig erstellt werden;
- wie ausführlich der Build in den Bereich **Ausgabe** schreibt;
- was vor dem Start eines Programms erstellt wird;
- ob ein Build nach dem ersten fehlschlagenden Projekt abbricht.

Eine Projektmappe kann Projekte enthalten, die OpenDevelop nicht laden konnte. Das Ende der Build-Ausgabe nennt sie, weil sie nicht erstellt wurden.

### Optionen eines Projekts {#project-options}

Die Optionen eines einzelnen Projekts finden Sie unter **Projekt > Projektoptionen**. Zwei seiner Seiten:

- **Kompilieren**, für C# und F#: die Optionen des Compilers, etwa Symbole für bedingte Kompilierung und Optimierung. Für F# außerdem Tail Calls, die Sprachversion, Nullable-Verweistypen und andere Schalter.
- **Assemblyinformationen**, für C#: Titel, Firma, Copyright, Versionen und die weiteren Angaben der Programmdatei. Hält das Projekt diese Werte im Quellcode, sagt die Seite das und ändert nichts.

Alle Seiten zeigen die Werte, die der Build tatsächlich verwendet, auch die aus `Directory.Build.props`. Beim Speichern wird nur geschrieben, was Sie geändert haben. Diese Seiten habe ich noch nicht ausprobiert.

## Wenn ein Build nicht startet {#if-a-build-does-not-start}

Eine Projektmappe im eingeschränkten Modus kann nicht erstellt werden. Wählen Sie **Extras > Arbeitsbereichsvertrauen**, wenn Sie ihrem Ordner vertrauen möchten.
