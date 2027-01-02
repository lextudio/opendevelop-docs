# PowerShell

PowerShell-apuohjelma lisää PowerShell-skripteille koodin täydennyksen, tarkistukset, muotoilun, ohjeen, suorittamisen ja virheenkorjauksen.

> **Uusi ja esiversio.** Apuohjelma kuuluu [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)-säilön julkaisuun `v6.0.2` ja toimii OpenDevelop 6.0.0:ssa ja uudemmissa. Asenna se **Apuohjelmien hallinnasta**, kuten [Ylimääräiset apuohjelmat](extra-addins.md) kuvaa.

## Mitä tarvitset {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 tai uudempi (`pwsh`). Apuohjelma sisältää PowerShell Editor Services -palvelun, joka tuottaa täydennyksen ja tarkistukset. Jos `pwsh` on asennettu paikkaan, josta OpenDevelop ei löydä sitä, valitse se kohdassa **Työkalut > Asetukset > PowerShell**.

## Kirjoita skripti {#write-a-script}

Avaa `.ps1`-, `.psm1`- tai `.psd1`-tiedosto. Saat koodin täydennyksen, siirtymisen ja PSScriptAnalyzerin havainnot **Virheluettelo**-paneeliin. Editorin pikavalikossa on myös **Show PowerShell Help** ja **Expand PowerShell Aliases**.

**Format Document** noudattaa tyyliä ja asetuksia kohdassa **Työkalut > Asetukset > PowerShell**. Samalla sivulla ovat skriptiesi argumentit ja PSScriptAnalyzerin asetustiedosto.

## Suorittaminen ja virheenkorjaus {#run-and-debug}

- **Virheenkorjaus > Run PowerShell Script** suorittaa skriptin päätteessä.
- **F8** suorittaa valitut rivit.
- **Virheenkorjaus > Debug PowerShell Script** korjaa sen virheitä. Skripti suoritetaan päätteen PowerShell-konsolissa, jossa voit kirjoittaa komentoja, kun suoritus on keskeytetty.

## Pester-testit {#pester-tests}

Tiedostossa, jonka nimi on `*.Tests.ps1`, **Run Pester Tests** suorittaa kohdistimen kohdalla olevan `Describe`-, `Context`- tai `It`-lohkon tai koko tiedoston. **Debug Pester Tests** tekee saman virheenkorjaimessa. Molemmat vaativat Pester 5:n tai uudemman.

## Mitä kokeiltiin {#what-was-tried}

Kehittäjät asensivat apuohjelman Apuohjelmien hallinnalla OpenDevelop 6.0.2:een Ubuntussa (ARM64) ja näkivät koodin täydennyksen `.ps1`-tiedostossa, kun PowerShell oli asennettu. Virheenkorjausta ja Pester-testejä ei kokeiltu tässä julkaisussa. En ole kokeillut tätä apuohjelmaa.
