# Enhetstesting

Panelet **Enhetstester** finner testene i løsningen din, kjører dem og viser hvilke som besto. Det er til venstre, ved siden av panelet **Prosjekter**. Hvis det ikke er synlig, åpner du det fra **Vis**-menyen.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Test koden din](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Bruke Microsoft.Testing.Platform {#microsoft-testing-platform}

Panelet kjører tester gjennom [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), testkjøreren som er bygget inn i selve testprosjektet. Den eldre kjøreren VSTest støttes ikke. Det har en konsekvens for prosjektmalene: Malene **xUnit Test Project**, **MSTest Test Project** og **NUnit Test Project** i .NET 10 SDK lager VSTest-prosjekter. Panelet lister opp testene deres fra kildekoden, men det kan ikke kjøre dem og sier det, med en lenke til denne delen.

### Et nytt prosjekt {#a-new-project}

Maler i nyere .NET SDK-er kan tilby riktig kjører som et alternativ i vinduet for nytt prosjekt, for eksempel et valg for xUnit v3 eller et alternativ for testkjører for MSTest og NUnit. Velg det der. Malene i .NET 10 har ikke noe slikt alternativ for xUnit og NUnit, så endre prosjektfilen etter at du har opprettet prosjektet.

### Et eksisterende VSTest-prosjekt {#an-existing-vstest-project}

Endre prosjektfilen som følger, og sett `OutputType` til `Exe` i alle tre tilfellene:

- **xUnit:** referer til `xunit.v3` i stedet for `xunit`, og sett `UseMicrosoftTestingPlatformRunner` til `true`. Fjern referansene `Microsoft.NET.Test.Sdk` og `xunit.runner.visualstudio`.
- **MSTest:** sett `EnableMSTestRunner` til `true`.
- **NUnit:** sett `EnableNUnitRunner` til `true`.

Bygg deretter løsningen. Panelet plukker opp prosjektet etter byggingen.

I OpenDevelop 6.0.0 og tidligere ser ikke panelet endringen før du lukker løsningen og åpner den igjen.

## Kjøre tester {#run-tests}

![Panelet Enhetstester etter en vellykket kjøring](../../manual/images/unit-tests.png)

Bygg løsningen først, fordi panelet lister opp testene fra siste bygg. Bruk deretter menyen **Analyse > Test**:

| For å gjøre dette | Kommando |
|---|---|
| Kjøre alle tester i løsningen | **Analyse > Test > Kjør alle tester** |
| Kjøre testene i ett prosjekt | **Analyse > Test > Kjør testene i dette prosjektet** |
| Stoppe en kjøring | **Analyse > Test > Stopp tester** |

De samme kommandoene finnes på verktøylinjen i panelet. For å kjøre bare noen tester høyreklikker du på et prosjekt, en klasse eller en test i panelet og velger **Kjør tester**.

En grønn sirkel er en test som besto, og en rød en test som mislyktes. Linjen nederst i panelet teller dem. Panelet **Utdata** har teksten fra kjøringen i kategorien **Enhetstester**, med én linje for hver test.

## Feilsøke en test {#debug-a-test}

Høyreklikk på en test i panelet og velg **Kjør med feilsøking**. Feilsøkeren stopper ved stoppunktene du har satt, slik den gjør for et program, og ved linjen i testen der en påstand slår feil. Se [Feilsøking](debugging.md).

## Gå til en test {#go-to-a-test}

Høyreklikk på en test i panelet og velg **Gå til definisjon** for å åpne kildekoden.

## Alternativer {#options}

**Verktøy > Alternativer > Verktøy > Enhetstester** har alternativene for panelet.
