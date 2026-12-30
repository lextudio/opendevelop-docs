<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Code genereren met een sjabloon

Laat een T4-sjabloon code schrijven die met de hand veel saai werk zou zijn.

Dit is de rondleiding **Code genereren met een sjabloon** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een programma maken {#create}

Kies "Bestand > Nieuw > Oplossing". Kies in het venster "Console App", voer een naam in en maak de oplossing.

## 2. Het sjabloon schrijven {#template}

Klik in het venster "Projecten" met de rechtermuisknop op het project en kies "Toevoegen > Nieuw item". Kies "Text Template (.tt)", noem het Planets.tt en vervang de tekst van het bestand door deze regels:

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

Tekst tussen \<# en #> is C#-code die wordt uitgevoerd. Al het andere komt in het resultaat.

Sla het bestand op en markeer deze stap daarna als voltooid.

## 3. Het sjabloon uitvoeren {#process}

De opdracht voert alle sjablonen van de oplossing uit en schrijft Planets.cs naast Planets.tt. Als u het sjabloon opslaat, gebeurt hetzelfde.

Knop in de IDE: **T4-sjablonen verwerken**

## 4. De gegenereerde code gebruiken {#use}

Vervang de tekst van Program.cs door deze regel en druk op F5. Het programma toont Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Voeg een planeet toe aan het sjabloon en sla het op: de klasse bevat de planeet dan ook. Wijzig Planets.cs nooit met de hand.

## Meer lezen {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
