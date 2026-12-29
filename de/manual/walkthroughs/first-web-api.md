<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Eine Web-API schreiben

Beantworten Sie Anforderungen anderer Programme mit JSON und debuggen Sie eine Anforderung.

Dies ist die Einführung **Eine Web-API schreiben** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Eine Web-API erstellen {#create}

Wählen Sie „ASP.NET Core-Web-API“ (ASP.NET Core Web API), geben Sie einen Namen ein und erstellen Sie die Projektmappe.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Eine Adresse hinzufügen {#write}

Öffnen Sie Program.cs im Bereich „Projekte“ und fügen Sie diese Zeile über app.Run ein:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Der Teil in geschweiften Klammern wird der Adresse entnommen, und was Sie zurückgeben, wird zu JSON.

## 3. Ausprobieren {#run}

Drücken Sie F5. Der Bereich „Terminal“ zeigt die Adresse des Servers, zum Beispiel `http://localhost:5241`. Öffnen Sie sie im Browser und hängen Sie /hello/Ada an. Die Antwort enthält einen Gruß und die Uhrzeit.

Schaltfläche in der IDE: **Debuggen starten**

## 4. Eine Anforderung debuggen {#breakpoint}

Beenden Sie das Programm mit Umschalt+F5. Klicken Sie in Ihrer Zeile auf new, drücken Sie F9, um dort einen Haltepunkt zu setzen, und drücken Sie F5. Laden Sie die Adresse im Browser neu: Das Programm hält an, und der Bereich „Lokale Variablen“ zeigt den Namen. F5 sendet die Antwort.

## 5. Die API für andere beschreiben {#openapi}

Öffnen Sie /openapi/v1.json im Browser, während das Programm läuft. Dieses Dokument führt alle Adressen mit ihren Parametern auf, und andere Tools können es lesen. Die Datei mit der Endung .http enthält Beispielanforderungen.

Markieren Sie diesen Schritt dann als erledigt.

## Mehr dazu {#read-more}

- [Web projects](../../../manual/web-projects.md)
