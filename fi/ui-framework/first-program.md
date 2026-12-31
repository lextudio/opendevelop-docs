# Ensimmäinen OpenAvalon-ohjelmasi {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Tämä sivu luo pienen ikkunan ja suorittaa sen. Vaiheet ovat samat Windowsissa, macOS:ssä ja Linuxissa.

Tarvitset OpenDevelop 6.0.0:n tai uudemman ja .NET 10 SDK:n tai uudemman; katso [OpenDevelopin asentaminen](../manual/installation.md). Paketit tulevat nuget.orgista, joten muuta ei tarvitse määrittää. [OpenAvalon](openavalon.md) kertoo, mikä kehys on.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Ensimmäinen WPF-ohjelmasi](../manual/walkthroughs/first-wpf-program.md), [Näytä tietoja WPF-ikkunassa](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Luo projekti {#create-the-project}

1. Valitse **Tiedosto > Uusi > Ratkaisu**.
2. Kirjoita hakuruutuun `openavalon` ja valitse OpenAvalonin C#:n **WPF-sovellus**.
3. Anna projektin nimeksi `HelloWpf` ja valitse sijainti.
4. Aseta asetus **Framework** siihen .NET-versioon, joka sinulla on.
5. Valitse **Luo**.

## Käytä sen sijaan Microsoftin WPF -projektia {#switch-to-librewpf}

Toinen **WPF-sovellus** -malli tekee projektin Microsoftin WPF:lle, joka toimii vain Windowsissa. Yksi rivi muuttaa sen: napsauta projektia **Projektit**-paneelissa hiiren kakkospainikkeella, valitse **Muokkaa projektitiedostoa** ja muuta ensimmäinen rivi `<Project Sdk="Microsoft.NET.Sdk">` muotoon:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Kauttaviivan jälkeinen numero on versio. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) luettelee uudemmat. [Ohjelman siirtäminen](migrating.md) kertoo tästä lisää.

## Lisää tekstiä {#add-some-text}

Avaa `MainWindow.xaml` ja korvaa sen viimeiset rivit, `Title`-kohdasta alkaen, näillä:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Koosta ja suorita {#build-and-run}

1. Valitse **Koosta > Koosta ratkaisu**. Ensimmäinen koonti lataa paketit, mikä voi kestää muutaman minuutin.
2. Valitse `MainWindow.xaml`-tiedoston **Suunnittelu**-välilehti. Se näyttää ikkunan ja tekstisi:

   ![Suunnittelunäkymä näyttää ikkunan ja sen tekstin](../../ui-framework/images/first-program.png)

3. Valitse **Virheenkorjaus > Suorita ilman virheenkorjausta**. Ikkuna avautuu.

Ennen ensimmäistä koontia editori voi merkitä WPF:n tyyppejä ja muita nimiä virheiksi. Koonti lataa paketit ja luo puuttuvan koodin, minkä jälkeen merkinnät katoavat.

## Seuraavat vaiheet {#next-steps}

- [Siirrä jo olemassa oleva ohjelmasi](migrating.md).
- [Koodin muokkaaminen](../manual/editor.md) ja [Virheenkorjaus](../manual/debugging.md) toimivat kuten kaikissa muissakin projekteissa.

Kokeilin tämän mallin projektia version 6.0.0 testiversiossa macOS:ssä Apple-sirulla ja .NET 11:llä IDE:n automaation kautta: se avautui suunnittelijassa ja käynnistyi. Tein projektin komentorivillä, en valintaikkunassa. OpenAvalon 12.0.0-preview.242:lla vain koostin sen macOS:ssä. Windowsissa uusi projekti koostettiin ja käynnistettiin versiolla 12.0.0-preview.225. En kokeillut Linuxia.
