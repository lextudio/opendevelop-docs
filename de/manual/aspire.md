# Aspire

[Aspire](https://aspire.dev/) startet eine Reihe von Diensten aus einem C#-Projekt, dem **AppHost**. Das Aspire-Add-In legt solche Apps an und führt sie aus OpenDevelop heraus aus, mit Ihrem eigenen Befehlszeilentool `aspire`.

> **Neu und Vorschau.** Das Add-In ist Teil des Releases `v6.0.2` von [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) und funktioniert mit OpenDevelop 6.0.0 und neuer. Installieren Sie es über den **AddIn Manager**, wie in [Zusätzliche Add-Ins](extra-addins.md) beschrieben.

## Was Sie brauchen {#what-you-need}

- Die **Aspire CLI**. Siehe [wie man sie installiert](https://aspire.dev/get-started/install-cli/). Ich habe Version 17.0.2 verwendet.
- Das .NET SDK.
- Docker oder Podman nur für Ressourcen, die in Containern laufen, etwa einen Redis-Cache.

OpenDevelop sucht `aspire` im Pfad unter **Extras > Optionen > Tools > Aspire**, dann in der Variablen `OD_ASPIRE`, dann in `PATH` und den üblichen Installationsordnern. Die CLI verwendet das .NET SDK, das Sie unter **Extras > Optionen > .NET SDK** gewählt haben. In einem Ordner, dem Sie nicht vertrauen, werden **Add Aspire Support**, **Ausführen** und **Add an Integration** nicht ausgeführt.

## Mit Aspire beginnen {#start-with-aspire}

**Eine neue App.** Wählen Sie **Datei > New Aspire App** oder dieselbe Schaltfläche im Aspire-Fenster. Geben Sie einen Ordner und einen Namen an. OpenDevelop legt die Aspire-Starterprojektmappe an (einen AppHost, Dienststandardwerte, ein Web-Frontend und eine API), öffnet sie und macht den AppHost zum Startprojekt. Beim ersten Mal werden auch die Vorlagen heruntergeladen.

**Eine vorhandene Projektmappe.** Wählen Sie **Add Aspire Support** im Kontextmenü der Projektmappe oder eines Webprojekts und wählen Sie die Projekte aus, die Aspire startet. Ein neues AppHost-Projekt wird der Projektmappe hinzugefügt und zum Startprojekt. Hat die Projektmappe bereits einen AppHost, werden die Projekte ihm hinzugefügt. Ihre Dienstprojekte werden nicht geändert. Um einen Dienst mit einem anderen zu verbinden, verwenden Sie selbst `WithReference` im Quellcode des AppHost.

## Mit F5 ausführen {#run-with-f5}

Ist der AppHost das Startprojekt, startet **F5** den AppHost und seine .NET-Dienste aus der IDE heraus, ohne den Befehl `aspire`. Container und andere Programme werden weiterhin von Aspire gestartet.

- Der Debugger hängt sich vom Programmstart an an jeden Dienst an, der einen Haltepunkt hat oder eine Bibliothek mit Haltepunkt verwendet. Den AppHost debuggt er, wenn der AppHost einen Haltepunkt hat. Ohne Haltepunkt wird nichts debuggt, und das Aspire-Fenster sagt das.
- Um nur ein Projekt zu debuggen, klicken Sie im Aspire-Fenster mit der rechten Maustaste darauf und wählen **Debug This Project on F5**.
- Wenn mehr als ein Programm debuggt wird, siehe [Mehrere Programme debuggen](debugging.md#debug-several-programs).
- **Strg+F5** führt alles ohne Debugger aus. **Umschalt+F5** beendet den AppHost und jeden Dienst.
- Ein Dienst außerhalb der Projektmappe oder eine einzelne C#-Datei wird ausgeführt, aber nicht debuggt.
- Der Browser öffnet sich nicht von selbst. Verwenden Sie **Open the Aspire Dashboard** im Aspire-Fenster.
- Die Ausgabe des AppHost steht im Bereich „Ausgabe“, Kategorie **Aspire**. Wenn Sie den AppHost debuggen, enthält auch die Debugausgabe sie, mit dem Anmeldetoken des Dashboards. Entfernen Sie das Token, bevor Sie diese Ausgabe weitergeben.

## Das Aspire-Fenster {#the-aspire-window}

Öffnen Sie es mit **Extras > Aspire**. Die Zeile unter der Symbolleiste zeigt die CLI-Version, den AppHost und ob er läuft.

| Schaltfläche oder Menüeintrag | Was er tut |
|---|---|
| **Ausführen** | Führt `aspire run` im Terminal aus. Die Liste zeigt dann die Ressourcen mit ihrem Status, ihrem Zustand und ihren Endpunkten. |
| **Beenden** | Beendet den AppHost und seine Ressourcen. |
| **Attach the Debugger** | Hängt sich an das ausgewählte .NET-Projekt an. Haltepunkte funktionieren ab dann, nicht vom Programmstart an. |
| **Follow the Selected Resource's Logs** | Öffnet eine Terminal-Registerkarte mit den Protokollen. |
| **Add an Integration** | Führt `aspire add` im Terminal aus. |
| **Check Environment** | Führt `aspire doctor` aus und zeigt das Ergebnis in einer Meldung. |
| **Open the Aspire Dashboard** | Öffnet das Dashboard in Ihrem Browser. |

Das Kontextmenü einer Ressource kann sie auch im Browser öffnen und sie starten, beenden, neu starten oder neu erstellen.

## Das HTTPS-Entwicklungszertifikat {#the-https-development-certificate}

**Ausführen** ändert nie, wem Ihr Computer vertraut. Wenn das Terminal sagt, dass dem HTTPS-Entwicklungszertifikat nicht vertraut wird, und Sie ihm vertrauen möchten, führen Sie dies selbst aus. Ihr System fragt nach Ihrem Kennwort.

```bash
aspire certs trust
```

## Geheimnisse {#secrets}

Der Befehl `aspire describe` gibt die gesamte Umgebung jeder Ressource aus, Geheimnisse eingeschlossen. Lesen Sie seine Ausgabe, bevor Sie sie in einen Fehlerbericht kopieren.

## Was ausprobiert wurde {#what-was-tried}

Unter macOS mit Apple Silicon, einer Testversion von 6.0.0 und der Aspire CLI 17.0.2, ohne Containerlaufzeit, über die Automatisierung der IDE. Die Prüfungen stehen in `tests/check-aspire.py`.

- **Add Aspire Support** auf einer Projektmappe mit zwei Webprojekten, **Ausführen**, das Anhängen des Debuggers und das Anhalten an einem Haltepunkt sowie **Beenden**.
- **Datei > New Aspire App**, als Befehl ausgeführt und nicht mit der Maus angeklickt.
- **Follow Logs** und **Add an Integration** haben ihre Terminal-Registerkarten geöffnet. Ich habe weder die Protokolle gelesen noch eine Integration hinzugefügt.

Mit einer späteren Testversion wurde auch F5 mit je einem Haltepunkt in zwei Diensten ausprobiert: Beide wurden debuggt und hielten an ihrer Zeile an, und **Beenden** beendete sie. Der Rest von [Mit F5 ausführen](#run-with-f5) wurde nicht ausprobiert.

Nicht ausprobiert: die Schaltfläche für eine neue App, das Menü eines einzelnen Projekts, die Schaltflächen für Dashboard und Endpunkte, das Ergebnis von **Check Environment**, das Starten und Beenden einzelner Ressourcen, die Optionsseite, Ressourcen in Containern, Windows und Linux.
