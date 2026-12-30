<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Työskentele usean projektin kanssa

Siirrä koodia omaan kirjastoonsa ja käytä sitä ohjelmastasi.

Tämä on IDE:n opastus **Työskentele usean projektin kanssa**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo ohjelma {#create}

Valitse "Console App", anna nimi ja luo ratkaisu.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Lisää luokkakirjasto {#library}

Napsauta ratkaisua Projektit-paneelissa hiiren kakkospainikkeella ja valitse Lisää > Uusi projekti. Valitse "Class Library" ja anna sille nimi Greetings. Sen .NET-versio ei saa olla uudempi kuin ohjelman.

Merkitse sitten tämä vaihe tehdyksi.

## 3. Kirjoita siihen luokka {#class}

Avaa Greetings-projektin tiedosto Class1.cs (Class1.vb) ja korvaa sen teksti näillä riveillä:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public tekee siitä näkyvän muille projekteille.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Lisää viittaus {#reference}

Napsauta ohjelmasi projektia hiiren kakkospainikkeella ja valitse "Lisää viittaus". Valitse Projektit-välilehdellä Greetings-valintaruutu ja sitten "Lisää".

Merkitse sitten tämä vaihe tehdyksi.

## 5. Käytä kirjastoa {#use}

Korvaa tiedoston Program.cs (Program.vb) teksti näillä riveillä:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Merkitse sitten tämä vaihe tehdyksi.

## 6. Suorita ohjelma {#run}

Paina F5. OpenDevelop koostaa ensin Greetings-projektin, koska ohjelma viittaa siihen, ja käynnistää sitten ohjelman. Jos haluat käynnistää toisen projektin, napsauta sitä hiiren kakkospainikkeella ja valitse "Aseta käynnistysprojektiksi".

Painike IDE:ssä: **Aloita virheenkorjaus**

## Lue lisää {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projektit ja ratkaisut](../projects.md)
