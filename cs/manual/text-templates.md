# Textové šablony (T4)

Šablona T4 je soubor s příponou `.tt`, který zapisuje jiný soubor: třídu, seznam konstant, textový soubor. Takové šablony v OpenDevelopu spouští doplněk **Text Templating**. Všechny šablony řešení spustíte pomocí **Nástroje > Zpracovat šablony T4...**

Tyto kroky byly vyzkoušeny v macOS (čip Apple) s projektem Console App v testovací verzi 6.0.0. Verzi 5.9.8 jsem nezkoušel.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Generujte kód pomocí šablony](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Nastavení šablony {#set-up-a-template}

Příkaz spouští jen šablony, jejichž položka projektu jmenuje generátor. Takovou šablonu získáte tak, že kliknete pravým tlačítkem na projekt v panelu **Projekty**, zvolíte **Přidat > Nová položka** a vyberete **Text Template (.tt)**. OpenDevelop pak zapíše generátor do souboru projektu. Podle kódu programu to **Přidat > Nový soubor** nedělá. Nezkoušel jsem ani jedno.

Řádky jsem napsal sám, jak je zapisuje Visual Studio:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Bez elementu `Generator` příkaz šablonu přeskočí a panel **Výstup** uvede, že šablona nemá vlastní nástroj. Generátory jsou `TextTemplatingFileGenerator`, který šablonu spustí, a `TextTemplatingFilePreprocessor`, který zapíše třídu (viz níže).

V testu soubory `.tt` a `.ttinclude` v panelu Projekty uvedeny nebyly, proto je otevřete pomocí **Soubor > Otevřít**.

Od verze 6.0.1 ukazují `$(TargetDir)` a `$(TargetPath)` v šabloně na výstup sestavení projektu.

## Spuštění šablony {#run-a-template}

Šablona `Hello.tt` byla:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Projekt jsem jednou sestavil a potom zvolil **Nástroje > Zpracovat šablony T4...** Vedle šablony se objevil soubor `Hello.txt` s řádky `Line 1`, `Line 2` a `Line 3`. Text protokolu, který OpenDevelop zapisuje do své konzoly, neobsahoval chybu. Výstupní soubor začíná značkou pořadí bajtů (BOM).

Poznámky z testu:

- Výstupní soubor přebírá příponu z direktivy `output`. Šablona bez této direktivy zapsala soubor `.cs`, příponu kódových souborů projektu C#.
- Když šablona zapsala soubor `.cs`, OpenDevelop ho přidal do souboru projektu jako položku `Compile` s `DependentUpon` na šablonu a `AutoGen` nastaveným na `True` a soubor se zobrazil v panelu Projekty.
- Soubor `.ttinclude` byl načten pomocí `<#@ include file="Common.ttinclude" #>` a blok vlastností třídy (`<#+ ... #>`) v něm fungoval: hodnota ze zahrnutého souboru se objevila ve výstupu.
- Text `$(ProjectName)` uvnitř těla šablony se zapsal tak, jak je. Podle kódu programu se zástupné symboly projektu a řešení, například `$(ProjectDir)`, nahrazují v cestách direktiv; vyzkoušel jsem jen případ s textem.

## Uložení šablony {#saving-a-template}

Otevřel jsem `Hello.tt`, změnil `v1` na `v2` a soubor uložil. `Hello.txt` pak obsahoval `v2`, aniž bych příkaz spustil znovu.

## Generování třídy, která běží za běhu {#generate-a-class-that-runs-at-run-time}

S generátorem `TextTemplatingFilePreprocessor` není výstupem text, ale třída C#. Pro šablonu `Pre.tt` zapsal `Pre.cs` s oborem názvů `T4Demo` a třídou `Pre` s metodou `TransformText()` a základní třídou `PreBase`. Program, který ji volá, jsem nezkompiloval.

## Chyby v šabloně {#errors-in-a-template}

Šablona se syntaktickou chybou (`<# int x = ; #>` na řádku 2) nezapíše žádný výstupní soubor. Uložení šablony přidalo do **Seznamu chyb** položku: „Invalid expression term ';'“ se souborem `Broken.tt`, řádkem 2 a sloupcem 10. Kategorie **Vlastní nástroj** panelu **Výstup** obsahovala stejnou zprávu za řádkem „Custom tool 'TextTemplatingFileGenerator' failed for“ a cestou k šabloně.

Když byla chyba v zahrnutém souboru (`<#@ include file="Common.ttinclude" #>`), položka uvedla `Common.ttinclude` a řádek v tomto souboru. Po opravě chyby a novém uložení šablony položka zmizela a výstupní soubor se zapsal.

## Nevyzkoušeno {#not-tried}

- Windows a Linux.
- Šablona **Text Template (.tt)** v okně Nová položka a příkazy panelu Projekty pro šablonu po kliknutí pravým tlačítkem.
- Šablony ve Visual Basic a direktivy `assembly` a `parameter`.
- Šablona v jiném projektu než Console App.
