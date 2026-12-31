# Textmallar (T4)

En T4-mall är en fil med tillägget `.tt` som skriver en annan fil: en klass, en lista med konstanter, en textfil. Tillägget **Text Templating** kör sådana mallar i OpenDevelop. Kör alla mallar i lösningen med **Verktyg > Bearbeta T4-mallar...**

Dessa steg provades på macOS (Apple silicon) med ett Console App-projekt i en testversion av 6.0.0. Jag har inte provat 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Generera kod med en mall](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Konfigurera en mall {#set-up-a-template}

Kommandot kör bara mallar vars projektobjekt namnger en generator. För att få en sådan mall högerklickar du på projektet i panelen **Projekt**, väljer **Lägg till > Nytt objekt** och markerar **Text Template (.tt)**. OpenDevelop skriver då in generatorn i projektfilen. Enligt programkoden gör **Lägg till > Ny fil** det inte. Jag har inte provat någotdera.

Jag skrev raderna själv, så som Visual Studio skriver dem:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Utan elementet `Generator` hoppar kommandot över mallen, och panelen **Utdata** säger att den inte har något anpassat verktyg. Generatorerna är `TextTemplatingFileGenerator`, som kör mallen, och `TextTemplatingFilePreprocessor`, som skriver en klass (se nedan).

I testet listades inte `.tt`- och `.ttinclude`-filerna i panelen Projekt, så öppna dem med **Arkiv > Öppna**.

Från 6.0.1 pekar `$(TargetDir)` och `$(TargetPath)` i en mall på projektets byggutdata.

## Kör en mall {#run-a-template}

Mallen `Hello.tt` var:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Jag byggde projektet en gång och valde sedan **Verktyg > Bearbeta T4-mallar...** Filen `Hello.txt` dök upp bredvid mallen med raderna `Line 1`, `Line 2` och `Line 3`. Loggtexten som OpenDevelop skriver till sin konsol hade inget fel. Utdatafilen börjar med en byteordningsmarkering.

Anteckningar från testet:

- Utdatafilen får tillägget från direktivet `output`. En mall utan det direktivet skrev en `.cs`-fil, C#-projektets tillägg för kodfiler.
- När mallen skrev en `.cs`-fil lade OpenDevelop till den i projektfilen som ett `Compile`-objekt med `DependentUpon` satt till mallen och `AutoGen` satt till `True`, och filen visades i panelen Projekt.
- En `.ttinclude`-fil lästes med `<#@ include file="Common.ttinclude" #>`, och ett klassfunktionsblock (`<#+ ... #>`) i den fungerade: ett värde från inkluderingsfilen dök upp i utdatan.
- Texten `$(ProjectName)` i mallens brödtext skrevs ut som den är. Enligt programkoden ersätts platshållarna för projekt och lösning, till exempel `$(ProjectDir)`, i sökvägar i direktiv; jag har bara provat textfallet.

## Spara en mall {#saving-a-template}

Jag öppnade `Hello.tt`, ändrade `v1` till `v2` och sparade filen. `Hello.txt` innehöll då `v2` utan att jag körde kommandot igen.

## Skapa en klass som körs vid körning {#generate-a-class-that-runs-at-run-time}

Med generatorn `TextTemplatingFilePreprocessor` är utdatan inte texten utan en C#-klass. För en mall `Pre.tt` skrev den `Pre.cs` med namnrymden `T4Demo` och en klass `Pre`, med en metod `TransformText()` och en basklass `PreBase`. Jag kompilerade inget program som anropar den.

## Fel i en mall {#errors-in-a-template}

En mall med ett syntaxfel (`<# int x = ; #>` på rad 2) skriver ingen utdatafil. När mallen sparades lades en post i **Fellistan**: ”Invalid expression term ';'”, med filen `Broken.tt`, rad 2 och kolumn 10. Kategorin **Anpassat verktyg** i panelen **Utdata** hade samma meddelande, efter raden ”Custom tool 'TextTemplatingFileGenerator' failed for” och mallens sökväg.

När felet fanns i en inkluderad fil (`<#@ include file="Common.ttinclude" #>`) namngav posten `Common.ttinclude` och raden i den filen. När jag hade rättat felet och sparat mallen igen försvann posten och utdatafilen skrevs.

## Inte provat {#not-tried}

- Windows och Linux.
- Mallen **Text Template (.tt)** i fönstret Nytt objekt, och högerklickskommandona för en mall i panelen Projekt.
- Mallar i Visual Basic, och direktiven `assembly` och `parameter`.
- En mall i ett annat projekt än en Console App.
