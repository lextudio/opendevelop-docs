<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ihre erste Webseite

Schreiben Sie einen kleinen Webserver und öffnen Sie seine Seite im Browser.

Dies ist die Einführung **Ihre erste Webseite** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Webprojekt anlegen {#create}

Wählen Sie „ASP.NET Core Empty“, geben Sie einen Namen ein und erstellen Sie die Projektmappe.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Die Seite schreiben {#write}

Öffnen Sie Program.cs im Bereich „Projekte“. Ersetzen Sie die Zeile mit app.MapGet durch diese:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Das Programm ausführen {#run}

Drücken Sie F5. Der Webserver startet, und Ihre Seite öffnet sich im Browser.

Schaltfläche in der IDE: **Debuggen starten**

## 4. Eine zweite Adresse hinzufügen {#address}

Beenden Sie das Programm mit Umschalt+F5 und fügen Sie diese Zeile über app.Run ein:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Drücken Sie wieder F5 und hängen Sie im Browser /time an die Adresse an. Jedes Mal, wenn Sie die Seite laden, zeigt sie die neue Zeit. Markieren Sie diesen Schritt dann als erledigt.

## Mehr dazu {#read-more}

- [Web projects](../../../manual/web-projects.md)
