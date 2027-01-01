<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Suorita WPF- tai Windows Forms -ohjelma kaikissa järjestelmissä

Siirrä ohjelma Microsoftin WPF:stä tai Windows Formsista OpenAvaloniin. Monessa ohjelmassa riittää yksi rivi.

Tämä on IDE:n opastus **Suorita WPF- tai Windows Forms -ohjelma kaikissa järjestelmissä**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Valmistele ohjelma {#prepare}

Tee työstäsi commit, jotta voit palata takaisin. Projektin on oltava SDK-tyylinen ja sen kohteena .NET 10 tai .NET 11. Päivitä vanhempi ohjelma ensin Windowsissa ja tarkista, että se toimii yhä. Merkitse sitten tämä vaihe tehdyksi.

## 2. Muuta yksi rivi {#line}

Avaa ratkaisu. Napsauta projektia Projektit-paneelissa hiiren kakkospainikkeella ja valitse "Muokkaa projektitiedostoa". Korvaa ensimmäinen rivi tällä, älä muuta muuta ja tallenna tiedosto:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.245">
```

## 3. Koosta se {#build}

Paina Ctrl+Vaihto+B. Ensimmäinen koonti lataa OpenAvalonin. XAML ja koodi pysyvät ennallaan. Jos koonti ilmoittaa virheestä, etsi se viimeisen vaiheen oppaasta. Merkitse sitten tämä vaihe tehdyksi.

## 4. Katso ulkoasua {#design}

Avaa ikkuna tai lomake. Suunnittelunäkymä näyttää sen myös macOS:ssä ja Linuxissa. Merkitse sitten tämä vaihe tehdyksi.

## 5. Suorita ohjelma {#run}

Paina F5 ja kokeile jokaista ikkunaa. Jos voit, kokeile ohjelmaa myös toisessa järjestelmässä.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 6. Jatka tästä {#more}

Opas luettelee, mikä vaatii enemmän työtä, kuten suorat Windows-kutsut ja muiden yritysten ohjausobjektit.

[Avaa opas](../../ui-framework/migrating.md)

## Lue lisää {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
