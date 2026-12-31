# Unittests

Het venster **Unittests** vindt de tests in uw oplossing, voert ze uit en toont welke geslaagd zijn. Het staat links, naast het venster **Projecten**. Als het niet zichtbaar is, opent u het via het menu **Weergave**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Uw code testen](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Microsoft.Testing.Platform gebruiken {#microsoft-testing-platform}

Het venster voert tests uit via [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), de testrunner die in het testproject zelf is ingebouwd. De oudere VSTest-runner wordt niet ondersteund. Dat heeft een gevolg voor de projectsjablonen: de sjablonen **xUnit Test Project**, **MSTest Test Project** en **NUnit Test Project** van de .NET 10 SDK maken VSTest-projecten. Het venster toont hun tests uit de broncode, maar kan ze niet uitvoeren en zegt dat, met een koppeling naar deze sectie.

### Een nieuw project {#a-new-project}

Sjablonen van nieuwere .NET SDK’s kunnen de juiste runner als optie in het venster New Project aanbieden, zoals een xUnit v3-keuze of een testrunneroptie voor MSTest en NUnit. Kies die daar. De .NET 10-sjablonen hebben zo’n optie voor xUnit en NUnit niet, dus wijzig het projectbestand nadat u het project hebt gemaakt.

### Een bestaand VSTest-project {#an-existing-vstest-project}

Wijzig het projectbestand als volgt, en stel `OutputType` in alle drie gevallen in op `Exe`:

- **xUnit:** verwijs naar `xunit.v3` in plaats van `xunit`, en stel `UseMicrosoftTestingPlatformRunner` in op `true`. Verwijder de verwijzingen naar `Microsoft.NET.Test.Sdk` en `xunit.runner.visualstudio`.
- **MSTest:** stel `EnableMSTestRunner` in op `true`.
- **NUnit:** stel `EnableNUnitRunner` in op `true`.

Bouw daarna de oplossing. Het venster neemt het project na de build op.

In OpenDevelop 6.0.0 en eerder ziet het venster de wijziging pas nadat u de oplossing sluit en opnieuw opent.

## Tests uitvoeren {#run-tests}

![Het venster Unittests na een geslaagde uitvoering](../../manual/images/unit-tests.png)

Bouw eerst de oplossing, omdat het venster de tests van de laatste build toont. Gebruik dan het menu **Analyse > Testen**:

| Om dit te doen | Opdracht |
|---|---|
| Elke test in de oplossing uitvoeren | **Analyse > Testen > Alle tests uitvoeren** |
| De tests van één project uitvoeren | **Analyse > Testen > Tests in huidig project uitvoeren** |
| Een uitvoering stoppen | **Analyse > Testen > Tests stoppen** |

Dezelfde opdrachten staan op de werkbalk van het venster. Klik met de rechtermuisknop op een project, klasse of test in het venster en kies **Tests uitvoeren** om alleen enkele tests uit te voeren.

Een groene cirkel is een geslaagde test en een rode een mislukte. De regel onderaan het venster telt ze. Het venster **Uitvoer** heeft in de categorie **Unittests** de tekst van de uitvoering, met een regel per test.

## Een test debuggen {#debug-a-test}

Klik met de rechtermuisknop op een test in het venster en kies **Uitvoeren met foutopsporing**. De debugger stopt bij de onderbrekingspunten die u hebt ingesteld, zoals bij een programma, en op de regel van de test waar een assertie mislukt. Zie [Foutopsporing](debugging.md).

## Naar een test gaan {#go-to-a-test}

Klik met de rechtermuisknop op een test in het venster en kies **Ga naar definitie** om de broncode ervan te openen.

## Opties {#options}

**Extra > Opties > Hulpprogramma's > Unittests** heeft de opties van het venster.
