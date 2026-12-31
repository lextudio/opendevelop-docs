---
description: Luo, koosta ja suorita ensimmäinen C#-konsolisovelluksesi OpenDevelopissa ja avaa projekti, joka sinulla jo on.
---

# Ensimmäinen projektisi

Tällä sivulla luodaan konsolisovellus, koostetaan se ja suoritetaan se.

Sivu koskee asennettavaa versiota. [Verkkoversio](web.md) suorittaa harvempia projektityyppejä, ja sillä on [omat vaiheensa](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Avaa projekti, joka sinulla jo on](walkthroughs/open-existing-project.md), [Opi C#](walkthroughs/learn-csharp.md), [Ensimmäinen konsoliohjelmasi](walkthroughs/first-console-program.md), [Opi Visual Basicia](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Luo projekti {#create-the-project}

1. Valitse **Tiedosto > Uusi > Ratkaisu**. Uusi projekti -ikkuna avautuu. Mallien luettelon täyttyminen voi kestää hetken.
2. Kirjoita hakuruutuun `console`, valitse **Console App** ja sitten **Seuraava**. Mallit tulevat .NET SDK:sta, joten luettelossa ovat myös mallit, jotka olet asentanut komennolla `dotnet new install`.
3. Anna projektin nimeksi `HelloWorld` ja valitse sijainti. Ratkaisu saa saman nimen, ellet muuta sitä.
4. Pidä **Luo ratkaisulle kansio** valittuna ja valitse **Luo**.

OpenDevelop luo ratkaisutiedoston `HelloWorld.slnx` ja kansion projektille ja avaa ratkaisun. **Projektit**-paneeli näyttää sen sisällön, ja `Program.cs` avautuu editoriin. Jos se ei avaudu, kaksoisnapsauta sitä paneelissa; en ole kokeillut tätä vaihetta lopullisessa versiossa.

![Uusi ratkaisu Projektit-paneelissa ja Program.cs editorissa](../../manual/images/first-project.png)

Mallilla voi olla omia asetuksia, kuten kohdekehys. Ne ovat ikkunan toisessa vaiheessa nimen vieressä. [Projektityypit ja kielet](templates.md) kuvaa molemmat vaiheet.

## Koosta ja suorita {#build-and-run}

1. Valitse **Koosta > Koosta ratkaisu** tai paina Ctrl+Vaihto+B (macOS:ssä Cmd+Vaihto+B). **Tuloste**-paneeli näyttää, mitä koonti tekee. Jos koonti löytää koodista virheitä, **Virheluettelo**-paneeli luettelee ne; siirry virheeseen kaksoisnapsauttamalla sitä.
2. Valitse **Virheenkorjaus > Suorita ilman virheenkorjausta** tai paina Ctrl+F5 (macOS:ssä Alt+F5). Ohjelma käynnistyy.
3. Jos haluat suorittaa sen virheenkorjaimessa, paina F5. Sivu [Virheenkorjaus](debugging.md) näyttää, mitä siinä voi tehdä.

## Avaa projekti, joka sinulla jo on {#open-a-project-you-already-have}

Valitse **Tiedosto > Avaa > Projekti/ratkaisu** ja sitten ratkaisu- tai projektitiedosto. Projektien on oltava [SDK-tyylisiä](projects.md#sdk-style); muunna vanhemmat projektit ensin.

Jos kansio on OpenDevelopille uusi, se kysyy ensin, luotatko kansioon. Projektin koonti, suunnittelijan avaaminen tai analysaattorin suoritus voi suorittaa kansiossa olevaa koodia, joten valitse **Luota kansioon** vain, jos tiedät, mistä kansio on peräisin. Muussa tapauksessa valitse **Rajoitettu tila**: voit lukea ja muokata tiedostoja perusväreillä, mutta et koostaa, suorittaa, testata etkä tehdä virheenkorjausta.

**Työkalut > Työtilan luottamus** näyttää kansiot, joihin luotat. Siellä voit luottaa avoimeen kansioon tai perua luottamuksen.

OpenDevelopissa luomasi ratkaisu on luotettu: loin konsoliprojektin ja koostin sen heti.

## Lisää ratkaisuun {#add-to-the-solution}

- Uusi tiedosto tai kansio: napsauta projektia **Projektit**-paneelissa hiiren kakkospainikkeella ja käytä sen **Lisää**-valikkoa.
- Toinen projekti: napsauta ratkaisua hiiren kakkospainikkeella ja valitse **Lisää**.
- NuGet-paketti: valitse **Projekti > Hallitse paketteja**.

Jos ratkaisussa on useita projekteja, jotka voi suorittaa, valitse käynnistettävä projekti **Projektit**-paneelissa ja valitse **Projekti > Aseta käynnistysprojektiksi**.
