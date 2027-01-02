# Zusätzliche Add-Ins (Vorschau)

Das Repository [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) veröffentlicht Add-Ins, die nicht im OpenDevelop-Paket enthalten sind. Installieren Sie sie bei Bedarf über den **AddIn Manager**.

> **Weniger stabil, weniger Unterstützung.** Diese Add-Ins sind weniger stabil als die mit OpenDevelop ausgelieferten. Sie werden auch weniger unterstützt. Rechnen Sie mit fehlenden Teilen, nicht übersetzten Beschriftungen und Funktionen, die nicht auf jeder Plattform funktionieren. Melden Sie Probleme in den [OpenDevelop-Issues](https://github.com/lextudio/OpenDevelop/issues).

## Installieren {#install-them}

OpenDevelop 6.0 vertraut `lextudio/opendevelop-addins` von Haus aus. Seine Add-Ins sind unter **Verfügbar** in **Extras > AddIn Manager** aufgeführt. Sie stammen als `.odaddin`-Dateien aus den GitHub-Releases dieses Repositorys.

1. Öffnen Sie **Extras > AddIn Manager**.
2. Wählen Sie ein Add-In unter **Verfügbar** aus und wählen Sie **Installieren**. Es erscheint kein Bestätigungsdialog.
3. Starten Sie OpenDevelop neu. Das Add-In wird nach dem Neustart geladen.

Der Manager bietet das neueste Release des Repositorys an. Zeigt er noch ein älteres oder ein neues Add-In nicht, wählen Sie **Aktualisieren**: Die Liste kann von einem früheren Besuch stammen.

Das aktuelle Release ist `v6.0.2` und funktioniert mit OpenDevelop 6.0.0 und neuer. Es fügt neun Add-Ins hinzu: Python, PowerShell, den Firefox-Debugger, den .NET MAUI-Designer, Aspire, Azure Functions, AWS Lambda, Google Cloud und Copilot CLI for Chat. Die übrigen Add-Ins sind dieselben wie in `v6.0.1`. Die Release Notes von [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) und [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) nennen die Änderungen und die bekannten Probleme.

Ein Add-In, das Ihr System nicht unterstützt, wird nicht installiert. Unter macOS zeigt **C++ Binding** „Cpp Binding cannot be installed here: it supports only windows, and this is macos.“ Auch der **File Type Registerer** wird unter macOS nicht installiert.

Die 29 Add-Ins von `v6.0.2` sind zusammen ein Download von etwa 330 MB. Davon entfallen 117 MB auf den Uno- und WinUI-Designer, 87 MB auf den .NET MAUI-Designer und 70 MB auf Stride Game Studio.

## Die Add-Ins {#the-addins}

Ich habe 14 Add-Ins von `v6.0.1` in OpenDevelop 6.0.1 unter macOS (Apple Silicon) installiert: alle außer Profiler, Code Coverage, Container Manager, File Type Registerer, Stride Game Studio und C++ Binding. Alle wurden geladen. Wo die letzte Spalte `v6.0.1` nennt, habe ich es dort gesehen. Der Rest stammt aus früheren Testbuilds und Release Candidates, unter macOS, wenn kein anderes System genannt ist. Unter Windows haben die Entwickler drei Add-Ins von Release `v6.0.0-rc12` mit dem AddIn Manager in einer späten Testversion von 6.0.0 installiert: C++ Binding, Reporting und Workflow Designer. Alle drei wurden geladen. Auch etwas ältere Builds der anderen wurden dort geladen. Unter Ubuntu haben die Entwickler Workflow Designer und Code Coverage mit dem AddIn Manager installiert: Workflow Designer wurde benutzt, mit seinen Dialogen über einem schwebenden Fenster; Code Coverage wurde nur geladen.

| Add-In | Was es tut | Wo man es findet | Was beobachtet wurde |
|---|---|---|---|
| [Python](python.md) | Vervollständigung, Ausführen, Debuggen und Tests für Python | Eine `.py`-Datei öffnen | Farben und die Meldung zu ty |
| [PowerShell](powershell.md) | Vervollständigung, Ausführen und Debuggen von Skripts | Eine `.ps1`-Datei öffnen | Vervollständigung funktioniert |
| [Firefox-Debugger](web-projects.md#debug-in-firefox) | Debuggt Seiten in Firefox | Eine `launch.json`-Konfiguration vom Typ `firefox` | Wird für einen Ordner angeboten |
| [.NET MAUI-Designer](maui-designer.md) | Entwirft MAUI-Seiten | Eine MAUI-`.xaml`-Datei öffnen | Funktioniert, mit Lücken |
| [Copilot CLI for Chat](chat.md#github-copilot) | Fügt dem Chat GitHub Copilot hinzu | **Ansicht > Chat** | Ist als Agent aufgeführt |
| HTTP Client | Sendet Anfragen aus `.http`-Dateien | **Extras > HTTP Client** | Funktioniert |
| Resource Editor | Bearbeitet `.resx`-Dateien | Eine `.resx`-Datei öffnen | Funktioniert |
| Regular Expressions Toolkit | Testet reguläre Ausdrücke | **Extras > Toolkit für reguläre Ausdrücke** | Funktioniert |
| [Hex Editor](#hex-editor) | Zeigt Binärdateien hexadezimal an | **Öffnen mit...** bei einer Datei in **Projekte** | Funktioniert |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Entwirft Aktivitäten der Windows Workflow Foundation (CoreWF) | Eine Workflow-`.xaml`-Datei öffnen | Funktioniert |
| MewUI Designer | Entwirft Aprillz.MewUI-Fenster | Eine `.mxaml`-Datei öffnen | Funktioniert |
| [GTK Designer](#gtk-designer) | Entwirft Fenster für GTK 4 | Eine `.ui`-Datei für GTK 4 öffnen | Funktioniert unter Windows; `v6.0.1` auch unter macOS |
| [Uno- und WinUI-Designer](#uno-and-winui-designer) | Entwirft XAML für Uno Platform und WinUI | Eine `.xaml`-Datei eines solchen Projekts öffnen | Neu in `v6.0.1` |
| Class Diagram | Zeichnet die Typen eines Projekts | **Klassendiagramm** im Kontextmenü des Projekts | Funktioniert, mit Lücken |
| Profiler | Zeichnet CPU- und Zuordnungsprofile auf | **Analyse > Profiler** | Funktioniert, mit Lücken |
| Code Coverage | Zeigt, welchen Code die Tests ausgeführt haben | **Analyse > Test > Alle Tests mit Codeabdeckung ausführen** | Funktioniert, mit Lücken |
| Container Manager | Listet Container und Images auf | **Ansicht > Container** | Teilweise |
| [Google Cloud](google-cloud.md) | Zeigt `gcloud`, Cloud Run-Dienste und -Protokolle und stellt in Cloud Run bereit | **Extras > Google Cloud...** | Öffnet sich |
| [AWS Lambda](aws-lambda.md) | Zeigt `aws`, Lambda-Funktionen und -Protokolle und stellt in Lambda bereit | **Extras > AWS Lambda...** | Öffnet sich |
| [Azure Functions](azure-functions.md) | Legt Azure Functions-Projekte lokal an und führt sie aus | **Extras > Azure Functions...** | Öffnet sich |
| [Aspire](aspire.md) | Legt Aspire-Apps an, führt den AppHost aus und hängt den Debugger an | **Extras > Aspire...** | Funktioniert, mit Lücken |
| Database Explorer | Durchsucht Datenbankverbindungen | **Ansicht > Datenbank-Explorer** | Bereich öffnet sich |
| Code Quality | Zeigt Abhängigkeitsmatrizen von Assemblys | **Analyse > Codequalität analysieren** | Öffnet sich |
| Icon Editor | Bearbeitet `.ico`-Dateien | Eine `.ico`-Datei öffnen | Funktioniert unter Windows; `v6.0.1` zeigt auch unter macOS ein Symbol an |
| AddIn Scout | Durchsucht den geladenen AddIn-Tree | **Extras > AddIn Scout** | Funktioniert in `v6.0.1` |
| File Type Registerer | Registriert OpenDevelop-Dateitypen | **Extras > Optionen > Allgemein > Dateiverknüpfungen** | Nur Windows |
| [Reporting](#report-designer) | Entwirft Berichte | Eine `.srd`-Datei öffnen | Funktioniert unter Windows, mit Lücken; `v6.0.1` öffnet einen unter macOS |
| [Stride Game Studio](#stride-game-studio) | Hostet die Asset- und Szeneneditoren von Stride | Die `.sdpkg`-Datei eines Stride-Spiels öffnen | Funktioniert, mit Lücken |
| [C++ Binding](cpp-projects.md) | Öffnet und erstellt C++-Projekte | Eine `.vcxproj`-Datei öffnen | Funktioniert unter Windows, mit Lücken. Nur Windows |

Die in `v6.0.2` neuen neun Add-Ins haben die Entwickler alle mit dem AddIn Manager in OpenDevelop 6.0.2 unter Ubuntu (ARM64) installiert. Alle wurden aufgeführt und geladen. Die letzte Spalte gibt an, was dort zu sehen war. Die Seiten der Add-Ins sagen mehr.

## Hinweise zu den einzelnen Add-Ins {#notes-per-addin}

### HTTP Client {#http-client}

`.http`-Dateien erhalten Syntaxfärbung. Setzen Sie die Einfügemarke auf eine Anfrage und wählen Sie **Extras > HTTP Client > Send HTTP Request** oder denselben Befehl im Kontextmenü. Die Antwort öffnet sich in einem neuen Dokument mit der Statuszeile, den Headern und dem Body.

Alle Befehle dieses Add-Ins sind unter **Extras > HTTP Client**.

Das funktioniert gut mit einem ASP.NET Core-Projekt. Die Vorlage `webapi` erzeugt `Api.http` mit einer Anfrage `GET {{Api_HostAddress}}/weatherforecast/`:

1. Führen Sie das Projekt mit **Projekt ohne Debugger starten** aus. Das Fenster „Ausgabe“ zeigt die Adresse, etwa `Now listening on: http://localhost:5104`. `@Api_HostAddress` am Anfang von `Api.http` enthält dieselbe Adresse.
2. Setzen Sie die Einfügemarke in die Zeile mit `GET` und senden Sie sie. Die Antwort zeigt `HTTP/1.1 200 OK` und die JSON-Vorhersage.

Das Antwortdokument wird unverändert geöffnet, sodass **Alles speichern** und Builds Sie nicht bitten, es zu speichern.

Eine fehlgeschlagene Anfrage zeigt ein Fehlerfenster mit dem Grund, etwa „Request failed: Connection refused (127.0.0.1:18766)“. Wählen Sie **Fortsetzen**, um es zu schließen.

### Resource Editor {#resource-editor}

Er zeigt **Name**, **Typ**, **Inhalt** und **Kommentar** jeder Ressource, mit einem Feld **Filter**.

### Hex Editor {#hex-editor}

Eine Binärdatei öffnet sich im Texteditor. Um sie hexadezimal anzuzeigen, klicken Sie im Bereich **Projekte** mit der rechten Maustaste darauf und wählen **Öffnen mit...** und dann **Hex editor**.

Der Hex-Editor zeigt den Offset, die Bytes und den Text, 16 Bytes je Zeile, mit Spaltenbeschriftungen `0` bis `F`. Ist der Editor schmal, verschiebt eine horizontale Bildlaufleiste die Bytes und den Text, und die Offsetspalte bleibt stehen.

Die Textspalte zeigt für jedes Byte ein Zeichen: druckbare ASCII-Zeichen wie sie sind und für jedes andere Byte einen Punkt.

Ziehen Sie über Bytes in einer der Spalten, um sie auszuwählen. Die Auswahl wird in dieser Spalte hervorgehoben und in der anderen umrandet. Ein Klick auf ein Byte setzt die Einfügemarke darauf, und ein gepunktetes Kästchen markiert dasselbe Byte in der anderen Spalte. Beides funktioniert auch bei gescrollter Ansicht. Das Kopieren von Bytes wurde nicht ausprobiert.

### Workflow Designer und MewUI Designer {#workflow-designer-and-mewui-designer}

Beide öffnen sich mit einer Ansicht **Entwurf** und einer Quellansicht nebeneinander und mit einer Toolbox.

- **Workflow Designer:** Erstellen Sie einen Workflow aus einer der Vorlagen, oder öffnen Sie eine `.xaml`-Datei, die einen enthält. In einem Konsolenprojekt listet die Toolbox von `v6.0.1` 43 Aktivitäten auf, und die Statuszeile nennt die Anzahl der Aktivitäten im Workflow.
- **MewUI Designer:** Die Vorschau zeichnet das Fenster.

Mit `v6.0.1` unter macOS habe ich einem Konsolenprojekt einen Workflow aus der Vorlage hinzugefügt, eine Aktivität **WriteLine** hinzugefügt und ihn bis zum Ende ausgeführt. Ich habe auch eine `.mxaml`-Datei geöffnet.

**Einen Fehler in einem Workflow finden.** Wählen Sie eine Aktivität aus und wählen Sie die Schaltfläche **Haltepunkt** über dem Entwurf (Strg+E, B) und dann **Ausführen**. Die Schaltflächen daneben führen weiter:

| Schaltfläche | Was sie tut | Tasten |
|---|---|---|
| **Fortsetzen** | Läuft bis zum nächsten Haltepunkt weiter | Strg+E, D |
| **Step** | Geht zur nächsten Aktivität, auch zu einer inneren | Strg+E, S |
| **Prozedurschritt** | Geht zur nächsten Aktivität auf derselben Ebene und führt die inneren ohne Halt aus | |
| **Ausführen bis Rücksprung** | Läuft, bis die Aktivität um diese herum verlassen wird | |

Ein Haltepunkt hält an, bevor seine Aktivität ausgeführt wird, und er bleibt bei der Aktivität, wenn Sie den Workflow ändern. Auch Schritte eines Flussdiagramms, die nicht verbunden sind, werden angezeigt. Die Entwickler haben einen Haltepunkt und **Prozedurschritt** mit Release `v6.0.0-rc12` unter Windows ausprobiert. Die anderen Schaltflächen und der Rest dieses Absatzes folgen den Hinweisen zum Release und dem Quellcode.

Der Entwurf zeigt die Aktivität, bei der ein Lauf anhält.

Die Engine, die den Workflow ausführt, stammt aus [Rehosted Workflow Designer](/de/openavalon/showcase#rehosted-workflow-designer) von Andrei Oros.

### GTK Designer {#gtk-designer}

Er fügt `.ui`-Dateien für GTK 4 eine Registerkarte **Entwurf** hinzu. Dateien für GTK 3 öffnen sich nur im Texteditor. GTK 4 muss auf Ihrem Computer installiert sein.

Ein Objekt, das Sie im Designer umbenennen, erhält den neuen Namen auch im Code, und **Rückgängig** nimmt beides zurück. Die Entwickler haben unter Windows ein Fenster mit dem Designer geöffnet. Ich habe es nicht ausprobiert.

Während Sie ein Steuerelement innerhalb einer Box ziehen, zeigt eine Linie, wohin es kommt. Dafür ist OpenDevelop 6.0.1 nötig.

### Uno- und WinUI-Designer {#uno-and-winui-designer}

Er ist der XAML-Designer für Uno-Platform-Projekte unter Windows, macOS und Linux und für WinUI-Projekte unter Windows, mit Hot Reload. Erstellen Sie das Projekt, bevor Sie sein XAML öffnen. Die Vorschau eines WinUI-Projekts ist immer hell. Behalten Sie unter **Extras > Optionen** den Surface host bei, der voreingestellt ist: Der Microsoft WinUI host gehört nicht zum Add-In. Ich habe dieses Add-In installiert, aber kein Projekt damit geöffnet.

### Report Designer {#report-designer}

Das Add-In **Reporting** entwirft Berichte, also `.srd`-Dateien. Wählen Sie **Datei > Neu > Datei** und suchen Sie nach `report`, um einen leeren zu erstellen. Ein Bericht hat drei Registerkarten: den Entwurf, sein XML in **XmlView** und eine Vorschau in **WpfPreview**.

Sie arbeiten mit der Maus:

- **Ein Element hinzufügen:** Ziehen Sie es aus dem Bereich **Toolbox** auf einen Abschnitt, oder wählen Sie es dort aus und zeichnen Sie es. Es gibt `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` und `Image`.
- **Ändern:** Verschieben Sie es, auch in einen anderen Abschnitt, oder ziehen Sie an seinen Griffen. Ziehen Sie einen Rahmen um mehrere Elemente, um sie auszuwählen. Der Bereich **Eigenschaften** zeigt, was sie gemeinsam haben.
- **Weitere Befehle:** Klicken Sie mit der rechten Maustaste auf ein Element für **Ausschneiden**, **Kopieren**, **Einfügen**, **Löschen** und **Code anzeigen**. Auf einer leeren Stelle eines Abschnitts gibt es nur **Einfügen**. Die Abschnitte selbst können nicht gelöscht werden.

Ein Bericht aus SharpDevelop 4 behält beim Speichern, was dieser Designer nicht kennt.

**Gruppen und Sortierung** bearbeiten Sie in **Eigenschaften** oder in einem Dialog. Die Vorschau zeigt Beispielzeilen, keine Daten aus Ihrer Datenbank, und sie exportiert nach PDF.

Was nicht so funktioniert, wie Sie vielleicht erwarten:

- `sum()` in der Seitenfußzeile addiert alle Zeilen des Berichts, nicht die der Seite, wie in SharpDevelop 4.
- Ein Element mit einem Text von mehr als 200 Zeichen lässt sich möglicherweise nicht löschen.
- **Datei > Öffnen** über seine Tasten, Strg+O, tut nichts, solange der Entwurf den Fokus hat. Klicken Sie zuerst in einen anderen Bereich.

Mit `v6.0.1` unter macOS habe ich einen aus der Vorlage erstellten Bericht im Designer geöffnet. Ich habe ihn nicht bearbeitet.

Den Rest haben die Entwickler unter Windows mit eigenen Builds von OpenDevelop und dem Add-In ausprobiert. Mit Release `v6.0.0-rc12` haben sie ein Element verschoben, den Bericht gespeichert und das Kontextmenü geöffnet. Die letzten beiden Punkte der Liste wurden mit diesem Release beobachtet.

### Stride Game Studio {#stride-game-studio}

Die Entwickler von OpenDevelop haben mit Release `v6.0.0-rc9` unter macOS Szenen geöffnet. Es kann immer nur ein Stride-Spiel geöffnet sein.

Ein mit einer älteren Version von Stride erstelltes Spiel braucht ein Upgrade, zum Beispiel von 4.3 auf 4.4. OpenDevelop fragt vorher und listet auf, was sich ändert:

- **Skip** ändert nichts. Das Spiel wird nicht geöffnet.
- **Upgrade** ändert das Projekt und öffnet das Spiel. Die ursprüngliche Projektdatei wird neben dem Spiel in einem Ordner `.stride-backup-` mit der Uhrzeit aufbewahrt.

Ein Upgrade kann Assets beschädigen, committen oder kopieren Sie das Spiel also vorher. Starten Sie OpenDevelop nach **Skip** neu: In Release `v6.0.0-rc9` öffnet sich bis dahin kein Stride-Spiel, obwohl die Meldung sagt, dass Sie die Datei schließen und erneut öffnen können.

Ich habe beide Antworten mit einem kleinen Spiel ohne Assets in einer Testversion von OpenDevelop 6.0.0 unter macOS mit Apple Silicon ausprobiert.

### Class Diagram {#class-diagram}

Wählen Sie **Klassendiagramm** im Kontextmenü eines Projekts im Bereich **Projekte**. Es erzeugt `<project>.cd` und zeichnet die Typen des Projekts. Die Statuszeile zählt die Typen und ihre Beziehungen.

Eigenschaften, die ein `record` in seinem primären Konstruktor deklariert, werden nicht angezeigt. Es erscheinen nur die Eigenschaften im Rumpf des Records.

### Profiler {#profiler}

**Analyse > Profiler > Aktuelles Projekt profilieren (CPU)** startet das Startprojekt und zeigt ein kleines Fenster „Collecting samples...“. Benutzen Sie das Programm und wählen Sie dann **Beenden und Bericht anzeigen**. Der Bericht öffnet sich als `cpu.nettrace`, mit einer Zeitleiste und einer **Aufrufstruktur**. Seine Dateien werden im Ordner `.od/profiling` der Projektmappe aufbewahrt.

Bei einem ASP.NET Core-Projekt entfiel der größte Teil der Aufrufstruktur auf den Prozess `dotnet run` (`Microsoft.DotNet.Cli...`), nicht auf die Webanwendung. Mit einem Konsolen- oder Desktopprojekt wurde der Profiler nicht ausprobiert.

### Code Coverage {#code-coverage}

**Analyse > Test > Alle Tests mit Codeabdeckung ausführen** erstellt die Tests, führt sie mit AltCover aus und öffnet den Bereich **Code-Abdeckung**.

Bei einem aus der Vorlage `xunit` erstellten xUnit-Projekt listete der Bereich die Assemblys des Testframeworks auf (`xunit.core`, `Microsoft.TestPlatform...`) und meldete keinen ihrer Codes als besucht. Die Vorlage hat kein zu testendes Projekt. Die Abdeckung eines separaten zu testenden Projekts wurde nicht ausprobiert.

### Container Manager {#container-manager}

Der Bereich **Container** fand das Befehlszeilentool `container` von Apple und zeigte seine Version und eine Zählung, etwa „1 containers (1 running), 8 images“. Die Liste selbst blieb leer. **Extras > Container Manager** wurde nicht ausprobiert.

Das Add-In färbt auch Dockerfiles. Siehe [Dockerfile-Hervorhebung und -Vervollständigung](dockerfile.md).

**Ein .NET-Projekt in einem Container debuggen.** Das habe ich nicht ausprobiert. Das Projekt muss .NET 10 oder neuer als Ziel haben.

- **Add Container Launch Profile** im Kontextmenü eines Projekts schreibt ein Startprofil mit `"commandName": "Docker"`. Mit diesem Profil debuggt F5 das Projekt in einem neuen Linux-Container, und Strg+F5 führt es dort aus. Der Container wird entfernt, wenn das Programm endet.
- **Attach Debugger** in der Liste der Container verbindet den Debugger mit einem .NET-Programm in einem laufenden Container.
- C#-[Hot Reload](debugging.md#change-code-while-it-runs) funktioniert in einem Container. Mit F5 ist nichts weiter nötig. Mit **Attach Debugger** muss der Container mit `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` gestartet worden sein, und er muss denselben Build ausführen, der im Ausgabeordner des Projekts liegt. Wenn nicht, enthält die Ausgabe **Debuggen** eine Zeile, die mit „No Hot Reload:“ beginnt und den Grund nennt, und Sie können ohne Hot Reload debuggen.
- Unmittelbar nach dem Öffnen eines Projekts werden seine Verweise noch geladen. OpenDevelop kann Sie dann bitten, die Änderung gleich noch einmal anzuwenden.

Hot Reload wurde mit einer .NET 10-Konsolen-App in Apples `container` unter macOS mit Apple Silicon getestet. Webprojekte, Docker, Podman, Windows und Linux wurden nicht getestet.

### Database Explorer {#database-explorer-and-chat}

Der Bereich zeigt **Verbindung hinzufügen...** und einen Knoten **Datenbanken**. Die Entwickler haben unter Linux und macOS eine Verbindung zu SQLite hergestellt. Ich habe keine ausprobiert.

[Chat](chat.md) ist Teil von OpenDevelop und kein Add-In, das Sie installieren.

### Code Quality {#code-quality}

Es öffnet den **Code Quality Analyzer** mit einer Registerkarte **Abhängigkeitsmatrix**, den Schaltflächen **Assembly hinzufügen** und **Assembly des aktuellen Projekts hinzufügen** und „Please select an assembly“. Das Laden einer Assembly wurde nicht ausprobiert.

### Regular Expressions Toolkit {#regular-expressions-toolkit}

Es öffnet sich als Dokumentregisterkarte. Geben Sie ein Muster in **Regex** und etwas Text in das Feld darunter ein und wählen Sie dann **Suchen**. Die Treffer werden mit **Wert**, **Index**, **Ende**, **Länge** und **Gruppen** aufgelistet. Nur **Suchen** wurde ausprobiert.

### AddIn Scout {#addin-scout}

Die Registerkarte öffnet sich mit der Liste der Add-Ins und ihrer Pfade links und den Details rechts.

### Icon Editor {#addins-that-did-not-work}

Er zeigt die Bilder eines Symbols in allen Größen und Farbtiefen. Die Entwickler haben ihn unter Windows ausprobiert, und ich habe unter macOS mit `v6.0.1` ein Symbol geöffnet.

### StyleCop-Regeln {#stylecop}

Das Add-In Source Analysis, das Code mit StyleCop prüfte, wird nicht mehr veröffentlicht. Wenn Sie es haben, entfernen Sie es im **AddIn Manager**. Es wird nicht gebraucht: [Fügen Sie das NuGet-Paket](packages.md#add-a-package) `StyleCop.Analyzers` zu Ihrem C#-Projekt hinzu. Beim Erstellen meldet der Compiler die Regeln als Warnungen mit Nummern wie SA1300. Ich habe die Version 1.2.0-beta.556 des Pakets mit einem kleinen Konsolenprojekt unter macOS und `dotnet build` ausprobiert, nicht in der IDE.

## Ein Add-In entfernen {#remove-an-addin}

Wählen Sie es unter **Installiert** aus, wählen Sie **Deinstallieren** oder **Deaktivieren** und starten Sie neu. Siehe [Add-Ins](addins.md).
