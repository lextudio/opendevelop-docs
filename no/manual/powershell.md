# PowerShell

PowerShell-tillegget legger til fullføring, kontroller, formatering, hjelp, kjøring og feilsøking for PowerShell-skript.

> **Nytt og i forhåndsversjon.** Tillegget er en del av utgivelsen `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) og virker med OpenDevelop 6.0.0 og nyere. Installer det fra **Tilleggsadministrasjon**, slik [Ekstra tillegg](extra-addins.md) beskriver.

## Dette trenger du {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 eller nyere (`pwsh`). Tillegget inneholder PowerShell Editor Services, som gir fullføringen og kontrollene. Hvis `pwsh` er installert der OpenDevelop ikke finner det, velger du det i **Verktøy > Alternativer > PowerShell**.

## Skrive et skript {#write-a-script}

Åpne en `.ps1`-, `.psm1`- eller `.psd1`-fil. Du får fullføring, navigering og funnene fra PSScriptAnalyzer i **Feilliste**. Hurtigmenyen i redigeringsprogrammet har også **Show PowerShell Help** og **Expand PowerShell Aliases**.

**Format Document** følger stilen og alternativene i **Verktøy > Alternativer > PowerShell**. Den samme siden har argumentene til skriptene dine og innstillingsfilen til PSScriptAnalyzer.

## Kjøre og feilsøke {#run-and-debug}

- **Feilsøking > Run PowerShell Script** kjører skriptet i terminalen.
- **F8** kjører de markerte linjene.
- **Feilsøking > Debug PowerShell Script** feilsøker det. Skriptet kjører i en PowerShell-konsoll i terminalen, der du kan skrive kommandoer mens det er satt på pause.

## Pester-tester {#pester-tests}

I en fil med navnet `*.Tests.ps1` kjører **Run Pester Tests** blokken `Describe`, `Context` eller `It` ved markøren, eller hele filen. **Debug Pester Tests** gjør det samme i feilsøkeren. Begge krever Pester 5 eller nyere.

## Hva som ble prøvd {#what-was-tried}

Utviklerne installerte tillegget med Tilleggsadministrasjon i OpenDevelop 6.0.2 på Ubuntu (ARM64) og så fullføring i en `.ps1`-fil med PowerShell installert. Feilsøking og Pester-tester ble ikke prøvd med denne utgivelsen. Jeg har ikke prøvd dette tillegget.
