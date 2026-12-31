# Käyttöliittymäkehys

OpenAvalon tuo tutun WPF-ohjelmointimallin työpöydälle, mobiiliin ja selaimeen. OpenDevelop itse käyttää OpenAvalonia suorittaakseen WPF-pohjaisen IDE:nsä Windowsissa, macOS:ssä ja Linuxissa. OpenAvalon-paketit ovat esiversiojulkaisuja; testaa sovelluksesi jokaisessa kohteessa ennen julkaisun suunnittelua.

[Tutustu OpenAvaloniin](/fi/openavalon/) nähdäksesi, mitä se tarjoaa kullakin alustalla.

## Aloita tästä {#start-here}

1. [Ensimmäinen OpenAvalon-ohjelmasi](first-program.md): luo pieni ohjelma ja suorita se järjestelmässäsi.
2. [WPF- tai Windows Forms -ohjelman siirtäminen](migrating.md): muuta olemassa oleva projekti vaihe vaiheelta.
3. [OpenAvalon](openavalon.md): mitä se tarjoaa, mukaan lukien XAML:n kääntäminen, mobiili- ja selainisännät, esteettömyys ja tulostaminen.
4. [Käytä OpenAvalon-paketteja](use-openavalon.md): lisää pakettilähde ja ota XAML-lähdekoodigeneraattori käyttöön.

## Mistä se koostuu {#what-it-is-made-of}

OpenAvalon suorittaa WPF- ja Windows Forms -ohjelmia Windowsissa, macOS:ssä ja Linuxissa sekä WPF-ohjelmia iOS:ssä, Androidissa ja selaimessa WebAssemblyssä. Ohjelma voi käyttää WPF:ää, Windows Formsia tai molempia. Niiden alla oleva grafiikkamoottori piirtää Metalilla, Vulkanilla tai Direct3D 12:lla ja selaimessa WebGPU:lla. Yleensä et valitse osia itse: `OpenAvalon.Sdk` tuo ne mukanaan.

LeXtudio ylläpitää OpenAvalonia, kuten OpenDevelopiakin. Sen oma koodi käyttää [MIT-lisenssiä](https://github.com/lextudio/openavalon/blob/main/LICENSE); [kolmannen osapuolen ilmoitukset](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) luettelevat sen sisältämät projektit ja niiden lisenssit.

## Mistä se on peräisin {#where-it-comes-from}

OpenAvalon kokoaa yhteen Wiesław Šoltésin kolmen avoimen lähdekoodin projektin koodin: LibreWPF:n, LibreWinFormsin ja ProGPU:n. Niiden lisenssi on MIT, ja olemme niistä kiitollisia. LeXtudio lisää oman suunnittelutyönsä ja korjauksensa, ottaa näistä projekteista uutta työtä, tarjoaa muutoksensa takaisin niihin ja julkaisee toisiinsa sopivat paketit.

## Vertailu Microsoftin WPF:ään ja Windows Formsiin {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Järjestelmät | Windows | Windows, macOS ja Linux |
| Tila | Tuettu tuote | Esiversio |
| Osa .NET SDK:ta | Kyllä | Ei, projektitiedosto nimeää `OpenAvalon.Sdk`-paketin |
| Tulostaminen ja esteettömyys | Kyllä | Vaihtelevat jakelun ja alustan mukaan; katso [OpenAvalon](openavalon.md) |

OpenDevelop toimii molempien kanssa. Harkitse uudessa projektissa aloittamista `OpenAvalon.Sdk`:lla, myös kun ohjelma on ensisijaisesti Windowsille: se toimii parhaiten OpenDevelopin kanssa. Projektimallit ovat mukana, suunnittelunäkymä toimii Windowsissa, macOS:ssä ja Linuxissa, ja ohjelma voi toimia muissa järjestelmissä myöhemmin. [Ensimmäinen OpenAvalon-ohjelmasi](first-program.md) näyttää, miten aloittaa.

Valitse Microsoftin versio, jos tarvitset tuetun tuotteen etkä esiversiota. Sitä käyttävän projektin suunnittelunäkymä on käytettävissä vain Windowsissa.

## Avun saaminen {#getting-help}

Kysymykset, ideat ja virheilmoitukset ovat kaikki tervetulleita [OpenDevelopin GitHub-issueina](https://github.com/lextudio/OpenDevelop/issues), koskivatpa ne IDE:tä tai OpenAvalonia. Liitä mukaan pakettiversio, käyttöjärjestelmä ja arkkitehtuuri sekä pieni ohjelma, joka toistaa ongelman.
