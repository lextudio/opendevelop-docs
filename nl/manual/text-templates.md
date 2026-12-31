# Tekstsjablonen (T4)

Een T4-sjabloon is een bestand met de extensie `.tt` dat een ander bestand schrijft: een klasse, een lijst met constanten, een tekstbestand. De invoegtoepassing **Text Templating** voert zulke sjablonen uit in OpenDevelop. Voer alle sjablonen van de oplossing uit met **Extra > T4-sjablonen verwerken...**

Deze stappen zijn uitgeprobeerd op macOS (Apple silicon) met een Console App-project in een testversie van 6.0.0. Ik heb 5.9.8 niet uitgeprobeerd.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Code genereren met een sjabloon](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Een sjabloon instellen {#set-up-a-template}

De opdracht voert alleen sjablonen uit waarvan het projectitem een generator noemt. Klik met de rechtermuisknop op het project in het venster **Projecten**, kies **Toevoegen > Nieuw item** en selecteer **Text Template (.tt)** om zo’n sjabloon te krijgen. OpenDevelop schrijft de generator dan in het projectbestand. Volgens de programmacode doet **Toevoegen > Nieuw bestand** dat niet. Ik heb geen van beide uitgeprobeerd.

Ik heb de regels zelf geschreven, zoals Visual Studio ze schrijft:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Zonder het element `Generator` slaat de opdracht het sjabloon over, en het venster **Uitvoer** meldt dat het geen aangepast hulpprogramma heeft. De generators zijn `TextTemplatingFileGenerator`, die het sjabloon uitvoert, en `TextTemplatingFilePreprocessor`, die een klasse schrijft (zie hieronder).

In de test werden de bestanden `.tt` en `.ttinclude` niet in het venster Projecten vermeld, dus open ze met **Bestand > Openen**.

Vanaf 6.0.1 verwijzen `$(TargetDir)` en `$(TargetPath)` in een sjabloon naar de build-uitvoer van het project.

## Een sjabloon uitvoeren {#run-a-template}

Het sjabloon `Hello.tt` was:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Ik bouwde het project één keer en koos daarna **Extra > T4-sjablonen verwerken...** Het bestand `Hello.txt` verscheen naast het sjabloon met de regels `Line 1`, `Line 2` en `Line 3`. De logboektekst die OpenDevelop naar de console schrijft, bevatte geen fout. Het uitvoerbestand begint met een byte order mark.

Opmerkingen uit de test:

- Het uitvoerbestand krijgt de extensie van de instructie `output`. Een sjabloon zonder die instructie schreef een `.cs`-bestand, de extensie voor codebestanden van het C#-project.
- Toen het sjabloon een `.cs`-bestand schreef, voegde OpenDevelop het aan het projectbestand toe als `Compile`-item met `DependentUpon` het sjabloon en `AutoGen` ingesteld op `True`, en het bestand verscheen in het venster Projecten.
- Een `.ttinclude`-bestand werd gelezen met `<#@ include file="Common.ttinclude" #>`, en een klassefunctieblok (`<#+ ... #>`) daarin werkte: een waarde uit het include-bestand verscheen in de uitvoer.
- De tekst `$(ProjectName)` in de hoofdtekst van het sjabloon werd geschreven zoals hij is. Volgens de programmacode worden de tijdelijke aanduidingen voor project en oplossing zoals `$(ProjectDir)` vervangen in paden van instructies; ik heb alleen het geval met tekst uitgeprobeerd.

## Een sjabloon opslaan {#saving-a-template}

Ik opende `Hello.tt`, veranderde `v1` in `v2` en sloeg het bestand op. `Hello.txt` bevatte daarna `v2` zonder dat ik de opdracht opnieuw had uitgevoerd.

## Een klasse genereren die tijdens de uitvoering draait {#generate-a-class-that-runs-at-run-time}

Met de generator `TextTemplatingFilePreprocessor` is de uitvoer niet de tekst maar een C#-klasse. Voor een sjabloon `Pre.tt` schreef deze `Pre.cs` met de naamruimte `T4Demo` en een klasse `Pre`, met een methode `TransformText()` en een basisklasse `PreBase`. Ik heb geen programma gecompileerd dat het aanroept.

## Fouten in een sjabloon {#errors-in-a-template}

Een sjabloon met een syntaxisfout (`<# int x = ; #>` op regel 2) schrijft geen uitvoerbestand. Het opslaan van het sjabloon zette een vermelding in de **Foutenlijst**: "Invalid expression term ';'", met het bestand `Broken.tt`, regel 2 en kolom 10. De categorie **Aangepaste tool** van het venster **Uitvoer** had hetzelfde bericht, na de regel "Custom tool 'TextTemplatingFileGenerator' failed for" en het pad van het sjabloon.

Als de fout in een opgenomen bestand zat (`<#@ include file="Common.ttinclude" #>`), noemde de vermelding `Common.ttinclude` en de regel in dat bestand. Nadat ik de fout had hersteld en het sjabloon opnieuw had opgeslagen, verdween de vermelding en werd het uitvoerbestand geschreven.

## Niet uitgeprobeerd {#not-tried}

- Windows en Linux.
- Het sjabloon **Text Template (.tt)** van het venster Nieuw item en de rechtsklikopdrachten van het venster Projecten voor een sjabloon.
- Sjablonen in Visual Basic, en de instructies `assembly` en `parameter`.
- Een sjabloon in een ander project dan een Console App.
