# PowerShell

De PowerShell-invoegtoepassing voegt codeaanvulling, controles, opmaak, hulp, uitvoeren en foutopsporing toe voor PowerShell-scripts.

> **Nieuw en preview.** De invoegtoepassing is onderdeel van release `v6.0.2` van [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) en werkt met OpenDevelop 6.0.0 en later. Installeer haar via **Beheer van invoegtoepassingen**, zoals [Extra invoegtoepassingen](extra-addins.md) beschrijft.

## Wat u nodig hebt {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 of later (`pwsh`). De invoegtoepassing bevat PowerShell Editor Services, dat de codeaanvulling en controles levert. Als `pwsh` is geïnstalleerd op een plek waar OpenDevelop het niet vindt, kiest u het in **Extra > Opties > PowerShell**.

## Een script schrijven {#write-a-script}

Open een `.ps1`-, `.psm1`- of `.psd1`-bestand. U krijgt codeaanvulling, navigatie en de bevindingen van PSScriptAnalyzer in de **Foutenlijst**. Het contextmenu van de editor heeft ook **Show PowerShell Help** en **Expand PowerShell Aliases**.

**Format Document** volgt de stijl en de opties in **Extra > Opties > PowerShell**. Op dezelfde pagina staan de argumenten van uw scripts en het instellingenbestand van PSScriptAnalyzer.

## Uitvoeren en fouten opsporen {#run-and-debug}

- **Foutopsporing > Run PowerShell Script** voert het script uit in de terminal.
- **F8** voert de geselecteerde regels uit.
- **Foutopsporing > Debug PowerShell Script** spoort fouten op in het script. Het script draait in een PowerShell-console in de terminal, waar u opdrachten kunt typen terwijl het is onderbroken.

## Pester-tests {#pester-tests}

In een bestand met de naam `*.Tests.ps1` voert **Run Pester Tests** het blok `Describe`, `Context` of `It` bij de cursor uit, of het hele bestand. **Debug Pester Tests** doet hetzelfde in de debugger. Beide vereisen Pester 5 of later.

## Wat is geprobeerd {#what-was-tried}

De ontwikkelaars hebben de invoegtoepassing met Beheer van invoegtoepassingen geïnstalleerd in OpenDevelop 6.0.2 onder Ubuntu (ARM64) en zagen codeaanvulling in een `.ps1`-bestand met PowerShell geïnstalleerd. Foutopsporing en Pester-tests zijn niet geprobeerd met deze release. Ik heb deze invoegtoepassing niet geprobeerd.
