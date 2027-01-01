<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ein WPF- oder Windows Forms-Programm auf jedem System ausführen

Stellen Sie ein Programm von Microsofts WPF oder Windows Forms auf OpenAvalon um. Bei vielen Programmen ist es eine einzige Zeile.

Dies ist die Einführung **Ein WPF- oder Windows Forms-Programm auf jedem System ausführen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Das Programm vorbereiten {#prepare}

Committen Sie Ihre Arbeit, damit Sie zurückkehren können. Das Projekt muss im SDK-Stil vorliegen und .NET 10 oder .NET 11 als Ziel haben. Aktualisieren Sie ein älteres Programm zuerst unter Windows und prüfen Sie, ob es noch funktioniert. Markieren Sie diesen Schritt dann als erledigt.

## 2. Eine Zeile ändern {#line}

Öffnen Sie die Projektmappe. Klicken Sie im Bereich „Projekte“ mit der rechten Maustaste auf das Projekt und wählen Sie „Projektdatei bearbeiten“. Ersetzen Sie die erste Zeile durch diese, ändern Sie sonst nichts und speichern Sie die Datei:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.245">
```

## 3. Das Programm erstellen {#build}

Drücken Sie Strg+Umschalt+B. Beim ersten Erstellen wird OpenAvalon heruntergeladen. Ihr XAML und Ihr Code bleiben, wie sie sind. Wenn beim Erstellen ein Fehler gemeldet wird, schlagen Sie ihn in der Anleitung des letzten Schritts nach. Markieren Sie diesen Schritt dann als erledigt.

## 4. Den Entwurf ansehen {#design}

Öffnen Sie ein Fenster oder ein Formular. Die Entwurfsansicht zeigt es an, auch unter macOS und Linux. Markieren Sie diesen Schritt dann als erledigt.

## 5. Das Programm ausführen {#run}

Drücken Sie F5 und probieren Sie jedes Fenster aus. Testen Sie das Programm nach Möglichkeit auch auf einem zweiten System.

Schaltfläche in der IDE: **Debuggen starten**

## 6. Wie es weitergeht {#more}

Die Anleitung führt auf, was mehr Arbeit braucht, zum Beispiel direkte Aufrufe von Windows und Steuerelemente anderer Hersteller.

[Anleitung öffnen](../../ui-framework/migrating.md)

## Mehr dazu {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
