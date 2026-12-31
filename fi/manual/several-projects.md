# Useita projekteja yhdessä ratkaisussa

Oikea ohjelma on usein enemmän kuin yksi projekti: sovellus ja sen käyttämä luokkakirjasto. Tämä sivu koostaa juuri sellaisen ja suorittaa sen. **Projektit**-paneelin muista komennoista katso [Projektit ja ratkaisut](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Työskentele usean projektin kanssa](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Aloita sovelluksesta {#start-with-the-app}

Luo **Console App** nimeltä `App` kuten sivulla [Ensimmäinen projektisi](first-project.md). Sen ratkaisu on `App.slnx`.

## Lisää luokkakirjasto {#add-a-class-library}

Napsauta ratkaisua **Projektit**-paneelissa hiiren kakkospainikkeella ja valitse **Lisää > Uusi projekti...** lisätäksesi toisen projektin, esimerkiksi **Class Library** -projektin nimeltä `Lib`. **Lisää > Olemassa oleva projekti...** lisää projektin, joka on jo levyllä. Tätä sivua varten kirjasto tehtiin IDE:n ulkopuolella ja lisättiin tiedostoon `App.slnx`; **Uusi projekti** -vaihetta ei suoritettu.

Lisää kirjastoon luokka:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Kirjaston on kohdistuttava samaan .NET-versioon kuin sovellus tai vanhempaan. Jos se kohdistuu uudempaan, koonti pysähtyy virheeseen `NU1201: Project Lib is not compatible with net10.0`. Muuta kirjaston projektitiedoston `TargetFramework` sovelluksen versioon. Konsolisovelluksen malli tarjoaa .NET 10:tä, jos sen suoritusympäristö on asennettu, ja Class Library -malli voi tarjota .NET 11:tä, joten tarkista se.

## Lisää viittaus {#add-the-reference}

1. Napsauta projektia `App` hiiren kakkospainikkeella ja valitse **Lisää viittaus** tai valitse se ja valitse **Projekti > Lisää viittaus**.
2. Ikkunassa **Add Reference - App** välilehti **Projektit** luettelee ratkaisun muut projektit. Valitse `Lib`-projektin valintaruutu.
3. Valitse **Lisää**.

Tiedostossa `App.csproj` on nyt rivi `<ProjectReference Include="../Lib/Lib.csproj" />`. **Selaa**-välilehti lisää sen sijaan kokoonpanon levyltä. Jos ratkaisussa ei ole muita projekteja, **Projektit**-välilehti kertoo sen.

## Käytä sitä ja suorita {#use-it-and-run}

Korvaa tiedoston `Program.cs` koodi:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Valitse **Koosta > Koosta ratkaisu**. Koonti tekee ensin `Lib`-projektin ja sitten `App`-projektin, koska `App` viittaa siihen. Suorita `App` komennolla **Virheenkorjaus > Suorita ilman virheenkorjausta**. Ohjelma tulostaa `Hello, OpenDevelop!`.

## Mikä projekti käynnistyy {#which-project-starts}

Suorita- ja virheenkorjauskomennot käynnistävät käynnistysprojektin, tässä `App`. Kirjasto ei voi käynnistyä. Käynnistysprojektin vaihtamisesta tai usean ohjelman käynnistämisestä yhdessä katso [Käynnistysprojekti](projects.md#the-startup-project).
