# C# Interactive ja F# Interactive

Interaktiivinen ikkuna suorittaa koodia sitä mukaa kuin kirjoitat sitä, ilman projektia. Kokeile sillä lauseketta tai muutamaa tiedoston riviä. OpenDevelopissa on **C# Interactive** ja **F# Interactive**, molemmat [**Terminaali**](terminal.md)-paneelissa.

Molemmat kuuluvat OpenDevelopiin versiosta 6.0.0 alkaen. Vanhemmissa versioissa ei ole C# Interactivea, ja niiden F# Interactive tarvitsee .NET Frameworkin `fsi.exe`:n, joten se ei toimi macOS:ssä eikä Linuxissa.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Kokeile C#:ää heti](walkthroughs/csharp-interactive.md), [Opi F#:ää](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Avaa ikkuna {#open}

Valitse **Näytä > C# Interactive** tai **Näytä > F# Interactive**. Se käyttää .NET SDK:ta, joka on valittu kohdassa **Työkalut > Asetukset > .NET SDK**; katso [.NET SDK:t](dotnet-sdks.md). Se toimii avoimen ratkaisun kansiossa tai avoimessa kansiossa.

Tämä suorittaa koodia, joten se ei käynnisty, kun kansio on rajoitetussa tilassa. Katso [Työtilan luottamus](workspace-trust.md).

## Kirjoita koodia {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- C#:ssa jätä viimeinen puolipiste pois nähdäksesi lausekkeen arvon. Puolipisteeseen päättyvä rivi ei näytä mitään.
- Määrittelemäsi pysyy käytettävissä seuraavissa syötteissä.
- Keskeneräinen syöte jatkuu seuraavalla rivillä, joka alkaa pisteellä. Se suoritetaan, kun se on valmis.
- C# Interactive tuntee uuden konsoliprojektin nimitilat, joten `List<int>` tai `File` eivät tarvitse `using`-direktiiviä.
- F#:ssa päätä syöte merkkeihin `;;`.

## Lähetä koodia editorista {#send-code}

Valitse koodia C#- tai F#-tiedostossa ja paina **Alt+Enter** tai valitse editorin hiiren kakkospainikkeen valikosta tai **Muokkaa**-valikosta **Lähetä C# Interactiveen** tai **Lähetä F# Interactiveen**. Macissa Alt on Option-näppäin.

Ilman valintaa OpenDevelop lähettää kohdistimen rivin ja siirtää kohdistimen seuraavalle riville, joten voit käydä tiedoston läpi painamalla näppäintä toistuvasti. Ikkuna avautuu, jos se ei ole vielä auki, ja näppäimistö pysyy editorissa. F#:ssa OpenDevelop lisää `;;`-merkit.

C# Interactive ei tunne projektiasi: sillä ei ole viittauksia projektin omiin tyyppeihin eikä sen paketteihin.

## C# Interactiven komennot {#commands}

| Komento tai näppäin | Mitä se tekee |
|---|---|
| `#help` | Luettelee komennot ja näyttää kansion ja .NET-version |
| `#reset` | Unohtaa kaiken ja aloittaa alusta |
| `#clear` | Tyhjentää näytön |
| `#r "path.dll"` | Lisää viittauksen |
| `#load "file.csx"` | Suorittaa tiedoston ikkunassa |
| `#exit` | Lopettaa sen |
| Sarkain | Täydentää nimen |
| Alt+ylänuoli, Alt+alanuoli | Aiemmat ja myöhemmät syötteet |
| Ctrl+C | Pysäyttää suoritettavan koodin |

Jos koodi ei pysähdy kahdessa sekunnissa Ctrl+C:n jälkeen, C# Interactive käynnistyy uudelleen ja sen muuttujat häviävät. Loputon silmukka tekee näin.

F# Interactive on SDK:n `dotnet fsi`. `#help;;` luettelee sen komennot, ja `#quit;;` lopettaa sen. Käynnistä uusi lähettämällä koodia uudelleen.

Jos haluat pysähtyä keskeytyskohtiin, tee sen sijaan virheenkorjaus tiedostolle: katso [C#:n tiedostopohjaiset sovellukset](projects.md#file-based-apps).

## Mitä kokeilin {#what-i-tried}

macOS:ssä Apple-sirulla ja .NET SDK 11:llä version 6.0.0 testiversiolla: kumpaakin ikkunaa, rivi kerrallaan Alt+Enterillä kummallakin kielellä, C#-virhettä ja poikkeusta, `#help`-komentoa, Ctrl+C:tä loputtomassa silmukassa ja F# Interactiven käynnistämistä uudelleen `#quit;;`-komennon jälkeen. En kokeillut komentoja `#r`, `#load` ja `#reset`, täydennystä enkä Windowsia tai Linuxia.
