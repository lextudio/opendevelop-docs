# OpenAvalon

[OpenAvalon](/fi/openavalon/) on LeXtudion ylläpitämä avoimen lähdekoodin WPF- ja Windows Forms -jakelu. Se tuo tutun ohjelmointimallin työpöydälle, mobiiliin ja selaimeen. OpenDevelop käyttää OpenAvalonia, ja muut sovellukset voivat käyttää sitä ilman OpenDevelopia. Paketit ovat esiversiojulkaisuja, ja yhteensopivuus riippuu sovelluksesta ja alustasta.

OpenAvalon kokoaa yhteen Wiesław Šoltésin kolmen avoimen lähdekoodin projektin, LibreWPF:n, LibreWinFormsin ja ProGPU:n, koodin ja lisää oman suunnittelutyömme ja korjauksemme. Olemme kiitollisia näistä projekteista: otamme niiden uutta työtä ja tarjoamme muutoksemme takaisin niihin. Paketit ovat nimeltään `OpenAvalon.*` ja sopivat toisiinsa, joten ohjelmasi viittaa vain niihin.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Suorita WPF- tai Windows Forms -ohjelma kaikissa järjestelmissä](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Miten teksti piirretään {#how-text-is-drawn}

Asettelu ja glyfien sijainnit tulevat OpenAvalonin omasta grafiikkamoottorista, joten rivit katkeavat samoista kohdista kaikissa tiloissa. Vain glyfien pikselit eroavat. Ne voivat tulla järjestelmän rasteroijalta, jolloin ne näyttävät samalta kuin muiden ohjelmien teksti siellä, tai OpenAvalonin omalta (ProGPU), jolloin ne näyttävät samalta kaikissa järjestelmissä.

Windowsissa tämä koskee ikkunoita, jotka OpenAvalonin oma hahmonnin piirtää, mikä on erikseen valittava tila. Tavalliset WPF-ikkunat käyttävät siellä WPF:n omaa hahmonninta.

| Järjestelmä | Tila | Sopii | Rajoitukset | Miten sen saa |
|---|---|---|---|---|
| Windows | **ClearType**, DirectWritella: punainen, vihreä ja sininen katetaan erikseen | Terävin teksti tavallisilla LCD-näytöillä 100 %:n koossa, ja se, mitä WPF-ohjelmat yleensä näyttävät | Tarvitsee läpinäkymättömän ikkunan. Värilliset reunat näkyvät, kun tekstiä suurennetaan, myös näyttökuvissa | Oletus, jos ClearType on käytössä Windowsissa; `UseClearType` = `true` |
| Windows | **Harmaasävy**, DirectWritella: yksi peittoarvo kutakin pikseliä kohti | Ei värillisiä reunoja. Oikein myös läpinäkyvissä ikkunoissa ja välimuistitetuilla tasoilla. WinUI:n ulkoasu | Hieman ClearTypea pehmeämpi 100 %:n koossa | Oletus, jos ClearType on pois käytöstä Windowsissa; `UseClearType` = `false` |
| macOS | **Core Text**, fontin pehmennyksellä: yksi peittoarvo kutakin pikseliä kohti | Lähellä natiiveja Mac-ohjelmia, hieman paksummin rungoin. Ei värillisiä reunoja. Käsittelee muuttuvat fontit | Näyttää erilaiselta kuin sama ohjelma muissa järjestelmissä | `UseNativeGlyphRasterization` = `true` |
| Linux, 64-bittinen | **FreeType**, ilman vihjeistystä, rungot hieman vahvistettuina | Lähellä muita Linux-ohjelmia | Tarvitsee `libfreetype.so.6`:n. OpenAvalon piirtää muuttuvat fontit | `UseNativeGlyphRasterization` = `true` |
| Kaikki | **OpenAvalonin oma** | Sama ulkoasu jokaisessa järjestelmässä | Näyttää erilaiselta kuin järjestelmän muut ohjelmat | Oletus macOS:ssä ja Linuxissa; Windowsissa `UseNativeGlyphRasterization` = `false`. Toistaiseksi ainoa tila iPadissa, Androidissa ja selaimessa |

Kumpi valita:

- **Älä aseta mitään Windowsissa** tavalliselle työpöytäohjelmalle. **Valitse siellä harmaasävy** läpinäkyville ikkunoille tai kun otat kuvia ohjelmastasi.
- **Ota järjestelmän rasteroija käyttöön** macOS:ssä ja Linuxissa, kun ohjelmasi pitää näyttää samalta kuin muut siellä. OpenDevelop tekee niin molemmissa; macOS:ssä sen asetus **Piirrä teksti macOS:n tapaan** poistaa sen käytöstä.
- **Valitse OpenAvalonin oma**, kun ohjelman pitää näyttää samalta kaikkialla.

### Aseta tila {#set-the-text-mode}

Projektitiedostossa:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Tai koodissa luokalla `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` asetetaan samalla kahdella tavalla. Muutos näkyy, kun ikkuna piirretään seuraavan kerran.

### Kun toinen tila ottaa vallan {#when-another-mode-takes-over}

- Missä ClearType ei voi toimia, teksti piirretään harmaasävynä. `UseClearType` ei muuta mitään Windowsin ulkopuolella, ja ClearTypea siellä pyytävän tekstin piirtää OpenAvalon itse.
- OpenAvalon piirtää glyfit, joita järjestelmän rasteroija ei piirrä: Windowsissa käännetyn tekstin ja macOS:ssä ja Linuxissa väriglyfit sekä alle 6 tai yli 48 fyysisen pikselin koot.
- Elementin `TextOptions.TextRenderingMode` voittaa asetukset.
- Ympäristömuuttuja `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` poistaa järjestelmän rasteroijan käytöstä kaikissa järjestelmissä. Käytä sitä vertailuun.

Windowsissa kehittäjät vertasivat tiloja DirectWriteen Inter-fontilla 12–24 pikselin koossa asteikolla 0–255: ClearType eroaa enintään 4, harmaasävy enintään 2 ja OpenAvalonin oma piirto keskimäärin 13–36.

Tämä osio kuvaa OpenAvalon 12.0.0-preview.242:ta. Koostin macOS:ssä ohjelman kummallakin asetuksella mutta en vertaillut tiloja jokaisessa järjestelmässä. Fonttien saatavuus ja syöttömenetelmät vaihtelevat alustoittain. OpenDevelopin tekstiasetukset kerrotaan sivulla [Fontit, värit ja teemat](/fi/manual/appearance#editor-font).

## WPF ja Windows Forms samassa ohjelmassa {#wpf-and-windows-forms-in-one-program}

Ohjelma voi käyttää molempia kehyksiä, ja säilössä on siitä esimerkki (`WpfWinFormsHello`). Ne jakavat osan alapuolisesta pinosta mutta eivät vielä kaikkea:

| Kerros | Tila |
|---|---|
| Teksti ja hahmontaminen | Jaettu: molemmat kehykset piirtävät `OpenAvalon.Rendering`- ja `OpenAvalon.Text`-kirjastojen kautta (fontit, muotoilu, glyfien rasterointi, muotoiltu teksti) |
| Syöttömenetelmä ja tiedostovalintaikkunat | Jaettu: yksi kopio koodista palvelee WPF:ää ja Windows Formsia |
| WebView2 | Jaettu: WPF:n ja Windows Formsin ohjausobjektit ovat saman WebView2-ytimen päällä |
| Esteettömyys macOS:ssä | Jaettu: yksi silta natiiveihin esteettömyysrajapintoihin palvelee molempia |
| Suoritusaikaiset kokoonpanot | Jaettu: yksi kopio kokoonpanoista `System.Private.Windows.Core` ja Accessibility |
| Leikepöytä sekä vetäminen ja pudottaminen muiden ohjelmien kanssa | Jaettu versiosta 12.0.0-preview.225 alkaen. Windowsissa WPF säilyttää oman leikepöytäkoodinsa |
| Ikkunat ja ponnahdusikkunat, näytöt, viesti-, väri- ja fonttivalintaikkunat | Ei vielä jaettu: kummallakin kehyksellä on omansa |
| `WindowsFormsHost` (Windows Forms WPF:n sisällä) | Toimii macOS:ssä ja Linuxissa (arm64, Wayland ja X11). Windowsissa isännöity lomake näkyy WPF-ikkunassa; sen syötettä, kohdistusta ja koon muuttamista ei tarkistettu |

Luin tämän säilön tukimatriisista enkä suorittanut esimerkkejä tätä sivua varten. "Muotoiltu teksti on jaettu" on tekstipinon suunnitteluperiaate; en tarkistanut sitä erikseen.

## Suuren ohjelman päivittäisessä käytössä {#used-every-day-by-a-large-program}

OpenDevelop on suuri WPF-ohjelma: IDE, jossa on telakointi, koodieditori, suunnittelijat, terminaali, virheenkorjain ja monia työkaluikkunoita. Se toimii OpenAvalonilla Windowsissa, macOS:ssä ja Linuxissa, ja sen omat testit käynnistävät oikean IDE:n ja ohjaavat sitä: ne suoritetaan Windowsissa ja Linuxissa jatkuvassa integraatiossa ja macOS:ssä kehittäjän omalla Macilla. Asettelun, syötteen, tekstin, ponnahdusikkunoiden tai ikkunoiden ongelma näkyy siksi ensin OpenDevelopissa, ja se korjataan OpenAvaloniin. Se on enemmän käyttöä kuin kehyksen omat esimerkit saavat. Se ei korvaa oman ohjelmasi testaamista jokaisessa kohteessa.

## Mitä OpenAvalon tarjoaa {#what-openavalon-provides}

Sen lisäksi, että OpenAvalon suorittaa WPF- ja Windows Forms -ohjelmia työpöydällä, se tarjoaa:

| Ominaisuus | Mitä saat | Tila |
|---|---|---|
| XAML-lähdekoodigeneraattori | Kääntää XAML:n koodiksi tyypitetyin sidontapoluin, kun tietotyyppi on annettu | Suoritettu Windowsissa, macOS:ssä, Linuxissa, iOS:ssä ja Androidissa |
| C#, Visual Basic ja F# samalla tavalla | SDK antaa kaikille kolmelle käynnistyskoodin. XAML-lähdekoodigeneraattori tukee Visual Basicia samalla generaattorilla, joka kirjoittaa Visual Basicia, ja F#:ia MSBuild-työkalulla. F#-reitissä ei ole C#-lausekkeita eikä Hot Reloadia | F#:n esimerkit sekä Visual Basicin esimerkit generaattorilla ja käännetyllä XAML:lla (BAML) avaavat ikkunansa macOS:ssä, Windowsissa ja Linuxissa (x64 ja ARM64). Se, että ne piirtävät oikein, tarkistettiin vain macOS:ssä |
| NativeAOT | Käännetty XAML ja natiivijulkaisu tuetuille sovelluspoluille | Prototyyppi macOS:ssä Apple-sirulla; iOS:ssä sovellus käännettiin etukäteen ja suoritettiin simulaattorissa ja yhdellä iPadilla; muualla suunnitteilla. Kaikki WPF:n ominaisuudet eivät toimi karsinnan (trimming) tai AOT:n kanssa |
| Mobiili | iOS- ja Android-isännät (head), jotka suorittavat jaettua sovellusta | Ajot tehtiin iOS-simulaattorissa ja Android-emulaattorissa, joten puhelimet ovat esiversiovaiheessa. Android-laitteen kuvatahdistusta ja allekirjoitettua kauppaversiota ei kokeiltu |
| Selain | Selainisäntä: sama WPF-näkymä WebGPU-piirtoalustalla WebAssemblyssä, .NET 11:llä, julkaisussa Mono AOT. Syöte, leikepöytä, kosketus, hiiren osoitin ja syöttömenetelmät (TextCoren kautta) välitetään sivulta | Esiversio. Isännässä ei ole esteettömyyttä, verkkonäkymää, tulostusta, tiedostovalintaikkunoita eikä Windows Formsia. Kokeiltu Chromiumissa ja Safarissa macOS:ssä sekä Safarissa iPhonessa (ensimmäinen kuva noin 12 sekunnin kuluttua Mono AOT:lla ja Brotlilla). Tarvitsee `wasm-tools`-työkuorman sekä selaimen, jossa on WebGPU ja WebAssemblyn exnref (Chrome 137 tai uudempi). Ei kokeiltu: Firefoxia, oikeaa Android-puhelinta eikä Linux-työpöytää, jossa on GPU. Selaimessa ei ole järjestelmäfontteja, joten kiinan-, japanin- tai koreankielinen sovellus tarjoaa oman fonttinsa |
| Verkkosisältö | `WebBrowser`-ohjausobjekti järjestelmän verkkonäkymällä | Toimii macOS:ssä, iOS:ssä ja Androidissa; ei Linuxissa. Siinä ei ole `Document`-ominaisuutta, ja sen sivu on kaiken muun WPF:n ikkunaan piirtämän päällä |
| WebView2 | WebView2-rajapinta Microsoftin nimiavaruuksissa, nimellä `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms), järjestelmän verkkonäkymän päällä. Se on osajoukko Microsoftin rajapinnasta (37 ytimen 127 tyypistä), joten koodi kääntyy muuttumattomana vain, kun se käyttää tätä osajoukkoa. WPF:n ja Windows Formsin `WebBrowser` toimivat sen päällä | Versiosta preview.199 alkaen: macOS, iOS-simulaattori, Android-emulaattori ja Windows (x64 ja ARM64), evästeet, isäntäobjektit, käyttöoikeudet, lataukset ja uudet ikkunat. Windowsissa WPF-esimerkki läpäisi 40 tarkistusta 42:sta; kaksi epäonnistunutta koskevat latauksia, jotka ovat mukana mutta joita ei ole tarkistettu kokonaan. Windows Forms -ohjausobjektia ei kokeiltu Windowsissa. Linuxille ja selaimelle ei ole taustatoteutusta |
| Leikepöytä sekä vetäminen ja pudottaminen | Teksti, HTML, RTF, kuvat, tiedostot ja omat muodot vaihdettuina muiden ohjelmien kanssa, WPF:lle ja Windows Formsille | Versiosta 12.0.0-preview.225 alkaen, Windowsissa, macOS:ssä ja Linuxissa. Vetäminen muista ohjelmista ja muihin ohjelmiin ei toimi puhelimissa eikä selaimessa. [OpenAvalonin muistiinpanot](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) luettelevat rajoitukset. Kokeiltu Windowsissa WPF- ja Windows Forms -ohjelmalla: kuvan liittäminen Snipping Toolista ja tiedoston pudottaminen Resurssienhallinnasta. Muita muotoja, ohjelmasta ulos vetämistä, macOS:ää ja Linuxia ei kokeiltu |
| Tulostaminen WPF:ssä | CUPS macOS:ssä ja Linuxissa, järjestelmän tulostusnäkymä iOS:ssä ja Androidissa | Suoritettu näissä järjestelmissä. Windows Forms tulostaa vain Windowsissa |
| Esteettömyys | Alustakohtaiset sillat WPF:n automaatiovastineista natiiveihin esteettömyysrajapintoihin | Osittainen Windowsissa, macOS:ssä, iOS:ssä ja Androidissa, puuttuu Linuxissa ja selaimessa. Mikään näytönlukija ei ole vielä hyväksynyt sitä. Testaa tukemallasi avustavalla teknologialla |
| `WindowsFormsHost` | Windows Formsin isännöinti WPF:n sisällä | Toimii macOS:ssä ja Linuxissa (arm64). Windowsissa isännöity lomake näkyy; syötettä, kohdistusta ja koon muuttamista ei tarkistettu |

Ajantasaiset esimerkit ja niiden testatut kokoonpanot ovat [OpenAvalon-säilössä](https://github.com/lextudio/openavalon/tree/main/samples).

## Hae paketit {#get-the-packages}

[Käytä OpenAvalon-paketteja](use-openavalon.md) selittää pakettilähteen, SDK-version ja XAML-lähdekoodigeneraattorin.

## Ilmoita ongelmasta {#report-a-problem}

Avaa issue säilössä [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Liitä mukaan pakettiversio, käyttöjärjestelmä ja arkkitehtuuri sekä pieni ohjelma, joka toistaa ongelman.
