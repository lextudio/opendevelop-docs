# WPF- tai Windows Forms -ohjelman siirtäminen

Monen ohjelman siirto [OpenAvaloniin](openavalon.md) on yksi rivi projektitiedostossa. Tämä sivu tekee sen OpenDevelopissa kahdella pienellä esimerkillä. Kuvat ovat macOS:stä.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Suorita WPF- tai Windows Forms -ohjelma kaikissa järjestelmissä](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Ennen kuin aloitat {#before-you-start}

- Käytä OpenDevelop 6.0.0:aa tai uudempaa.
- Tee työstäsi commit, jotta voit palata takaisin.
- Projektitiedoston on oltava SDK-tyylinen: sen ensimmäinen rivi nimeää `Sdk`:n. [Muunna vanha projekti](../manual/projects.md#sdk-style) ensin Windowsissa.
- Projektin on kohdistuttava .NET 10:een tai .NET 11:een. Jos se kohdistuu .NET Frameworkiin tai vanhempaan .NETiin, päivitä se ensin Windowsissa ja tarkista, että se toimii yhä.
- Etsi kohdassa [Mikä vaatii lisätyötä](#what-needs-more-work) mainitut osat.

## WPF {#wpf}

Esimerkki on [TipCalculator](../../ui-framework/samples/TipCalculator), ikkuna, jossa on tekstiruutu, liukusäädin ja tietojen sidonta.

### 1. Avaa projekti {#1-open-the-project}

Valitse **Tiedosto > Avaa > Projekti/ratkaisu** ja valitse `TipCalculator.csproj`. macOS:ssä ja Linuxissa `MainWindow.xaml`-tiedoston suunnittelunäkymä sanoo, ettei se voi näyttää Microsoftin WPF:n projektia:

![Suunnittelunäkymä sanoo, että projekti käyttää Microsoftin WPF:ää, joka toimii vain Windowsissa](../../ui-framework/images/wpf-before.png)

**Koosta > Koosta ratkaisu** epäonnistuu siellä myös. **Virheluettelo**-paneeli sanoo, että Windowsiin kohdistuvaa projektia ei voi koostaa tässä käyttöjärjestelmässä. Windowsissa molemmat toimivat.

### 2. Vaihda SDK {#2-change-the-sdk}

Napsauta projektia **Projektit**-paneelissa hiiren kakkospainikkeella ja valitse **Muokkaa projektitiedostoa**. Muuta ensimmäinen rivi eikä mitään muuta:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Tallenna tiedosto. OpenDevelop lataa projektin uudelleen.

![Projektitiedosto uudella ensimmäisellä rivillä ja sen alla viimeisimmän koonnin virheet](../../ui-framework/images/wpf-project-file.png)

Kohdekehys pysyy `net10.0-windows`:na, ja `UseWPF` pysyy myös. Ohjelma toimii silti jokaisessa järjestelmässä.

### 3. Koosta ja katso ikkunaa {#3-build-and-look-at-the-window}

Valitse **Koosta > Koosta ratkaisu**. Ensimmäinen koonti lataa OpenAvalonin. `MainWindow.xaml`-tiedoston suunnittelunäkymä näyttää sitten ikkunan, ja sen alla oleva rivi nimeää OpenAvalonin:

![Suunnittelunäkymä näyttää juomarahalaskurin ikkunan](../../ui-framework/images/wpf-after.png)

### 4. Suorita se {#4-run-it}

Valitse **Virheenkorjaus > Suorita ilman virheenkorjausta**. XAML- ja C#-tiedostot ovat yhä samat kuin ennen.

## Windows Forms {#windows-forms}

Esimerkki on [Notes](../../ui-framework/samples/Notes), lomake, jossa on tekstiruutu, painike ja luettelo. Vaiheet ovat samat, ja rivi on sama:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` ja kohdekehys pysyvät ennallaan.

Koonnin jälkeen suunnittelunäkymä näyttää lomakkeen:

![Suunnittelunäkymä näyttää muistiinpano-ohjelman lomakkeen](../../ui-framework/images/winforms-after.png)

## Ratkaisut, joissa on useita projekteja {#solutions-with-several-projects}

Kirjoita versio kerran `global.json`-tiedostoon ratkaisun kansiossa:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Projektit käyttävät sitten `Sdk="OpenAvalon.Sdk"` ilman versiota. Jos sinulla on jo `global.json`, lisää siihen `msbuild-sdks`-osa. Muuta jokainen projekti, joka käyttää WPF:ää tai Windows Formsia. Projektit, jotka eivät käytä kumpaakaan, pysyvät ennallaan.

## Jos editori näyttää yhä virheitä {#if-the-editor-still-shows-errors}

Koosta ratkaisu. Editori voi merkitä uuden SDK:n tyyppejä ja muita nimiä virheiksi, kunnes koonti on ladannut paketit ja luonut puuttuvan koodin.

## Mikä vaatii lisätyötä {#what-needs-more-work}

Ohjelma, joka koostuu, ei ole valmis. Nämä osat riippuvat Windowsista, joten käy ne läpi yksi kerrallaan:

| Ohjelmasi käyttää | Mitä odottaa |
|---|---|
| Windows-funktioita `DllImport`-määritteen kautta, ikkunakahvoja (`HWND`) tai COM:ia | Niitä ei ole macOS:ssä eikä Linuxissa. Korvaa ne tai kutsu niitä vain Windowsissa. |
| `D3DImage`:a, Direct3D:tä tai natiiveja ohjausobjekteja ikkunan sisällä | Ei siirrettävissä. Suunnittele korvaaja. |
| Tulostamista WPF-ohjelmassa | Käyttää macOS:ssä ja Linuxissa CUPSia. Testaa omilla asiakirjoillasi. |
| Tulostamista Windows Forms -ohjelmassa | Toimii vain Windowsissa. Versiosta 12.0.0-preview.225 alkaen tulostuksen esikatselu avautuu myös macOS:ssä ja Linuxissa, mutta sen **Print**-painike epäonnistuu siellä. |
| `NotifyIcon`:ia, ilmoitusalueen kuvaketta | Ohjelma toimii macOS:ssä ja Linuxissa, mutta kuvaketta ei näy siellä. Älä tee siitä ainoaa tapaa avata tai sulkea ikkunaa. |
| `RenderTargetBitmap`:ia, esimerkiksi ikkunan tallentamiseen kuvana | Toimi pienessä ohjelmassa macOS:ssä. Testaa muissa järjestelmissä. |
| Näytönlukijoita ja muita esteettömyystyökaluja | Osittain Windowsissa ja macOS:ssä, Linuxissa ei vielä mitään. |
| Muiden yritysten kirjastoja | Monet toimivat muutoksitta. Testaa jokainen, varsinkin jos se kutsuu itse Windowsia. |
| Tiedostopolkuja | Käytä `Path.Combine`-metodia. Tiedostonimissä kirjainkoolla on väliä useimmissa Linux-järjestelmissä. |

[Mitä OpenAvalon tarjoaa](openavalon.md#what-openavalon-provides) kertoo kunkin osan tilan.

Testaa sitten ohjelma jokaisessa järjestelmässä, jota haluat tukea.

Jos jokin toimii Microsoftin versiolla mutta ei tällä, [avaa issue](README.md#getting-help) ja liitä pieni ohjelma, joka näyttää sen.

Kokeilin molempia esimerkkejä version 6.0.0 testiversiossa macOS:ssä Apple-sirulla IDE:n automaation kautta: .NET 11:llä ne koostuivat, avautuivat suunnittelijassa ja käynnistyivät. .NET 10:llä ne koostuivat ja käynnistyivät. Tämä tehtiin versiolla 12.0.0-preview.220. Versiolla 12.0.0-preview.242 vain koostin ne. En kokeillut Windowsia enkä Linuxia.
