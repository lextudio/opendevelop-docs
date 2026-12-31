<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ein vorhandenes Projekt öffnen

Übernehmen Sie eine Projektmappe oder einen Ordner aus einem anderen Editor, und erstellen und starten Sie das Programm.

Dies ist die Einführung **Ein vorhandenes Projekt öffnen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Das Projekt öffnen {#open}

Wählen Sie eine Projektmappe (.sln oder .slnx) oder eine Projektdatei. OpenDevelop arbeitet mit Projekten im SDK-Stil: Ihre erste Zeile nennt ein Sdk. Ältere Projekte müssen zuerst konvertiert werden.

Schaltfläche in der IDE: **Projekt/Projektmappe öffnen**

## 2. Entscheiden, ob Sie dem Projekt vertrauen {#trust}

Beim Erstellen eines Projekts kann Code aus seinem Ordner ausgeführt werden, daher fragt OpenDevelop zuerst. Wählen Sie „Ordner vertrauen“, wenn Sie wissen, woher der Code stammt. Im eingeschränkten Modus können Sie lesen und bearbeiten, aber nicht erstellen oder ausführen. Mit Extras > Arbeitsbereichsvertrauen ändern Sie Ihre Entscheidung. Markieren Sie diesen Schritt dann als erledigt.

## 3. Das Programm erstellen {#build}

Drücken Sie F8. Wenn etwas nicht stimmt, führt der Bereich „Fehlerliste“ es auf; doppelklicken Sie auf einen Eintrag, um zur Stelle zu gelangen. Wenn das .NET SDK fehlt oder das falsche ist, wählen Sie unter Extras > Optionen > .NET SDK ein anderes. Markieren Sie diesen Schritt dann als erledigt.

## 4. Ausführen {#run}

Wenn die Projektmappe mehrere Programme enthält, klicken Sie im Bereich „Projekte“ mit der rechten Maustaste auf das gewünschte und wählen Sie „Als Startprojekt festlegen“. Drücken Sie dann F5.

Schaltfläche in der IDE: **Debuggen starten**

## 5. Oder einen Ordner öffnen {#folder}

Datei > Öffnen > Ordner öffnen öffnet einen Ordner ohne Projektmappe, wie es andere Editoren tun. Der Bereich „Projekte“ zeigt seine Dateien, und ein Node.js-Programm oder eine Webseite in .vscode/launch.json lässt sich starten. Markieren Sie diesen Schritt dann als erledigt.

## 6. Wie es weitergeht {#more}

Das Handbuch enthält mehr über Projektmappen, Ordner und ältere Projekte.

[Handbuch öffnen](../projects.md)

## Mehr dazu {#read-more}

- [Ihr erstes Projekt](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
