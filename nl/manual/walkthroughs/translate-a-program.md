<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Een programma vertalen

Bewaar de teksten van een programma in een eigen bestand en vertaal ze in de Vertaler.

Dit is de rondleiding **Een programma vertalen** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een programma maken {#create}

Kies "Bestand > Nieuw > Oplossing". Kies in het venster "Console App", voer een naam in en maak de oplossing.

## 2. De teksten in een bestand zetten {#texts}

Klik met de rechtermuisknop op het project, kies "Toevoegen > Nieuw item" en maak een leeg hulpbronbestand met de naam Text.resx. Open het als tekst en voeg deze regels toe boven \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Markeer deze stap daarna als voltooid.

## 3. Een taal toevoegen {#language}

Maak een tweede leeg hulpbronbestand met de naam Text.fr.resx. De letters voor .resx geven de taal aan; fr is Frans.

Markeer deze stap daarna als voltooid.

## 4. Vertalen {#translate}

Open Text.fr.resx en kies daarin het tabblad "Vertaler". Greeting staat in de lijst als "Niet vertaald". Selecteer deze tekst, schrijf de vertaling en sla het bestand op:

```text
Bonjour, {0} !
```

Als u het deel tussen accolades weglaat, meldt de Vertaler een probleem.

Markeer deze stap daarna als voltooid.

## 5. De vertaling gebruiken {#run}

Vervang de tekst van Program.cs (Program.vb) door deze regels en druk op F5. Het programma groet in het Frans:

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

Zonder de regel met CurrentUICulture volgt een programma de taal van het systeem.

## 6. Verder leren {#more}

Een vertaalproject toont de teksten van veel bestanden in één lijst, houdt termen gelijk en legt vast wie een tekst heeft gecontroleerd.

[Handleiding openen](../../../manual/translation-projects.md)

## Meer lezen {#read-more}

- [Translate .resx files](../../../manual/translator.md)
