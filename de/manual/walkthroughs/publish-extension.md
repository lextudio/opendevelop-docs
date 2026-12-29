<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ein Add-In veröffentlichen

Verpacken Sie Ihr Add-In, testen Sie das Paket und lassen Sie andere es von GitHub installieren.

Dies ist die Einführung **Ein Add-In veröffentlichen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ihr Add-In öffnen {#open}

Öffnen Sie die Projektmappe eines Add-Ins, das funktioniert. Die Einführung „Ein einfaches Add-In schreiben“ zeigt, wie Sie eines schreiben.

## 2. Das Add-In verpacken {#pack}

Klicken Sie mit der rechten Maustaste auf das Projekt, wählen Sie „Im Terminal öffnen“ und geben Sie diesen Befehl ein:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

Im Ordner bin/odaddin liegt jetzt eine Datei mit dem Namen des Projekts und der Endung .odaddin.

Markieren Sie diesen Schritt dann als erledigt.

## 3. Das Paket testen {#test}

Öffnen Sie Extras > AddIn Manager, wählen Sie „Aus Archiv installieren“ und dann die Datei. Starten Sie OpenDevelop neu und probieren Sie Ihr Add-In so aus, wie es Ihre Benutzer tun werden.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Auf GitHub veröffentlichen {#release}

Legen Sie den Code in ein öffentliches GitHub-Repository. Erstellen Sie dort ein Release mit dem Tag v1.0.0 und hängen Sie die Datei an, auf der Website oder mit der GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Das Tag muss zur Version des Pakets passen.

Markieren Sie diesen Schritt dann als erledigt.

## 5. Anderen die Installation erklären {#users}

Benutzer geben Ihr Repository als owner/name unter Extras > Optionen > Add-Ins > Vertrauenswürdige Repositorys ein. Der AddIn Manager bietet dann Ihr Add-In und seine Updates an. Ein Add-In hat alle Rechte seines Benutzers; sagen Sie deshalb, wer Sie sind.

Markieren Sie diesen Schritt dann als erledigt.

## 6. Weiterlernen {#more}

Die Anleitung enthält die Regeln für Versionen und die anderen Wege der Veröffentlichung.

[Anleitung öffnen](../../../extensibility/publishing.md)

## Mehr dazu {#read-more}

- [AddIns](../../../manual/addins.md)
