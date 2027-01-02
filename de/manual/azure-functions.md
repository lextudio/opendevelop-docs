# Azure Functions

Das Azure Functions-Add-In legt mit den Azure Functions Core Tools (`func`) Azure Functions-Projekte an, fügt Funktionen hinzu, führt sie auf Ihrem Computer aus und startet den Speicheremulator Azurite. Alles läuft lokal: Sie brauchen kein Azure-Konto, und nichts wird in Azure bereitgestellt.

> **Neu und Vorschau.** Das Add-In ist Teil des Releases `v6.0.2` von [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) und funktioniert mit OpenDevelop 6.0.0 und neuer. Installieren Sie es über den **AddIn Manager**, wie in [Zusätzliche Add-Ins](extra-addins.md) beschrieben.

## Was Sie zuerst brauchen {#what-you-need-first}

- Die [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), Version 4. Das Add-In legt Projekte für das isolierte Workermodell mit .NET 8, .NET 9 oder .NET 10 an.
- Ein [.NET SDK](dotnet-sdks.md) für das gewählte Framework.
- Um Timer-, Warteschlangen- und Blobfunktionen auszuführen, die eine Speicherverbindung brauchen, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), zum Beispiel aus `npm install -g azurite`. HTTP-Funktionen brauchen es nicht.

## OpenDevelop sagen, wo die Werkzeuge sind {#tell-opendevelop-where-the-tools-are}

Wenn `func` oder Azurite an einem Ort installiert ist, an dem das Add-In nicht sucht, wählen Sie es unter **Extras > Optionen > Tools > Azure Functions**. Jedes Feld zeigt, was die automatische Suche findet; lassen Sie es leer, um das zu verwenden. Eine von Ihnen gewählte Datei wird ausschließlich verwendet: Existiert sie nicht, sagt das Azure Functions-Fenster das.

## Ein Projekt anlegen {#create-a-project}

1. Wählen Sie **Extras > Azure Functions**. Die Statuszeile zeigt, was von `func`, dem .NET SDK und Azurite gefunden wurde.
2. Wählen Sie **New Project** und füllen Sie das Formular aus: den Ordner, in dem das Projekt angelegt wird (**Durchsuchen** wählt ihn), den Projektnamen, das Zielframework (`net8.0`, `net9.0` oder `net10.0`) und die Triggervorlage der ersten Funktion. Wählen Sie **OK**.
3. Warten Sie. Ein echtes `func init` und `func new` dauerten auf einem Mac mit Apple Silicon jeweils etwa 30 Sekunden. Die Zeile am unteren Rand des Fensters meldet „Created“ mit dem Ordner des Projekts, wenn es fertig ist.
4. Öffnen Sie die neue `.csproj` mit **Datei > Öffnen > Projektmappe**.

**New Function** fügt dem Projekt der geöffneten Projektmappe, das eine `host.json` hat, eine Funktion hinzu.

## Ausführen {#run-it}

Wählen Sie **Run (func start)**. Dies startet `func start` im Bereich **Terminal** im Ordner des Projekts und benötigt einen vertrauenswürdigen Ordner. Das Terminal listet die Funktionen und ihre Adressen auf; eine HTTP-Funktion antwortet unter `http://localhost:7071/api/<name>`.

**Start Azurite** führt Azurite im Terminal aus, mit seinen Daten im lokalen Anwendungsdatenordner von OpenDevelop. **Use Azurite Storage** setzt `AzureWebJobsStorage` in der `local.settings.json` des Projekts auf `UseDevelopmentStorage=true`. Ein mit `func init` angelegtes Projekt hat diesen Wert bereits, das ist also für Projekte gedacht, die woandershin zeigen.

## Was ausprobiert wurde {#what-was-tried}

Der gesamte Weg wurde in OpenDevelop 6.0 unter macOS mit Core Tools 4.17.0 und dem .NET 11 SDK durch einen Test nachvollzogen, der die IDE steuert: **New Project** legte ein .NET 10-Projekt mit einer HTTP-Funktion an, das Projekt wurde geöffnet, **New Function** fügte eine Timer-Funktion hinzu, **Use Azurite Storage** behielt die Einstellung bei, und **Run (func start)** startete das Projekt im Terminal, wo es `http://localhost:7071/api/Function1` mit „Welcome to Azure Functions!“ beantwortete. Es dauerte etwa dreieinhalb Minuten. Ein zweiter Lauf, mit Azurite, legte ein Projekt mit einer Timer-Funktion an, startete Azurite mit **Start Azurite** und führte das Projekt aus; der Host meldete, dass es läuft. Ein dritter Lauf legte ein Projekt mit einer Warteschlangenfunktion an, stellte eine Nachricht in ihre Warteschlange, führte das Projekt aus, und die Funktion entnahm die Nachricht aus der Warteschlange. Ohne Azurite bricht dieselbe Art von Projekt beim Start mit „Connection refused“ auf Port 10000 ab. Andere Vorlagen wurden nur von Hand außerhalb der IDE ausprobiert, und Windows und Linux wurden nicht ausprobiert.
