# Szövegsablonok (T4)

A T4-sablon egy `.tt` kiterjesztésű fájl, amely egy másik fájlt ír: egy osztályt, állandók listáját vagy szövegfájlt. A **Text Templating** kiegészítő futtatja az ilyen sablonokat az OpenDevelopban. A megoldás összes sablonját az **Eszközök > T4-sablonok feldolgozása** paranccsal futtathatja.

Ezeket a lépéseket macOS-en (Apple-chip), egy Console App projekttel, a 6.0.0 egyik tesztverziójában próbáltuk ki. Az 5.9.8-at nem próbáltam ki.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Kód generálása sablonnal](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Sablon beállítása {#set-up-a-template}

A parancs csak azokat a sablonokat futtatja, amelyek projekteleme generátort nevez meg. Ilyen sablonhoz kattintson a jobb gombbal a projektre a **Projektek** panelen, válassza a **Hozzáadás > Új elem** parancsot, majd a **Text Template (.tt)** elemet. Az OpenDevelop ekkor beírja a generátort a projektfájlba. A program kódja szerint a **Hozzáadás > Új fájl** nem teszi ezt. Egyiket sem próbáltam ki.

A sorokat magam írtam, ahogyan a Visual Studio írja:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

A `Generator` elem nélkül a parancs kihagyja a sablont, és a **Kimenet** panel jelzi, hogy nincs egyéni eszköze. A generátorok: `TextTemplatingFileGenerator`, amely futtatja a sablont, és `TextTemplatingFilePreprocessor`, amely osztályt ír (lásd alább).

A tesztben a `.tt` és `.ttinclude` fájlok nem szerepeltek a Projektek panelen, ezért a **Fájl > Megnyitás** paranccsal nyissa meg őket.

A 6.0.1-es verziótól a sablonban a `$(TargetDir)` és a `$(TargetPath)` a projekt összeállítási kimenetére mutat.

## Sablon futtatása {#run-a-template}

A `Hello.tt` sablon a következő volt:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Egyszer összeállítottam a projektet, majd az **Eszközök > T4-sablonok feldolgozása** parancsot választottam. A sablon mellett megjelent a `Hello.txt` fájl a `Line 1`, `Line 2` és `Line 3` sorokkal. Az OpenDevelop által a konzoljára írt naplószövegben nem volt hiba. A kimeneti fájl bájtsorrend-jelöléssel kezdődik.

Megjegyzések a tesztből:

- A kimeneti fájl kiterjesztését az `output` direktíva adja. A direktíva nélküli sablon `.cs` fájlt írt, a C#-projekt kódfájl-kiterjesztésével.
- Amikor a sablon `.cs` fájlt írt, az OpenDevelop `Compile` elemként felvette a projektfájlba a sablonra mutató `DependentUpon` és `True` értékű `AutoGen` beállítással, és a fájl megjelent a Projektek panelen.
- A `.ttinclude` fájlt a `<#@ include file="Common.ttinclude" #>` utasítással olvasta be, és a benne lévő osztályfunkció-blokk (`<#+ ... #>`) működött: a befoglalt fájlból származó érték megjelent a kimenetben.
- A sablon törzsében lévő `$(ProjectName)` szöveg változatlanul került kiírásra. A program kódja szerint a projekt- és megoldáshelyőrzők, például a `$(ProjectDir)`, a direktívák elérési útjaiban cserélődnek le; csak a szöveges esetet próbáltam ki.

## Sablon mentése {#saving-a-template}

Megnyitottam a `Hello.tt` fájlt, a `v1` értéket `v2`-re módosítottam, és mentettem. A `Hello.txt` ezután `v2` értéket tartalmazott anélkül, hogy újra futtattam volna a parancsot.

## Futásidőben futó osztály generálása {#generate-a-class-that-runs-at-run-time}

A `TextTemplatingFilePreprocessor` generátorral a kimenet nem a szöveg, hanem egy C#-osztály. A `Pre.tt` sablonhoz a `Pre.cs` fájlt írta a `T4Demo` névtérrel és egy `Pre` osztállyal, amelynek `TransformText()` metódusa és `PreBase` alaposztálya van. Nem fordítottam le olyan programot, amely meghívja.

## Hibák a sablonban {#errors-in-a-template}

A szintaktikai hibát tartalmazó sablon (`<# int x = ; #>` a 2. sorban) nem ír kimeneti fájlt. A sablon mentése bejegyzést tett a **Hibalistába**: „Invalid expression term ';'”, a `Broken.tt` fájllal, a 2. sorral és a 10. oszloppal. A **Kimenet** panel **Egyéni eszköz** kategóriájában ugyanez az üzenet szerepelt a „Custom tool 'TextTemplatingFileGenerator' failed for” sor és a sablon elérési útja után.

Amikor a hiba egy befoglalt fájlban volt (`<#@ include file="Common.ttinclude" #>`), a bejegyzés a `Common.ttinclude` fájlt és az abban lévő sort nevezte meg. Miután kijavítottam a hibát, és újra mentettem a sablont, a bejegyzés eltűnt, és a kimeneti fájl megíródott.

## Nincs kipróbálva {#not-tried}

- Windows és Linux.
- Az Új elem ablak **Text Template (.tt)** sablonja, valamint a Projektek panel sablonra vonatkozó jobb gombos parancsai.
- Visual Basic-sablonok, valamint az `assembly` és a `parameter` direktíva.
- Sablon Console App-tól eltérő projektben.
