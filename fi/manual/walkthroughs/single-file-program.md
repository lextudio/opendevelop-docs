<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# C# yhdessä tiedostossa

Kirjoita ohjelma, jolla ei ole projektia, suorita se ja etsi siitä virheitä.

Tämä on IDE:n opastus **C# yhdessä tiedostossa**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo tiedosto {#create}

Valitse "C# File-Based App" ja tallenna tiedosto nimellä hello.cs tyhjään kansioon.

Painike IDE:ssä: **Uusi tiedosto**

## 2. Kirjoita ohjelma {#write}

Korvaa tiedoston teksti näillä riveillä ja tallenna se:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Suorita se {#run}

Napsauta editorissa hiiren kakkospainikkeella ja valitse "Suorita tiedostopohjainen sovellus", tai käytä tätä painiketta. Tuloste näkyy Terminaali-paneelissa.

Painike IDE:ssä: **Suorita tiedostopohjainen sovellus**

## 4. Pysähdy keskeytyskohtaan {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia Console.WriteLine-rivin vasemmalla puolella ja käynnistä sitten virheenkorjain tällä painikkeella. Kun ohjelma pysähtyy, katso i- ja name-muuttujia Paikalliset muuttujat -paneelista (Näytä > Virheenkorjaus > Paikalliset muuttujat). F10 siirtyy seuraavalle riville, F5 jatkaa.

Painike IDE:ssä: **Suorita tiedostopohjainen sovellus virheenkorjaimessa**

## 5. Anna sille argumentti {#arguments}

Valitse Virheenkorjaus > Tiedostopohjaisen sovelluksen käynnistysasetukset. Aseta avautuvassa tiedostossa argumentit, tallenna se ja suorita ohjelma uudelleen:

```json
"commandLineArgs": "Ada"
```

## 6. Käytä NuGet-pakettia {#package}

Lisää nämä kaksi riviä tiedoston hello.cs alkuun:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Lisää tämä rivi loppuun ja suorita ohjelma uudelleen:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Muuta se projektiksi {#convert}

Kun ohjelma kasvaa yhtä tiedostoa suuremmaksi, tämä painike kirjoittaa projektin sen viereen omaan kansioonsa. Tiedostosi pysyy ennallaan.

Painike IDE:ssä: **Muunna tiedostopohjainen sovellus projektiksi**

## Lue lisää {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projektit ja ratkaisut](../projects.md#file-based-apps)
