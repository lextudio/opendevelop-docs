# Testování jednotek

Panel **Testy jednotek** najde testy ve vašem řešení, spustí je a ukáže, které prošly. Je vlevo, vedle panelu **Projekty**. Pokud není vidět, otevřete ho z nabídky **Zobrazení**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Otestujte svůj kód](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Používejte Microsoft.Testing.Platform {#microsoft-testing-platform}

Panel spouští testy prostřednictvím [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), spouštěče testů zabudovaného přímo do testovacího projektu. Starší spouštěč VSTest podporován není. To má důsledek pro šablony projektů: šablony **xUnit Test Project**, **MSTest Test Project** a **NUnit Test Project** ze sady .NET 10 SDK vytvářejí projekty VSTest. Panel jejich testy vypíše ze zdrojového kódu, ale spustit je neumí a řekne to s odkazem na tento oddíl.

### Nový projekt {#a-new-project}

Šablony novějších sad .NET SDK mohou v okně Nový projekt nabízet správný spouštěč jako volbu, například xUnit v3 nebo volbu spouštěče testů pro MSTest a NUnit. Zvolte ho tam. Šablony .NET 10 takovou volbu pro xUnit a NUnit nemají, proto po vytvoření projektu změňte soubor projektu.

### Existující projekt VSTest {#an-existing-vstest-project}

Změňte soubor projektu následovně a ve všech třech případech nastavte `OutputType` na `Exe`:

- **xUnit:** odkazujte na `xunit.v3` místo `xunit` a nastavte `UseMicrosoftTestingPlatformRunner` na `true`. Odstraňte odkazy `Microsoft.NET.Test.Sdk` a `xunit.runner.visualstudio`.
- **MSTest:** nastavte `EnableMSTestRunner` na `true`.
- **NUnit:** nastavte `EnableNUnitRunner` na `true`.

Potom sestavte řešení. Panel si projekt převezme po sestavení.

V OpenDevelopu 6.0.0 a starším panel změnu neuvidí, dokud řešení nezavřete a znovu neotevřete.

## Spouštění testů {#run-tests}

![Panel Testy jednotek po úspěšném běhu](../../manual/images/unit-tests.png)

Nejdřív sestavte řešení, protože panel uvádí testy z posledního sestavení. Potom použijte nabídku **Analýza > Test**:

| Chcete-li | Příkaz |
|---|---|
| Spustit všechny testy v řešení | **Analýza > Test > Spustit všechny testy** |
| Spustit testy jednoho projektu | **Analýza > Test > Spustit testy v aktuálním projektu** |
| Zastavit běh | **Analýza > Test > Zastavit testy** |

Tytéž příkazy jsou na panelu nástrojů tohoto panelu. Chcete-li spustit jen některé testy, klikněte v panelu pravým tlačítkem na projekt, třídu nebo test a zvolte **Spustit testy**.

Zelené kolečko je test, který prošel, a červené test, který selhal. Řádek dole v panelu je počítá. Panel **Výstup** v kategorii **Testy jednotek** obsahuje text běhu s jedním řádkem pro každý test.

## Ladění testu {#debug-a-test}

Klikněte v panelu pravým tlačítkem na test a zvolte **Spustit s laděním**. Ladicí program se zastaví na zarážkách, které jste nastavili, stejně jako u programu, a na řádku testu, kde selže aserce. Viz [Ladění](debugging.md).

## Přechod na test {#go-to-a-test}

Klikněte v panelu pravým tlačítkem na test a zvolte **Přejít k definici**, čímž otevřete jeho zdrojový kód.

## Možnosti {#options}

**Nástroje > Možnosti > Nástroje > Testy jednotek** obsahuje možnosti panelu.
