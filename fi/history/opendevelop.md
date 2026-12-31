# OpenDevelop, vuodesta 2026

## Uusi alku {#the-restart}

LeXtudio haarautti SharpDevelopin 3. heinäkuuta 2026. Lex Lin samana päivänä tekemä ensimmäinen commit siirsi ensimmäiset projektit .NET 11:een ja alkoi poistaa Windows Formsia. Haarassa on koko git-historia, joten SharpDevelop-tiimin työ näkyy siinä yhä.

Myös versionumerot jatkuvat: OpenDevelopin ensimmäinen julkaisu oli 5.2, SharpDevelop 5.1:n jälkeen.

OpenDevelop jatkaa SharpDevelopia, ei MonoDevelopia. MonoDevelopin linja jatkuu erikseen dotdevelop-projektissa; katso [MonoDevelop, erillinen linja](sharpdevelop.md#monodevelop-a-separate-line).

Vaikeudet tuon linjan hengissä pitämisessä alkoivat ennen vuoden 2026 uutta alkua. Microsoft lopetti julkisen MonoDevelop-säilönsä kehittämisen tammikuussa 2020, ja yhteisö jatkoi sitä nimellä dotdevelop. Myöhemmin, vuonna 2023, Microsoft ilmoitti Visual Studio for Macin lopettamisesta; tuki päättyi vuonna 2024 ([Microsoftin ilmoitus](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Nämä olivat erillisiä tapahtumia, mutta niiden jäljiltä tähän työkaluperheeseen luottaneiden kehittäjien tie eteenpäin kapeni. Lex Li työskenteli dotdevelopin parissa ennen kuin palasi SharpDevelopin koodikantaan. Sen [GTK-uudistus][gtk3] jäi kesken, ja riippuvuus Monosta vaikeutti myös MSBuildin päivittämistä. Virheenkorjain oli toinen rajoite: Microsoft rajasi vsdbg-lisenssinsä tiettyihin tuotteisiin, joten vuonna 2019 Li liitti Samsungin avoimen lähdekoodin netcoredbg:n MonoDevelopiin ([Lin oma kertomus](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [lisenssin selitys](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop ja Project Roma {#unodevelop-and-project-roma}

Kaksi LeXtudion aiempaa kokeilua käytti WPF:n sijasta [Uno Platformia](https://platform.uno). Kun ne aloitettiin, macOS:lle ja Linuxille ei ollut avoimen lähdekoodin WPF:ää:

- [Project Roma][roma] oli ILSpyhyn ja Uno Platformiin rakennettu kokoonpanoselain ja takaisinkääntäjä Windowsille ja macOS:lle. Se arkistoitiin 13. elokuuta 2026, ja OpenDevelop on merkitty sen seuraajaksi. Sen kuvake on nyt [OpenDecompilen](../tools/opendecompile.md) kuvake.
- [UnoDevelop][unodevelop] oli SharpDevelopin siirto Uno Platformille, aloitettu heinäkuussa 2026. Se käytti myös MIT-lisensoitua koodia MonoDevelopista (T4 ja NuGet-laajennukset) sekä XAML Studiosta. Se arkistoitiin 30. elokuuta 2026.

Wiesław Šoltés ilmoitti LibreWPF:stä 4. heinäkuuta 2026 ([ilmoitus][librewpf-announce]). Sen myötä SharpDevelopin WPF-käyttöliittymä saattoi säilyä, joten OpenDevelop siirsi SharpDevelopin LibreWPF:ään, ja muutaman viikon ajan kaksi projektia eteni rinnakkain. UnoDevelopin [synkronointikirjassa][unosync] on sääntö: ”Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop” (siirrä käyttöliittymästä riippumattomat palvelut ja sopimukset ensin OpenDevelopiin ja linkitä ne sitten takaisin UnoDevelopiin). Näin Microsoft.Testing.Platformilla yksikkötestejä etsivät ja suorittavat palvelut päätyivät OpenDevelopiin, ja muita käyttöliittymättömiä palveluja jaettiin samalla tavalla. Tuo työ jäi OpenDevelopiin, kun UnoDevelop päättyi.

## Siirtyminen usealle järjestelmälle {#becoming-cross-platform}

SharpDevelop oli Windows-ohjelma, koska WPF toimii vain siinä. OpenDevelop toimii macOS:ssä ja Linuxissa [LibreWPF:n](https://github.com/wieslawsoltes/LibreWPF) ja [LibreWinFormsin](https://github.com/wieslawsoltes/LibreWinForms) avulla; ne tuovat WPF:n ja Windows Formsin näihin järjestelmiin; katso [Käyttöliittymäkehys](../ui-framework/README.md).

LibreWPF ja LibreWinForms ovat Wiesław Šoltésin projekteja. LibreWPF säilyttää WPF:n hallitun osan, kuten asettelun, ohjausobjektit, sidonnan ja XAML:n, ja korvaa vain Windowsissa toimivan piirtämisen [ProGPU:lla][progpu], joka piirtää WebGPU:lla ([LibreWPF:n README][librewpf-arch]). Ensimmäisissä versioissa oli paljon vikoja, jotka IDE kohtaa heti. Heinäkuussa 2026 Lex Li raportoi muun muassa alivalikoista, jotka eivät avautuneet macOS:ssä ([#1][lw1]), puuttuvista kuvakkeista ([#12][lw12]), telakoituvista ikkunoista ([#26][lw26]) ja ikkunoiden kohdistuksesta ([#43][lw43]). LeXtudio korjasi tällaisia vikoja omassa haarassaan ja tarjosi korjauksia alkuperäisille projekteille; Wiesław Šoltés yhdisti esimerkiksi ProGPU:n viivan skaalauksen korjauksen 12. elokuuta 2026 ([#86][pg86]) ja LibreWPF:ään kiinan, japanin ja korean varafontit macOS:ssä 11. lokakuuta 2026 ([#262][lw262]). Elokuussa 2026 Lex Li aloitti [OpenAvalonin][openavalon] LeXtudiolla. Se sovittaa yhteen LibreWPF-, LibreWinForms- ja ProGPU-lähdekoodit ja julkaisee versioiltaan yhtenäisen OpenAvalon-pakettijoukon, jota OpenDevelop käyttää. OpenAvalonin haarassa tehdyt muutokset eivät ole osa alkuperäistä LibreWPF:ää.

Muut osat korvattiin työkaluilla, joita .NET-maailmassa käytetään nykyään:

- NRefactoryn tilalle Roslyn C#:n ja Visual Basicin ymmärtämiseen;
- vanhojen testisuorittimien tilalle Microsoft.Testing.Platform;
- vanhan virheenkorjaimen tilalle SharpDbg Debug Adapter Protocolin kautta;
- suunnittelijat, jotka toimivat omissa prosesseissaan, joten yhden vika ei pysäytä IDE:tä.

Myös MonoDevelop oli siirtynyt NRefactorysta Roslyniin sen jälkeen, kun Microsoft avasi Roslynin lähdekoodin (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, luku 16; kiinaksi).

[SharpDbg][sharpdbg] on Matt Parkerin kokonaan C#:lla kirjoittama avoimen lähdekoodin .NET-virheenkorjain Windowsille, macOS:lle ja Linuxille. Se aloitettiin joulukuussa 2025 hänen omaa SharpIDE-IDE:tään varten, ja se näyttää muuttujat `DebuggerDisplay`- ja `DebuggerTypeProxy`-määritteiden mukaan. OpenDevelop käyttää LeXtudion [haarautettua versiota](https://github.com/lextudio/sharpdbg), jossa on omia muutoksia. LeXtudion ensimmäinen muutos, joka käynnistää virheenkorjattavan ohjelman, yhdistettiin SharpDbg:hen 25. tammikuuta 2026 ([#6][sd6]); useita myöhempiä Matt Parker toteutti päähaaraan itse ([esimerkki][sd65]).

SharpIDE ja alkuperäinen SharpDbg ovat yhä erillisiä projekteja. LeXtudion SharpDbg-haara lisäsi OpenDevelopille ominaisuuksia, kuten mobiilivirheenkorjauksen sekä hallitun ja natiivin koodin yhdistetyn virheenkorjauksen. Niiden ylläpitäjät valitsevat omat painopisteensä; [alkuperäisellä säilöllä](https://github.com/MattParkerDev/sharpdbg) ja [haaralla](https://github.com/lextudio/sharpdbg) on erilliset historiat.

Takaisinkääntäjänä on ILSpyn moottori, ILSpy-tiimin työtä; tiimi sai alkunsa SharpDevelop-tiimin osana.

Jotkin osat tulivat MonoDevelopista, projektista, joka oli aikanaan saanut alkunsa SharpDevelopista. README mainitsee MonoDevelopin ja Visual Studio for Macin niiden projektien joukossa, joiden varaan OpenDevelop rakentuu ([README][readme]), ja [kolmansien osapuolten ilmoitukset][notices] nimeävät jokaisen paketin lisensseineen. Visual Studion editorin ohjelmointirajapinta, jonka Xamarin oli tuonut myös Visual Studio for Maciin (*.NET 传奇*, osa 1, luku 16), koostetaan Microsoftin MIT-lisensoiduista lähteistä; [tekninen muistio][editor-gap] luettelee, mitä vielä puuttuu. Telakoituvat ikkunat käyttävät Adolfo Marinuccin luomaa [AvalonDockia][avalondock] erikseen ylläpidettynä haarana.

## Laajempi avoin alusta {#a-broader-open-platform}

WPF-työympäristön säilyttäminen oli vasta alkua. OpenAvalon julkaisee nyt `OpenAvalon.Sdk`:n ja sitä vastaavat esiversiopaketit sekä lisää valinnaisen XAML-lähdegeneraattorin. Sen esimerkeissä on macOS ARM64:n Native AOT -sovellus. Projekti kirjaa sekä tulokset että AOT-osajoukon ulkopuolelle jäävät toiminnot ([OpenAvalonin README][openavalon]).

OpenDevelop käyttää uudelleen MonoDevelopin työtä, kuten T4-komponentteja, ja rakentuu Microsoftin avointen projektien varaan: Roslyn, Visual Studion editorin ohjelmointirajapinta ja [.NET-projektijärjestelmä CPS-sovitteilla](https://github.com/lextudio/cps-shims). Se liittää virheenkorjaimet Debug Adapter Protocolin avulla. Sen valinnainen [HTML-kielipalvelin](../manual/html-intellisense.md) on peräisin VS Code -perheestä ja asennetaan erikseen. Nämä ovat erillisiä projekteja, joilla on omat tekijänsä, versionsa ja lisenssinsä, eikä tämä tarkoita, että koko Visual Studio olisi avointa lähdekoodia. SharpDevelopin työympäristön kanssa ne antoivat projektille paljon laajemman pohjan kuin pelkkä vanhan IDE:n siirto ([kolmansien osapuolten ilmoitukset][notices]; [editorin ohjelmointirajapintaa koskeva työ][editor-gap]).

Työ on edennyt työpöytää pidemmälle. Joulukuussa 2026 dokumentoidun mukaan OpenDevelopista on [esiversio Chromium-selaimessa](../features/mobile-and-web.md), ja IDE:n iPad- ja Android-tablettiversiot ovat kehitteillä. Se on eri asia kuin työpöytä-IDE:n käyttäminen iOS- ja Android-sovellusten koostamiseen ja virheenkorjaukseen ([mobiilikehitys](../features/mobile.md)). Kehitys on tuonut myös C#:n ja XAML:n Hot Reload -toiminnon sekä [hallitun ja natiivin koodin yhdistetyn virheenkorjauksen](../manual/debugging.md#native-code); jälkimmäinen on dokumentoitu Windows x64:lle, ja se poistaa Hot Reloadin käytöstä kyseisessä tilassa. Hot Reload riippuu kohteesta ja kokoonpanosta; selaimen esiversio ei tue sitä. Tablettien ja selaimen versioilla on omat julkaisu- ja testausrajoituksensa, jotka on kirjattu linkitetyille sivuille.

Lex Li johtaa myös OpenAvalonin kehitystä, ylläpitää LibreWPF-haaraa ja koordinoi julkaisuja OpenDevelopin rinnalla. Siten IDE:tä ja sen käyttöliittymäpohjaa voi muuttaa yhdessä. Lille tämä on valinta avoimuuden puolesta: kehittäjien pitäisi voida tutkia, muokata ja ylläpitää kerroksia, joista heidän työkalunsa riippuvat. Lin mielestä se antaa OpenDevelopin ekosysteemille enemmän vapautta ja joustavuutta kuin Avalonian kaupalliseen ekosysteemiin tukeutuminen. Avalonia itse on MIT-lisensoitu, mutta sen ekosysteemiin kuuluu kaupallisia työkaluja; yksittäisillä tuotteilla on omat lisenssinsä. OpenDevelopin vastaus on koota avoin IDE, virheenkorjain ja käyttöliittymäpohja yhteen ja ottaa vastuu niiden jatkuvasta ylläpidosta.

Yhdistelmä täyttää .NET-ekosysteemin pitkäaikaisen aukon. Avoimen lähdekoodin osia oli ennen OpenDevelopia: Samsungin [netcoredbg](https://github.com/Samsung/netcoredbg) tarjosi .NET-virheenkorjaimen, ja projektit kuten MonoDevelop ja dotdevelop veivät IDE-linjaa eteenpäin. Mutta täydellisen, nykyaikaisen, usealla järjestelmällä toimivan .NET-IDE:n rakentaminen ja ylläpitäminen tutkittavissa olevalla virheenkorjaimella ja käyttöliittymäpohjalla pysyi vaikeana, ja Microsoftin virheenkorjain on, kuten edellä todettiin, vain tietyille tuotteille. SharpDbg ja OpenDevelop rakentuvat tuon aiemman työn varaan ja auttavat yhdessä täyttämään aukon: toinen antaa virheenkorjaimen, joka voi kehittyä itsenäisesti, toinen tuo sen IDE:hen editorin, projektijärjestelmän ja suunnittelijoiden rinnalle.

Myös netcoredbg:n kehitystahti alkoi huolestuttaa. Lex Lin arvion mukaan sen kehitys oli hidastunut; kun oletushaarojen historiat tarkistettiin loppuvuodesta 2026, uusin luetteloitu netcoredbg-commit oli päivätty 19. kesäkuuta, kun SharpDbg:n oli päivätty 15. joulukuuta ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Päivämäärät kuvaavat julkisia commiteja sillä hetkellä, eivät eron syitä, eivätkä ne tarkoita, että kumpikaan projekti olisi päättynyt. LeXtudion SharpDbg-haara jatkoi erillisenä tukeakseen OpenDevelopia.

Tuo avoimuus vastaa käytännön tarpeeseen. IDE:stä riippuvainen tiimi tarvitsee muutakin kuin tavan suorittaa sitä: kun alusta muuttuu tai vika estää työn, tiimi tarvitsee keinon ymmärtää ongelma ja pitää työkalu käyttökelpoisena. OpenDevelopin ja sen avoimen perustan avulla kehittäjät voivat tutkia koodia, ehdottaa korjausta tai ylläpitää omia muutoksiaan sovellettavien lisenssien mukaisesti. Työ vaatii yhä ihmisiä ja testaamista, eikä alkuperäisen projektin ylläpitäjän ole pakko hyväksyä jokaista panosta. Mutta mahdollisuus toimia on osa työkalun arvoa, ei lisäominaisuus.

Visual Studiolla, Riderilla ja C# Dev Kitillä on omat tuote-ehtonsa; C# Dev Kit on erillinen VS Coden avoimesta lähdekoodista ja Microsoftin C#-laajennuksesta ([C# Dev Kitin UKK](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop on olemassa, koska avoimesti ylläpidettävälle .NET-IDE:lle, jota tukevat avoin virheenkorjain ja käyttöliittymäpohja, on yhä tarvetta työpöytä-, mobiili- ja selainkehityksessä.

## Julkaisut {#releases}

| Versio | Päivämäärä | Tärkeimmät muutokset |
|---|---|---|
| 5.2 | 13. elokuuta 2026 | macOS ja Linux, Roslyn, uusi testausalusta, ILSpy-integraatio |
| 5.3 | 21. elokuuta 2026 | HTML, CSS, JavaScript ja TypeScript; suunnittelijat omissa prosesseissaan; Visual Studion editorin ohjelmointirajapinta |
| 5.4 | 28. elokuuta 2026 | SDK apuohjelmille; suunnittelijat MewUI:lle ja GTK 4:lle |
| 5.5 | 2. syyskuuta 2026 | Kokeelliset Windows-käännökset |
| 5.6 | 17. lokakuuta 2026 | Suunnittelijoiden parannuksia, parempi XAML-jäsennin WPF:lle |
| 5.7 | 30. lokakuuta 2026 | Sisäänrakennettu terminaali; Linux-paketit x64:lle ja ARM64:lle |
| 5.8 | 12. marraskuuta 2026 | Käynnistysprofiilit, Android- ja iOS-sovellusten virheenkorjaus, Laitehallinta, uusi NuGet-ikkuna |
| 5.9 | 15. marraskuuta 2026 | Toimii .NET 11:ssä; myöhemmät päivitykset lisäsivät Razorin, `.editorconfig`-tuen ja OpenMono-fontit |
| 6.0 | joulukuu 2026 | Uusi [laajennusrajapinta](../extensibility/README.md); SharpDevelopilta peritty apuohjelmarajapinta merkittiin vanhentuneeksi |

[Julkaisusivulla](https://github.com/lextudio/OpenDevelop/releases) ovat kaikkien julkaisujen tiedotteet.

6.0 muutti tapaa, jolla OpenDevelop käyttää ILSpytä: kokoonpano avautuu vain luku -projektina **Projektit**-paneeliin, ja takaisinkäännettyyn koodiin voi asettaa keskeytyskohtia (julkaisuehdokkaan [julkaisutiedote][rc10]). Tiedote luettelee myös rajoitukset. Toiminto tarvitsee .NET 11 -suoritusympäristön, ja .NET 10 -projekti tarvitsee asetuksista valitun .NET 10 SDK:n. Linuxissa ”ongelmia voi olla paljon”. Takaisinkäännetystä .NET Standard -kokoonpanosta tallennettu projekti voi vaatia käsin tehtäviä muutoksia ennen kuin se koostuu. **Projektit**-paneeli luettelee kokoonpanon nimiavaruudet, tyypit ja jäsenet ([Lue kokoonpanoa ilman sen lähdekoodia](../manual/assemblies.md)). README sanoo, että OpenDevelop ”ei ole vielä täydellinen korvaaja Visual Studiolle tai Riderille” ([README][readme]).

## Ihmiset ja työkalut {#people-and-tools}

Lex Li aloitti OpenDevelopin LeXtudiolla, mutta suurin osa siitä, minkä varassa se toimii, on muiden työtä: SharpDevelop-tiimin, MonoDevelopin ja Visual Studio for Macin kehittäjien, ILSpy-tiimin, Wiesław Šoltésin (LibreWPF, LibreWinForms ja ProGPU), Matt Parkerin (SharpDbg) ja Roslyn-tiimin. Jokaisella projektilla on oma lisenssinsä ja omat ylläpitäjänsä.

Työssä käytetään tekoälypohjaisia koodaustyökaluja. Anthropic tukee kehitystä Claude for Open Source -ohjelman kautta ([README][readme]), ja joissakin commiteissa Claude mainitaan toisena tekijänä, kuten ProGPU:n korjauksessa, joka sai AvalonDockin käännetyt automaattisesti piilotettavat välilehdet reagoimaan napsautuksiin ([commit][pg-claude]). Tällainen rivi osoittaa, että työkalu auttoi; se ei osoita, kuka kirjoitti kunkin rivin. Työkalut nopeuttavat vieraan koodin lukemista ja muutosten kokeilemista; ihmiset päättävät suunnasta sekä katselmoivat ja testaavat tuloksen.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
