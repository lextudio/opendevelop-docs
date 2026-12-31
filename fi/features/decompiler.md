---
title: 'Ilmainen .NET-takaisinkääntäjä ja -virheenkorjain Windowsille, macOS:lle ja Linuxille'
description: Avaa DLL tai NuGet-paketti vain luku -muotoisena C#-projektina, liiku sen tyypeissä ja tee takaisinkäännetylle koodille virheenkorjaus keskeytyskohtineen. Ilmainen ja avoimen lähdekoodin.
---

# Takaisinkäännä .NET-kirjasto ja tee sille virheenkorjaus

Avaa käännetty kirjasto OpenDevelopissa, niin siitä tulee vain luku -muotoinen C#-projekti omiesi viereen. Luet sitä samalla editorilla, etsit siitä samoilla komennoilla ja pysähdyt siinä samalla virheenkorjaimella. Takaisinkääntäjänä on [ILSpyn](https://github.com/icsharpcode/ILSpy) moottori.

![Ohjelma on pysähtynyt keskeytyskohtaan Newtonsoft.Jsonin takaisinkäännetyssä koodissa, tyypit vasemmalla ja muuttujat alla](../../features/images/decompiled-debugging.jpg)

Tämä sivu koskee versiota 6.0.0 ja uudempia.

## Avaa DLL projektina {#open}

Valitse **Tiedosto > Avaa > Kokoonpano...** ja valitse `.dll`, `.exe` tai NuGet-paketti. Et tarvitse ratkaisua, eikä mitään tarvitse viedä tai määrittää. Kokoonpano ilmestyy **Projektit**-paneeliin.

Näet siellä sen nimiavaruudet, tyypit ja jäsenet sekä kunkin tyypin kantatyypit ja johdetut tyypit. Avaa tyypin koodi kaksoisnapsauttamalla sitä.

[Lue kokoonpanoa ilman sen lähdekoodia](../manual/assemblies.md) sisältää vaiheet.

## Tee virheenkorjaus koodille, jonka lähdekoodia sinulla ei ole {#debug}

Kun ohjelmasi pysähtyy, avaa kirjaston kehys **Kutsupino**-ikkunassa. OpenDevelop takaisinkääntää kirjaston ja näyttää suoritettavan lauseen. Siitä eteenpäin se toimii kuten omassa koodissasi:

- Aseta keskeytyskohtia takaisinkäännettyyn tiedostoon. Ohjelma pysähtyy niihin taas, kun käynnistät sen seuraavan kerran.
- Askella lauseiden läpi.
- Tarkastele paikallisia muuttujia.

Jos virheenkorjain löytää kirjaston alkuperäiset symbolit ja lähdekoodin, se näyttää ne. [Tee virheenkorjaus koodille, jolla ei ole lähdekoodia](../manual/debugging.md#decompiled-code) kertoo, miten, ja mitä tehdä, kun koodia ei avaudu.

## Käytä muutakin IDE:tä {#in-the-ide}

- **Siirry määritelmään** kirjaston tyypissä avaa sen koodin.
- **Etsi viittaukset** vie omasta koodistasi avattuun kokoonpanoon ja takaisin.
- **Analysoi** näyttää, missä tyyppiä tai jäsentä käytetään.
- **Näytä IL** avaa IL-koodin, myös C#-lauseet käskyjen välissä.
- **Tallenna C#-projektina...** kirjoittaa koodin kansioon.

Mukana ovat myös takaisinkääntäjän haku, metatietotaulukot, resurssit ja kahden kokoonpanon vertailu. Jos tunnet ILSpyn, katso [Käytä OpenDevelopia ILSpyn korvaajana](../manual/ilspy.md).

## Hyvä tietää {#good-to-know}

- Koodi muodostetaan käännetystä tiedostosta. Se voi näyttää erilaiselta kuin alkuperäinen lähdekoodi, eikä tallennettu projekti välttämättä koostu ilman muutoksia.
- Suuren kirjaston virheenkorjaus kestää ensimmäisellä kerralla. .NETin ydinkirjastolla siihen kului tietokoneellani 20–25 sekuntia.
- .NET Framework -ohjelmia voi lukea, mutta niille ei voi tehdä virheenkorjausta.

Kokeilin tätä macOS:ssä ja Linuxissa enimmäkseen IDE:n automaation kautta, ja kehittäjät kokeilivat virheenkorjausta Windowsissa. Käyttöohjeen sivut kertovat, mitä ei kokeiltu.

Seuraavaksi: [asenna OpenDevelop](../manual/installation.md).
