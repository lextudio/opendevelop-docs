<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ein einfaches Add-In schreiben

Fügen Sie dem Menü Extras von OpenDevelop einen eigenen Befehl hinzu.

Dies ist die Einführung **Ein einfaches Add-In schreiben** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Add-In-Projekt erstellen {#create}

Wählen Sie „OpenDevelop Extension“, geben Sie einen Namen ein und erstellen Sie die Projektmappe.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Den Befehl ansehen {#look}

Öffnen Sie HelloCommand.cs aus dem Bereich „Projekte“. \[Contribution\] teilt dem Build mit, dass die Klasse der IDE etwas hinzufügt. CommandConfiguration enthält den Namen des Befehls und sein Menü. ExecuteCommandAsync wird ausgeführt, wenn der Benutzer ihn wählt.

## 3. Die Meldung ändern {#change}

Ersetzen Sie in ExecuteCommandAsync "Hello from" durch einen eigenen Text.

## 4. Das Add-In ausprobieren {#run}

Drücken Sie F5. Ein zweites OpenDevelop startet mit Ihrem Add-In und eigenen Einstellungen. Wählen Sie Ihren Befehl in dessen Menü Extras.

Schaltfläche in der IDE: **Debuggen starten**

## 5. Das Add-In debuggen {#breakpoint}

Klicken Sie in den Rand links neben der Zeile, die mit "string document" beginnt, um einen Haltepunkt zu setzen, und wählen Sie Ihren Befehl im zweiten OpenDevelop erneut. Das erste zeigt, wo es angehalten hat.

## 6. Wie es weitergeht {#more}

Die Anleitung zeigt, wie Sie Toolfenster, Optionen, Editorfunktionen und Texte in mehreren Sprachen hinzufügen und wie Sie Ihr Add-In veröffentlichen.

[Anleitung öffnen](../../../extensibility/getting-started.md)
