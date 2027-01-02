# PowerShell

PowerShell-tillägget lägger till komplettering, kontroller, formatering, hjälp, körning och felsökning för PowerShell-skript.

> **Nytt och i förhandsversion.** Tillägget ingår i utgåva `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) och fungerar med OpenDevelop 6.0.0 och senare. Installera det från **Tilläggshanteraren**, enligt beskrivningen i [Extra tillägg](extra-addins.md).

## Det här behöver du {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 eller senare (`pwsh`). Tillägget innehåller PowerShell Editor Services, som ger komplettering och kontroller. Om `pwsh` är installerat där OpenDevelop inte hittar det väljer du det i **Verktyg > Inställningar > PowerShell**.

## Skriv ett skript {#write-a-script}

Öppna en `.ps1`-, `.psm1`- eller `.psd1`-fil. Du får komplettering, navigering och resultaten från PSScriptAnalyzer i **Fellista**. Redigerarens snabbmeny har även **Show PowerShell Help** och **Expand PowerShell Aliases**.

**Format Document** följer stilen och alternativen i **Verktyg > Inställningar > PowerShell**. Samma sida har argumenten för dina skript och inställningsfilen för PSScriptAnalyzer.

## Köra och felsöka {#run-and-debug}

- **Felsök > Run PowerShell Script** kör skriptet i terminalen.
- **F8** kör de markerade raderna.
- **Felsök > Debug PowerShell Script** felsöker det. Skriptet körs i en PowerShell-konsol i terminalen, där du kan skriva kommandon medan det är pausat.

## Pester-tester {#pester-tests}

I en fil med namnet `*.Tests.ps1` kör **Run Pester Tests** blocket `Describe`, `Context` eller `It` vid markören, eller hela filen. **Debug Pester Tests** gör samma sak i felsökaren. Båda kräver Pester 5 eller senare.

## Vad som har provats {#what-was-tried}

Utvecklarna installerade tillägget med Tilläggshanteraren i OpenDevelop 6.0.2 på Ubuntu (ARM64) och såg komplettering i en `.ps1`-fil med PowerShell installerat. Felsökning och Pester-tester har inte provats med den här utgåvan. Jag har inte provat det här tillägget.
