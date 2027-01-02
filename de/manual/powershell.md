# PowerShell

Das PowerShell-Add-In ergänzt Vervollständigung, Prüfungen, Formatierung, Hilfe, Ausführen und Debuggen für PowerShell-Skripts.

> **Neu und Vorschau.** Das Add-In ist Teil des Releases `v6.0.2` von [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) und funktioniert mit OpenDevelop 6.0.0 und neuer. Installieren Sie es über den **AddIn Manager**, wie in [Zusätzliche Add-Ins](extra-addins.md) beschrieben.

## Voraussetzungen {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 oder neuer (`pwsh`). Das Add-In enthält PowerShell Editor Services, das die Vervollständigung und die Prüfungen liefert. Ist `pwsh` an einem Ort installiert, an dem OpenDevelop es nicht findet, wählen Sie es unter **Extras > Optionen > PowerShell** aus.

## Ein Skript schreiben {#write-a-script}

Öffnen Sie eine `.ps1`-, `.psm1`- oder `.psd1`-Datei. Sie erhalten Vervollständigung, Navigation und die Befunde von PSScriptAnalyzer in der **Fehlerliste**. Das Kontextmenü des Editors enthält außerdem **Show PowerShell Help** und **Expand PowerShell Aliases**.

**Format Document** folgt dem Stil und den Optionen unter **Extras > Optionen > PowerShell**. Dieselbe Seite enthält die Argumente Ihrer Skripts und die Einstellungsdatei von PSScriptAnalyzer.

## Ausführen und debuggen {#run-and-debug}

- **Debuggen > Run PowerShell Script** führt das Skript im Terminal aus.
- **F8** führt die markierten Zeilen aus.
- **Debuggen > Debug PowerShell Script** debuggt es. Das Skript läuft in einer PowerShell-Konsole im Terminal, in der Sie während einer Unterbrechung Befehle eingeben können.

## Pester-Tests {#pester-tests}

In einer Datei mit dem Namen `*.Tests.ps1` führt **Run Pester Tests** den `Describe`-, `Context`- oder `It`-Block an der Einfügemarke oder die ganze Datei aus. **Debug Pester Tests** macht dasselbe im Debugger. Beide benötigen Pester 5 oder neuer.

## Was ausprobiert wurde {#what-was-tried}

Die Entwickler haben das Add-In mit dem AddIn Manager in OpenDevelop 6.0.2 unter Ubuntu (ARM64) installiert und mit installierter PowerShell die Vervollständigung in einer `.ps1`-Datei gesehen. Debuggen und Pester-Tests wurden mit diesem Release nicht ausprobiert. Ich habe dieses Add-In nicht ausprobiert.
