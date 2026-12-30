<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Luo koodia mallilla

Anna T4-mallin kirjoittaa koodi, jonka kirjoittaminen käsin olisi työlästä.

Tämä on IDE:n opastus **Luo koodia mallilla**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo ohjelma {#create}

Valitse Tiedosto > Uusi > Ratkaisu. Valitse ikkunassa "Console App", anna nimi ja luo ratkaisu.

## 2. Kirjoita malli {#template}

Napsauta projektia Projektit-paneelissa hiiren kakkospainikkeella ja valitse Lisää > Uusi kohde. Valitse "Text Template (.tt)", anna sille nimi Planets.tt ja korvaa tiedoston teksti näillä riveillä:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

Merkkien \<# ja #> välinen teksti on C#-koodia, joka suoritetaan. Kaikki muu menee tulokseen.

Tallenna tiedosto ja merkitse sitten tämä vaihe tehdyksi.

## 3. Suorita malli {#process}

Komento suorittaa ratkaisun kaikki mallit ja kirjoittaa Planets.cs-tiedoston Planets.tt-tiedoston viereen. Mallin tallentaminen tekee saman.

Painike IDE:ssä: **Käsittele T4-mallit**

## 4. Käytä luotua koodia {#use}

Korvaa tiedoston Program.cs teksti tällä rivillä ja paina F5. Ohjelma tulostaa sanan Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Lisää malliin planeetta ja tallenna se, niin luokassakin on se. Älä koskaan muuta Planets.cs-tiedostoa käsin.

## Lue lisää {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
