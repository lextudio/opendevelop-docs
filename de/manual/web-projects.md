# Webprojekte

OpenDevelop legt die ASP.NET Core-Projekttypen des .NET SDK an, erstellt sie und führt sie aus. Diese Seite zeigt, was Ihnen jeder gibt und wie Sie ihn ausführen. Die Schritte sind für alle gleich, deshalb stehen sie zuerst.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ihre erste Webseite](walkthroughs/first-web-page.md), [Eine Web-App mit Blazor schreiben](walkthroughs/first-blazor-app.md), [Eine Web-API schreiben](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Anlegen, ausführen und anhalten {#create-run-and-stop}

1. Wählen Sie **Datei > Neu > Projektmappe**, suchen Sie die Vorlage (siehe [Projekttypen und Sprachen](templates.md)), geben Sie einen Namen ein, prüfen Sie den Speicherort und wählen Sie **Erstellen**.
2. Prüfen Sie die Ports in `Properties/launchSettings.json`. Siehe [Die Ports festlegen](#set-the-ports).
3. Wählen Sie **Erstellen > Projektmappe erstellen**.
4. Wählen Sie **Debuggen > Ohne Debugger ausführen**. Die App startet mit `dotnet`. Der Server gibt die Adresse aus, auf der er lauscht, zum Beispiel `Now listening on: http://localhost:5101`. Wo dieser Text in der IDE erscheint, wurde für diese Seite nicht geprüft.
5. Öffnen Sie diese Adresse in einem Browser. Hat das Startprofil in `launchSettings.json` `"launchBrowser": true`, öffnet sich die Seite von selbst, sobald der Server antwortet. **Debuggen > Ausführen** tut das auch. Die Entwickler von OpenDevelop haben das getestet; ich habe es nicht ausprobiert. Der Browser öffnet sich auch, wenn das Programm beim Start nichts schreibt. Damit der Server zuerst die Startseite ausführt, sodass ein Haltepunkt dort anhält, bevor der Browser sich öffnet, aktivieren Sie **Startseite vor dem Öffnen des Browsers anfordern** auf der Seite **ASP.NET Core-Start** der Projektoptionen. Sie ist standardmäßig deaktiviert.

Um an einem Haltepunkt anzuhalten, starten Sie stattdessen mit **Debuggen > Ausführen**. Siehe [Eine Web-App debuggen](#debug-a-web-app).

## Die Ports festlegen {#set-the-ports}

`Properties/launchSettings.json` enthält die Adressen, auf denen die App lauscht, eine Liste je Profil (`http` und `https`). In der für diese Seite verwendeten Version kann ein in OpenDevelop angelegtes Projekt in jeder Adresse den Port `0` erhalten:

```json
"applicationUrl": "http://localhost:0"
```

Die App bricht dann beim Start mit der Meldung „Dynamic port binding is not supported when binding to localhost“ ab. Dies wurde bei **ASP.NET Core Web API** beobachtet. Sehen Sie in jedem Webprojekt, das Sie anlegen, in die Datei und ersetzen Sie eine `0` durch eine feste Nummer, zum Beispiel:

```json
"applicationUrl": "http://localhost:5100"
```

Im Profil `https` hat der Wert zwei Adressen, zum Beispiel `"https://localhost:7100;http://localhost:5100"`. Speichern Sie die Datei, bevor Sie das Projekt ausführen. Die anderen Projekte auf dieser Seite wurden mit auf diese Weise auf feste Nummern gesetzten Ports ausgeführt.

## Die Projekttypen {#the-project-types}

| Vorlage | Was Sie bekommen | Ausführen, dann |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs`, das jede Anforderung mit einem Text beantwortet | `GET /` gibt `Hello World!` zurück |
| **ASP.NET Core Web API** | `Program.cs` mit einem Endpunkt `/weatherforecast`, einer `.http`-Datei, einem OpenAPI-Dokument | `GET /weatherforecast` gibt JSON zurück |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` mit `.cshtml`-Seiten und ihren `.cshtml.cs`-Klassen | `GET /` gibt die Startseite zurück |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` und `Views/` | `GET /` gibt die Startseite zurück |
| **Blazor Web App** | `Components/` mit `App.razor`, einem Layout und Seiten wie `Counter.razor` | `GET /` gibt die Seite der App zurück |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; läuft im Browser | `GET /` gibt die Seite zurück, die die App lädt |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` und `Services/GreeterService.cs` | beantwortet gRPC-Clients |
| **Worker Service** | `Program.cs` und `Worker.cs`; keine Webseite | protokolliert jede Sekunde eine Zeile |

Jede davon lässt sich aus OpenDevelop erstellen und starten. Es folgt ein Abschnitt zu jeder, dann die Features, die alle gemeinsam haben.

### Web-API {#web-api}

`Program.cs` ordnet `GET /weatherforecast` zu, das eine Liste von fünf Vorhersagen als JSON zurückgibt. In der Entwicklungsumgebung liefert die Vorlage außerdem ein OpenAPI-Dokument unter `/openapi/v1.json`. Das Projekt hat eine `.http`-Datei mit einer Beispielanforderung.

### Razor Pages und MVC {#razor-pages-and-mvc}

Beide erzeugen Seiten auf dem Server. Ein Razor Pages-Projekt führt jede Seite als `.cshtml`-Datei mit einer Klasse `.cshtml.cs` daneben und ein gemeinsames Layout in `Pages/Shared`. Ein MVC-Projekt hat `HomeController` in `Controllers/` und eine Ansicht für jede Aktion in `Views/Home`.

### Blazor {#blazor}

Eine **Blazor Web App** rendert ihre Komponenten, etwa `Counter.razor`, auf dem Server. Eine **Blazor WebAssembly Standalone App** hat keinen eigenen Servercode: Der Browser lädt die .NET-Laufzeit herunter und führt die Komponenten aus. In beiden ist eine Komponente eine `.razor`-Datei mit Markup und einem `@code`-Block. Der Editor behandelt `.razor`-Dateien als Razor und `.razor.css`-Dateien als CSS.

### gRPC {#grpc}

Der Dienst wird in `Protos/greet.proto` beschrieben, und `Services/GreeterService.cs` implementiert ihn. Eine gewöhnliche Anforderung eines Browsers an die Dienstadresse bekommt die Antwort `400 Bad Request`, weil die Adresse gRPC und kein gewöhnliches HTTP spricht. Verwenden Sie zum Aufrufen einen gRPC-Client. Für diese Seite wurde kein Client ausprobiert.

### Worker Service {#worker-service}

Ein Worker Service ist ein Programm, das im Hintergrund läuft und keine Webseite hat. `Worker.cs` enthält eine Schleife, die einmal pro Sekunde die Zeit protokolliert, und `Program.cs` startet sie. Führen Sie es mit **Debuggen > Ohne Debugger ausführen** aus; die Protokollzeilen erscheinen in der Konsolenausgabe des Programms.

Das Fenster „Neues Projekt“ kann zwei Vorlagen mit dem Namen **Worker Service** auflisten. Eine davon stammt aus dem Vorlagenpaket für Microsoft Identity, wenn dieses Paket in Ihrem .NET SDK installiert ist, und ist ein älteres, anderes Projekt. Wählen Sie den Eintrag mit dem Kurznamen `worker`; das Fenster zeigt den Kurznamen unter der Beschreibung der Vorlage.

## Eine Web-App debuggen {#debug-a-web-app}

Setzen Sie einen Haltepunkt in den Code, der eine Anforderung verarbeitet, zum Beispiel in eine Zeile des Handlers `/weatherforecast` eines Web-API-Projekts, und wählen Sie **Debuggen > Ausführen**. Sobald die App läuft, senden Sie eine Anforderung aus einem Browser oder aus der `.http`-Datei. Der Debugger hält in der Zeile an, und der Bereich **Lokale Variablen** zeigt die Variablen des Handlers. In einem ausprobierten Web-API-Projekt listete der Bereich `index` und `summaries` auf. Fahren Sie mit den in [Debuggen](debugging.md) beschriebenen Befehlen fort.

Der eigene Code der Seite wird in Chrome, Edge oder Chromium debuggt. Arc wird nicht unterstützt. Um einen anderen Chromium-Browser zu verwenden, setzen Sie vor dem Start von OpenDevelop die Variable `CHROME_PATH` auf dessen Programm. Ich habe das nicht ausprobiert.

Der Browser startet mit einem neuen, leeren Profil, sodass Sie dort bei keiner Website angemeldet sind. Edge öffnet als Gast, weil es sich sonst mit dem Geschäftskonto von Windows anmeldet und Ihre Daten synchronisiert. OpenDevelop löscht das Profil, wenn das Debuggen endet. Ich habe das im Code gelesen und nicht ausprobiert.

## In Firefox debuggen {#debug-in-firefox}

Das Add-In **Firefox debugger** aus [Zusätzliche Add-Ins](extra-addins.md) debuggt eine Seite in Firefox und in darauf aufbauenden Browsern. Es benötigt [Node.js](https://nodejs.org/). Es ist für einen Ordner gedacht, den Sie mit seiner Datei `.vscode/launch.json` geöffnet haben. Fügen Sie eine Konfiguration mit `"type": "firefox"` und `"request": "launch"` hinzu, mit `"file"` für eine Seite auf der Festplatte oder `"url"` und `"webRoot"` für eine Seite von einem Server. Wählen Sie dann **Debuggen > Ausführen**. Eine `attach`-Konfiguration wird nicht unterstützt. Ein Haltepunkt in Code, der während des Ladens der Seite läuft, kann beim ersten Mal verfehlt werden. Laden Sie die Seite neu.

Unter Ubuntu ist Firefox ein Snap und kann das temporäre Profil nicht lesen. Das Debuggen endet dann mit "connect ECONNREFUSED", und Firefox bleibt geöffnet. Setzen Sie `"tmpDir"` in der Konfiguration auf einen Ordner in Ihrem Arbeitsbereich.

Die Entwickler haben eine Seite mit einem früheren Build unter macOS mit Zen debuggt. Ich habe es nicht ausprobiert.

## Die Dateien eines Webprojekts bearbeiten {#editing-the-files-of-a-web-project}

Der Editor färbt `.razor`-Dateien als Razor, `.razor.css`-Dateien als CSS und `.cs`-Dateien als C#. Codevervollständigung in `.razor`- und `.cshtml`-Dateien und Hot Reload einer laufenden Web-App wurden für diese Seite nicht ausprobiert.

## Veröffentlichen {#publish}

Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Webprojekt und wählen Sie **In Ordner veröffentlichen**. Den Befehl gibt es für ASP.NET Core-Projekte. Andere Programme haben stattdessen [**Veröffentlichen**](publishing.md). Laut dem Code dahinter fragt er nach einem Profil, einer Konfiguration und einem Ausgabeordner (Standard ist `bin/Release/publish`), führt `dotnet publish` aus und öffnet bei Erfolg den Ordner. Er kann `.pubxml`-Profile lesen. Für diese Seite wurde keine Veröffentlichung ausgeführt. Für andere Ziele, etwa Container oder Clouddienste, führen Sie `dotnet publish` mit den vom Ziel benötigten Optionen im [Terminal](terminal.md) aus.

## Nicht abgedeckt {#not-covered}

Andere Webvorlagen im Fenster „Neues Projekt“, zum Beispiel die mit Microsoft Identity, Angular oder React, wurden für diese Seite nicht ausgeführt.
