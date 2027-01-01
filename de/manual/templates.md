# Projekttypen und Sprachen

**Datei > Neu > Projektmappe** öffnet das Fenster „Neues Projekt“. Seine Vorlagen stammen aus dem unter **Extras > Optionen > Allgemein > .NET SDK** ausgewählten .NET SDK, die Liste ist also die, die `dotnet new list` für dieses SDK zeigt. Vorlagen, die Sie mit `dotnet new install` hinzufügen, erscheinen ebenfalls.

Das Fenster hat zwei Schritte: Zuerst wählen Sie eine Vorlage, dann benennen und richten Sie das Projekt ein. Diese Seite beschreibt das Fenster von OpenDevelop 6.0 unter macOS. Ältere Versionen hatten eine einzige Seite.

## Schritt 1: eine Vorlage wählen {#step-1-choose-a-template}

![Der erste Schritt des Fensters „Neues Projekt“, mit der Suche auf Console App eingegrenzt](../../manual/images/new-project.png)

Jede Vorlage wird mit Symbol, Beschreibung und einer Zeile mit ihren Sprachen und Tags aufgeführt, etwa `C# · F# · VB · Common · Console`. Die Zeile unter der Liste sagt, wie viele Vorlagen angezeigt werden.

- **Suchfeld.** Geben Sie einen Teil eines Namens, Kurznamens, einer Beschreibung oder eines Tags ein, etwa `console` oder `blazor`. Das Feld zeigt die Tastenkombination Strg+E, die ich nicht ausprobiert habe. Mit `console` lautete die Zeile „1 of 238 template(s) match.“ Läuft die IDE in einer anderen Sprache, haben die Vorlagen des SDK Namen in dieser Sprache, wenn das SDK sie hat. Das Feld findet dann den englischen Namen nicht, aber weiterhin den Kurznamen, etwa `console`, `classlib`, `xunit` oder `webapi`.
- **Linke Seite.** **Projekttyp** grenzt die Liste auf eine Gruppe ein: **Konsole**, **Desktop**, **Web**, **Mobil**, **Bibliothek**, **Test**, **Cloud und Dienste**, **AI** oder **Sonstige**. **Plattform** grenzt sie auf die Vorlagen für **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** oder **Tizen** ein. **Alle Projekttypen** zeigt alles; in dem für diese Seite verwendeten Build waren das 55 Einträge. Nachdem Sie ein Projekt angelegt haben, listet oben ein Eintrag **Zuletzt verwendet** die von Ihnen verwendeten Vorlagen auf. Das Fenster merkt sich außerdem die zuletzt gewählte Gruppe.
- **Sprachfeld.** Das Feld neben dem Suchfeld filtert nach Sprache. Es beginnt bei **Alle Sprachen**. Welche Auswahlmöglichkeiten es bietet, konnte ich nicht prüfen, weil das Testwerkzeug seine geöffnete Liste nicht lesen kann.

Wählen Sie eine Vorlage aus und dann **Weiter**.

## Schritt 2: das Projekt einrichten {#step-2-set-up-the-project}

![Der zweite Schritt des Fensters „Neues Projekt“ für Console App](../../manual/images/new-project-configure.png)

Der Titel nennt die Vorlage und ihre Sprache, zum Beispiel „Configure your new project: Console App (C#)“.

1. Geben Sie den **Projektname** ein und prüfen Sie den **Speicherort**, besonders beim ersten Mal. Der **Projektmappenname** folgt dem Projektnamen, sofern Sie ihn nicht ändern. Die Zeile unten, **Erstellen in**, zeigt den Ordner, der angelegt wird.
2. Lassen Sie **Verzeichnis für Projektmappe erstellen** aktiviert, um die Projektmappendatei in einen eigenen Ordner zu legen.
3. **Sprache** zeigt die Sprache der Vorlage mit der .NET-Version, etwa `C# (.NET 10)`.
4. Stellen Sie bei Bedarf die **Vorlagenoptionen** ein. Es sind die Optionen der Vorlage selbst. Console App bietet zum Beispiel **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** und **Enable native AOT publish**. **Additional template options (advanced)** nimmt alle weiteren Optionen so an, wie Sie sie nach `dotnet new` tippen würden.
5. Wählen Sie **Erstellen**. Bei leerem Projektnamen ist die Schaltfläche deaktiviert. **Zurück** kehrt zum ersten Schritt zurück.

Als ich **Erstellen** wählte, schrieb OpenDevelop `HelloWorld.slnx` und den Projektordner. Bevor es die Projektmappe öffnete, fragte es, ob ich dem Ordner vertraue; siehe [Ihr erstes Projekt](first-project.md#open-a-project-you-already-have).

## Projekte, die keine .NET-Projekte sind {#folder-projects}

Ab 6.0.1 kann „Neues Projekt“ auch ein Projekt anlegen, das keine Projektmappe aufnehmen kann, etwa ein Lazarus-Projekt. OpenDevelop selbst hat keine solche Vorlage; sie stammt aus einer Erweiterung, oder Sie haben sie mit `dotnet new install` hinzugefügt.

Bei einer solchen Vorlage schreibt OpenDevelop keine Projektmappe und blendet die Felder der Projektmappe aus. Das neue Projekt wird als Ordner geöffnet, wie bei [Einen Ordner öffnen](projects.md#open-a-folder). Lassen Sie **Verzeichnis für Projekt erstellen** ausgewählt, damit das Projekt in einem Ordner mit seinem Namen liegt; ohne die Auswahl kommen die Dateien direkt an den Speicherort. Beim Hinzufügen eines Projekts zu einer geöffneten Projektmappe werden diese Vorlagen nicht aufgeführt.

Wenn Sie selbst eine solche Vorlage schreiben, geben Sie ihr in ihrer `template.json` das Tag `"opens": "folder"`.

## Welche Vorlage für welche Aufgabe {#which-template-for-which-job}

| Sie möchten | Suchen Sie nach |
|---|---|
| Ein Befehlszeilenprogramm | **Console App** |
| Eine Bibliothek zum Teilen von Code | **Class Library** |
| Eine Windows-Desktop-App | **WPF Application** oder **Windows Forms App**; siehe [UI-Frameworks](../ui-framework/README.md) |
| Eine WPF-App für Windows, macOS und Linux | **WPF Application (OpenAvalon)**. Unter macOS ausprobiert: Sie wird erstellt, startet mit F5 und öffnet sich im Designer |
| Eine Website oder einen Dienst | **ASP.NET Core**-Vorlagen, **Blazor Web App**, **Web API**, **Worker Service** |
| Tests | **xUnit**-, **MSTest**- oder **NUnit**-Testprojekte; siehe [Unit-Tests](unit-testing.md) |
| Eine Telefon- oder plattformübergreifende App | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Ab 6.0.1 stehen unter macOS und Linux die Vorlagen für WPF und Windows Forms von Microsoft am Ende der Liste, sind mit **Nur Windows** gekennzeichnet und nennen die OpenAvalon-Vorlage, die überall läuft. Wenn Sie dort ein solches Projekt anlegen, fragt OpenDevelop, ob `EnableWindowsTargeting` hinzugefügt werden soll, was das Projekt zum Erstellen außerhalb von Windows braucht. **Abbrechen** führt zum Fenster zurück.

Die Designer für WPF und Windows Forms werden in [Visuelle Designer](designers.md) beschrieben.
