<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Käännä ohjelma

Pidä ohjelman tekstit omassa tiedostossaan ja käännä ne Käännökset-välilehdellä.

Tämä on IDE:n opastus **Käännä ohjelma**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo ohjelma {#create}

Valitse Tiedosto > Uusi > Ratkaisu. Valitse ikkunassa "Console App", anna nimi ja luo ratkaisu.

## 2. Siirrä tekstit tiedostoon {#texts}

Napsauta projektia hiiren kakkospainikkeella, valitse Lisää > Uusi kohde ja luo tyhjä resurssitiedosto nimeltä Text.resx. Avaa se tekstinä ja lisää nämä rivit \</root>-rivin yläpuolelle:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Merkitse sitten tämä vaihe tehdyksi.

## 3. Lisää kieli {#language}

Luo toinen tyhjä resurssitiedosto nimeltä Text.fr.resx. Kirjaimet ennen .resx-päätettä kertovat kielen; fr on ranska.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Käännä {#translate}

Avaa Text.fr.resx ja valitse sen Käännökset-välilehti. Greeting näkyy tilassa "Kääntämättä". Valitse se, kirjoita käännös ja tallenna tiedosto:

```text
Bonjour, {0} !
```

Jos jätät aaltosulkeissa olevan osan pois, Käännökset-välilehti ilmoittaa ongelmasta.

Merkitse sitten tämä vaihe tehdyksi.

## 5. Käytä käännöstä {#run}

Korvaa tiedoston Program.cs (Program.vb) teksti näillä riveillä ja paina F5. Ohjelma tervehtii ranskaksi:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Ilman CurrentUICulture-riviä ohjelma noudattaa järjestelmän kieltä.

## 6. Jatka oppimista {#more}

Käännösprojekti näyttää monen tiedoston tekstit yhdessä luettelossa, pitää termit yhtenäisinä ja kirjaa, kuka tekstin on tarkistanut.

[Avaa käyttöohje](../../../manual/translation-projects.md)

## Lue lisää {#read-more}

- [Translate .resx files](../../../manual/translator.md)
