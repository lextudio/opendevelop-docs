---
title: 'Suorita yksittäinen C#-tiedosto ja tee sille virheenkorjaus ilman projektia'
description: Avaa yksi .cs-tiedosto, paina F5, ja se suoritetaan keskeytyskohtineen. Projektia ei tarvita. Mukana ovat C# Interactive- ja F# Interactive -ikkunat Windowsissa, macOS:ssä ja Linuxissa.
---

# C#-tiedostot ilman projektia

Pieneen työkaluun tai pikaiseen testiin et tarvitse ratkaisua etkä projektia. Avaa yksi `.cs`-tiedosto OpenDevelopissa ja paina F5. Ohjelma käynnistyy ja pysähtyy keskeytyskohtiisi.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Tämä sivu koskee versiota 6.0.0 ja uudempia.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [C# yhdessä tiedostossa](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Suorita tiedosto ja tee sille virheenkorjaus {#run}

Avaa tiedoston kansio ja sitten tiedosto.

| Mitä haluat tehdä | Paina |
|---|---|
| Tee tiedostolle virheenkorjaus keskeytyskohtineen ja muuttujineen | F5 |
| Suorita se **Terminaali**-paneelissa | Ctrl+F5 (macOS:ssä Alt+F5) |

Tiedosto tarvitsee ylimmän tason lauseita tai staattisen `Main`-metodin, eikä sen kansiossa tai ylemmissä kansioissa saa olla C#-projektia. Se suoritetaan samalla tavalla kuin `dotnet run` suorittaa tiedoston, joten tarvitset .NET SDK 10:n tai uudemman.

### Anna sille argumentteja {#arguments}

Valitse **Virheenkorjaus > Tiedostopohjaisen sovelluksen käynnistysasetukset**. OpenDevelop kirjoittaa ohjelmasi viereen tiedoston, esimerkiksi `hello.run.json` tiedostolle `hello.cs`, ja avaa sen. Kirjoita argumentit kohtaan `commandLineArgs`. Sekä F5 että Ctrl+F5 käyttävät niitä, ja niin tekee myös `dotnet run`.

### Ilman kansiota {#no-folder}

Kun yhtään kansiota ei ole auki tai ratkaisu on auki, napsauta editorissa hiiren kakkospainikkeella ja valitse **Suorita tiedostopohjainen sovellus virheenkorjaimessa** tai **Suorita tiedostopohjainen sovellus**.

## Kokeile muutamaa riviä {#interactive}

**Näytä > C# Interactive** ja **Näytä > F# Interactive** avaavat ikkunan, joka suorittaa koodia sitä mukaa kuin kirjoitat sitä. Voit myös pysyä tiedostossasi: paina **Alt+Enter**, niin kohdistimen rivi suoritetaan ikkunassa. Paina uudelleen seuraavaa riviä varten.

```text
> var a = 20;
> a + 1
21
```

[C# Interactive ja F# Interactive](../manual/interactive.md) sisältää komennot.

## Kumpaa käyttää {#choose}

| Haluat | Käytä |
|---|---|
| Kokeilla lauseketta tai muutamaa riviä | C# Interactive tai F# Interactive |
| Kirjoittaa pienen ohjelman ja pysähtyä keskeytyskohtiin | Yksi `.cs`-tiedosto ja F5 |
| Työskennellä usean tiedoston, testien tai käyttöliittymän kanssa | [Projekti](../manual/first-project.md) |

Kun tiedosto kasvaa liian suureksi, valitse **Koosta > Muunna tiedostopohjainen sovellus projektiksi**. OpenDevelop kirjoittaa projektin tiedoston viereiseen kansioon ja säilyttää tiedoston.

## Hyvä tietää {#good-to-know}

- C# Interactive ei tunne projektiasi eikä sen paketteja.
- F#:lla on interaktiivinen ikkuna, mutta yksittäinen F#-tiedosto ei käynnisty F5:llä.
- Kokeilin yllä olevaa ohjelmaa keskeytyskohdalla ja argumentilla sekä molempia interaktiivisia ikkunoita macOS:ssä Apple-sirulla IDE:n automaation kautta. En kokeillut Windowsia enkä Linuxia.

Käyttöohjeen kohta [C#:n tiedostopohjaiset sovellukset](../manual/projects.md#file-based-apps) sisältää yksityiskohdat. Seuraavaksi: [asenna OpenDevelop](../manual/installation.md).
