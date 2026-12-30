# OpenDevelop-Benutzerhandbuch

Dieses Handbuch ist für alle, die mit OpenDevelop Programme schreiben. Es beschreibt Version 6.0.0 unter
Windows, macOS und Ubuntu, den [unterstützten Systemen](installation.md#supported-systems). Andere Linux-Distributionen werden nach bestem Bemühen berücksichtigt.

## Hier beginnen {#start-here}

1. [OpenDevelop installieren](installation.md): herunterladen, starten und ein .NET SDK auswählen.
2. [Ihr erstes Projekt](first-project.md): eine Konsolen-App anlegen, erstellen und ausführen.
3. [Projekte und Projektmappen](projects.md): eine Projektmappe öffnen, Dateien und Verweise hinzufügen und das Startprojekt wählen.

Die folgenden Seiten sind danach geordnet, was Sie brauchen: Tutorials vermitteln etwas durch Ausprobieren, Anleitungen helfen bei einer Aufgabe, und
Referenzseiten enthalten Fakten zum Nachschlagen.

## Tutorials {#tutorials}

- [Ihr erstes Projekt](first-project.md): eine Konsolen-App anlegen, erstellen und ausführen.
- [Mehrere Projekte in einer Projektmappe](../../manual/several-projects.md): eine Klassenbibliothek hinzufügen, auf sie verweisen und das Programm ausführen.
- [Einführungen](walkthroughs.md): kurze Anleitungen für C#, Desktop-, Web- und Mobilprogramme, Debuggen, Git, Chat und Add-Ins.

## Anleitungen {#everyday-work}

### Einrichten {#setting-up-the-ide}

- [OpenDevelop installieren](installation.md): herunterladen, starten und ein .NET SDK auswählen.
- [OpenDevelop im Browser](../../manual/web.md): die IDE in Chrome oder Edge ohne Installation verwenden (Vorschau), und wo Ihre Dateien liegen.
- [Die Webversion auf dem eigenen Server](../../manual/web-server.md): sie unter einer eigenen Adresse bereitstellen.
- [Schriftarten, Farben und Designs](../../manual/appearance.md): das Design der IDE, die Schriftart des Editors und die Farben des Codes.
- [Fenster, Bereiche und Layouts](../../manual/windows.md): Bereiche ein- und ausblenden, Layouts speichern und anwenden, und wo Layouts gespeichert sind.
- [Add-Ins](../../manual/addins.md): Add-Ins mit dem AddIn Manager installieren, aktualisieren und entfernen.
- [Zusätzliche Add-Ins (Vorschau)](../../manual/extra-addins.md): die Add-Ins des Repositorys opendevelop-addins.
- [HTML-IntelliSense](../../manual/html-intellisense.md): den Sprachserver für HTML-Dateien installieren.
- [Dockerfile: Hervorhebung und Vervollständigung](../../manual/dockerfile.md): Dockerfiles farbig darstellen und ihren Sprachserver installieren.

### Code schreiben {#write-code}

- [Projekte und Projektmappen](projects.md): eine Projektmappe öffnen, Dateien und Verweise hinzufügen und das Startprojekt wählen.
- [Code bearbeiten](../../manual/editor.md): Vervollständigung, Navigation, Suche, Refactoring und Formatierung.
- [Lesezeichen](../../manual/bookmarks.md): Zeilen markieren und zwischen ihnen springen.
- [Chat und KI-Codevervollständigung](../../manual/chat.md): mit einem Coding-Agenten arbeiten, den Sie selbst installieren.
- [.resx-Dateien übersetzen](../../manual/translator.md): Übersetzungen bearbeiten und prüfen.
- [Viele Dateien zusammen übersetzen](../../manual/translation-projects.md): eine Liste mit denselben Begriffen für alle Dateien einer App.
- [Suche](../../manual/search.md): Text in Dateien finden und den Bereich „Suchergebnisse“ lesen.
- [NuGet-Pakete](../../manual/packages.md): die Pakete eines Projekts hinzufügen, entfernen und wiederherstellen.
- [Textvorlagen (T4)](../../manual/text-templates.md): `.tt`-Vorlagen ausführen, die Code oder Text schreiben.
- [Visuelle Designer](../../manual/designers.md): die Entwurfsansicht von XAML-Dateien und Formularen.
- [F#-Projekte](../../manual/fsharp.md): was in F# funktioniert, die Reihenfolge der Dateien, Skripte, Tests und Debuggen.
- [Visual Basic und F# mit WPF und Windows Forms](../../manual/vb-fsharp-desktop.md): Vorlagen, der Designer und eine Einschränkung beim Erstellen.
- [C++-Projekte](../../manual/cpp-projects.md): was unter Windows zu installieren ist, und was die Fehlermeldungen bedeuten.

### Erstellen, ausführen und testen {#build-run-and-test}

- [Erstellen](../../manual/building.md): Befehle, Konfigurationen, Fehler und Pakete.
- [Fehler und Aufgaben](../../manual/problems.md): die Bereiche „Fehlerliste“ und „Aufgabenliste“.
- [Debuggen](debugging.md): Haltepunkte, Einzelschritte, Variablen und Startprofile.
- [Unit-Tests](../../manual/unit-testing.md): Tests mit dem Bereich „Unit-Tests“ finden, ausführen und debuggen.
- [Webprojekte](../../manual/web-projects.md): ASP.NET Core-Projekte anlegen und ausführen: Web-API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK und Emulatoren](../../manual/android.md): der Android SDK Manager und der Device Manager.
- [Android-Apps](../../manual/android-apps.md): eine Android-App erstellen und im Emulator ausführen, über die Befehlszeile und mit dem Debugger.
- [iOS-Apps](../../manual/ios-apps.md): eine iOS-App erstellen und im Simulator ausführen, über die Befehlszeile und mit dem Debugger.
- [Ein Programm veröffentlichen](../../manual/publishing.md): ein Disk-Image, ein Paket, eine Android-App oder einen Ordner für einen Webserver erstellen.
- [Eine Assembly ohne ihren Quellcode lesen](../../manual/assemblies.md): eine .dll oder .exe als schreibgeschütztes Projekt aus C#-Dateien öffnen.
- [OpenDevelop anstelle von ILSpy verwenden](../../manual/ilspy.md): Suche, Analyse, Metadaten, IL, Vergleichen und PDB-Dateien.

### Weitere Werkzeuge {#other-tools}

- [Git](../../manual/git.md): geänderte Dateien und Zeilen sehen, committen, vergleichen und den Verlauf lesen.
- [GitHub](../../manual/github.md): anmelden, ein Repository klonen und öffnen.
- [Das Terminal](../../manual/terminal.md): eine Befehlszeile in der IDE.
- [C# und F# Interactive](../../manual/interactive.md): Code schon bei der Eingabe ausführen, ohne Projekt.
- [Google Cloud](../../manual/google-cloud.md): Cloud Run-Dienste und ihre Protokolle ansehen und mit `gcloud` in Cloud Run bereitstellen (Add-In als Vorschau).
- [AWS Lambda](../../manual/aws-lambda.md): Lambda-Funktionen und ihre Protokolle ansehen und mit `dotnet lambda` in Lambda bereitstellen (Add-In als Vorschau).
- [Azure Functions](../../manual/azure-functions.md): Azure Functions-Projekte anlegen und mit den Core Tools lokal ausführen (Add-In als Vorschau).

### Probleme beheben {#fix-problems}

- [Problembehandlung](troubleshooting.md): was zu tun ist, wenn das Erstellen, der Designer, die Tests oder der Editor nicht funktionieren.

## Referenz {#reference}

- [Projekttypen und Sprachen](../../manual/templates.md): das Fenster „Neues Projekt“ und welche Vorlage für welche Aufgabe passt.
- [Tastenkombinationen](../../manual/shortcuts.md): die Tastenkombinationen der Menüs an einer Stelle.
- [Das Fenster „Optionen“](../../manual/options.md): wofür die einzelnen Seiten von Extras > Optionen da sind, mit Links zu den Seiten, die sie erklären.
- [Startseite und Menü „Hilfe“](start-page.md): zuletzt verwendete Projektmappen erneut öffnen, die Web-Links und das Infofenster.

## Hintergründe {#explanation}

- [Die .NET-Laufzeit und das .NET SDK](../../manual/dotnet-sdks.md): welches .NET die IDE ausführt und welches Ihre Projekte erstellt.
- [Warum OpenDevelop fragt, ob Sie einem Ordner vertrauen](../../manual/workspace-trust.md): was der eingeschränkte Modus verhindert, und warum.
- [Wie Code zu seinen Farben kommt](../../manual/coloring.md): die Grammatik, der Sprachdienst und die Einstellungen für beide.

## Eine Seite schreiben {#write-a-page}

Wenn eine Seite fehlt oder falsch ist, lesen Sie [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Hilfe erhalten {#getting-help}

Fragen, Ideen und Fehlerberichte sind als
[GitHub-Issues](https://github.com/lextudio/OpenDevelop/issues) willkommen. Nennen Sie Ihre Version, zu finden unter **Hilfe > Info**, und Ihr
Betriebssystem.

## Schreibweisen {#conventions}

**Erstellen > Projektmappe erstellen** bedeutet: Öffnen Sie das Menü **Erstellen** und wählen Sie **Projektmappe erstellen**. **Extras > Optionen** öffnet das
Optionsfenster; die Namen dahinter sind die Kategorie und die Seite in diesem Fenster.

Tastenkombinationen sind für Windows und Linux angegeben, mit den Tastennamen einer deutschen Tastatur: Strg ist auf anderen Tastaturen Ctrl, Umschalt ist Shift. Unter macOS gilt die Befehlstaste anstelle von Strg, also ist Strg+S auch Befehl+S. macOS
behält sich einige Tastenkombinationen selbst vor. Sie können jede Tastenkombination unter **Extras > Optionen > Allgemein > Tastatur** ändern.
