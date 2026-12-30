<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Katso koodia, jonka lähdettä sinulla ei ole

Lue, miten kirjasto toimii, ja askella siihen virheenkorjaimella.

Tämä on IDE:n opastus **Katso koodia, jonka lähdettä sinulla ei ole**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo ohjelma {#create}

Luo konsoliohjelma ja korvaa tiedoston Program.cs (Program.vb) teksti näillä riveillä:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Avaa kirjaston koodi {#open}

Pidä Ctrl painettuna ja napsauta sanaa Join. OpenDevelop muuntaa .NETin käännetyn kirjaston takaisin C#:ksi ja avaa metodin. Välilehdellä on lukko: voit lukea tätä koodia mutta et muuttaa sitä. Kirjasto on suuri, joten ensimmäinen kerta kestää hetken.

Merkitse sitten tämä vaihe tehdyksi.

## 3. Katsele kirjastoa {#browse}

Projektit-paneeli näyttää kirjaston vain luku -muotoisena projektina nimitiloineen ja tyyppeineen. "Siirry määritelmään" ja "Etsi viittaukset" toimivat siinä kuten omassa koodissasi. Napsauta metodia hiiren kakkospainikkeella ja valitse "Näytä IL" nähdäksesi, mitä tietokone suorittaa.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Salli askeltaminen kirjastoihin {#justmycode}

Avaa Työkalut > Asetukset > Virheenkorjaus ja poista käytöstä "Käytä askelluksessa Just My Code -ominaisuutta". Se pitää virheenkorjaimen omassa koodissasi, joten ota se jälkeenpäin taas käyttöön.

Merkitse sitten tämä vaihe tehdyksi.

## 5. Askella kirjastoon {#step}

Aseta keskeytyskohta napsauttamalla marginaalia Join-rivin vasemmalla puolella ja paina F5. Kun ohjelma pysähtyy, F11 menee kirjastoon ja Vaihto+F11 palaa sieltä. Ensimmäinen siirtyminen kirjastoon voi kestää minuutin tai kauemmin.

## 6. Avaa mikä tahansa .NET-tiedosto {#assembly}

Valitse .dll, .exe tai NuGet-paketti. Ratkaisua ei tarvita. Pikavalikon "Tallenna C#-projektina" kirjoittaa kaiken koodin kansioon.

Painike IDE:ssä: **Avaa kokoonpano**

## Lue lisää {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Virheenkorjaus](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
