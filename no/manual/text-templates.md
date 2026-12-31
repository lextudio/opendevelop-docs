# Tekstmaler (T4)

En T4-mal er en fil med filtypen `.tt` som skriver en annen fil: en klasse, en liste med konstanter, en tekstfil. Tillegget **Text Templating** kjører slike maler i OpenDevelop. Kjør alle malene i løsningen med **Verktøy > Behandle T4-maler**.

Disse trinnene ble prøvd på macOS (Apple silicon) med et Console App-prosjekt i en testversjon av 6.0.0. Jeg prøvde ikke 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Generer kode med en mal](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Sette opp en mal {#set-up-a-template}

Kommandoen kjører bare maler der prosjektelementet navngir en generator. For å få en slik mal høyreklikker du på prosjektet i panelet **Prosjekter**, velger **Legg til > Nytt element** og velger **Text Template (.tt)**. OpenDevelop skriver da generatoren inn i prosjektfilen. Ifølge programkoden gjør ikke **Legg til > Ny fil** det. Jeg har ikke prøvd noen av delene.

Jeg skrev linjene selv, slik Visual Studio skriver dem:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Uten elementet `Generator` hopper kommandoen over malen, og panelet **Utdata** sier at den ikke har noe egendefinert verktøy. Generatorene er `TextTemplatingFileGenerator`, som kjører malen, og `TextTemplatingFilePreprocessor`, som skriver en klasse (se nedenfor).

I testen var `.tt`- og `.ttinclude`-filene ikke listet opp i panelet Prosjekter, så åpne dem med **Fil > Åpne**.

Fra 6.0.1 peker `$(TargetDir)` og `$(TargetPath)` i en mal til byggeutdataene til prosjektet.

## Kjøre en mal {#run-a-template}

Malen `Hello.tt` var:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Jeg bygget prosjektet én gang og valgte deretter **Verktøy > Behandle T4-maler**. Filen `Hello.txt` dukket opp ved siden av malen med linjene `Line 1`, `Line 2` og `Line 3`. Loggteksten OpenDevelop skriver til konsollen sin, hadde ingen feil. Utdatafilen begynner med et byterekkefølgemerke.

Merknader fra testen:

- Utdatafilen får filtypen fra direktivet `output`. En mal uten det direktivet skrev en `.cs`-fil, filtypen for kodefiler i C#-prosjektet.
- Da malen skrev en `.cs`-fil, la OpenDevelop den til i prosjektfilen som et `Compile`-element med `DependentUpon` satt til malen og `AutoGen` satt til `True`, og filen viste seg i panelet Prosjekter.
- En `.ttinclude`-fil ble lest med `<#@ include file="Common.ttinclude" #>`, og en klassefunksjonsblokk (`<#+ ... #>`) i den virket: En verdi fra inkluderingsfilen dukket opp i utdataene.
- Teksten `$(ProjectName)` i selve innholdet i malen ble skrevet slik den står. Ifølge programkoden erstattes plassholdere for prosjekt og løsning, for eksempel `$(ProjectDir)`, i banene i direktiver; jeg prøvde bare tilfellet med tekst.

## Lagre en mal {#saving-a-template}

Jeg åpnet `Hello.tt`, endret `v1` til `v2` og lagret filen. `Hello.txt` inneholdt da `v2` uten at jeg kjørte kommandoen på nytt.

## Generere en klasse som kjører under kjøring {#generate-a-class-that-runs-at-run-time}

Med generatoren `TextTemplatingFilePreprocessor` er utdataene ikke teksten, men en C#-klasse. For en mal `Pre.tt` skrev den `Pre.cs` med navneområdet `T4Demo` og en klasse `Pre`, med en metode `TransformText()` og en basisklasse `PreBase`. Jeg kompilerte ikke et program som kaller den.

## Feil i en mal {#errors-in-a-template}

En mal med en syntaksfeil (`<# int x = ; #>` på linje 2) skriver ingen utdatafil. Lagring av malen la en oppføring inn i **Feilliste**: «Invalid expression term ';'», med filen `Broken.tt`, linje 2 og kolonne 10. Kategorien **Egendefinert verktøy** i panelet **Utdata** hadde den samme meldingen, etter linjen «Custom tool 'TextTemplatingFileGenerator' failed for» og banen til malen.

Når feilen var i en inkludert fil (`<#@ include file="Common.ttinclude" #>`), navnga oppføringen `Common.ttinclude` og linjen i den filen. Etter at jeg rettet feilen og lagret malen på nytt, forsvant oppføringen, og utdatafilen ble skrevet.

## Ikke prøvd {#not-tried}

- Windows og Linux.
- Malen **Text Template (.tt)** i vinduet for nytt element og høyreklikkommandoene i panelet Prosjekter for en mal.
- Maler i Visual Basic og direktivene `assembly` og `parameter`.
- En mal i et annet prosjekt enn en Console App.
