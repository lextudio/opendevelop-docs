# Enhetstestning

Panelen **Enhetstester** hittar testerna i din lösning, kör dem och visar vilka som lyckades. Den finns till vänster, bredvid panelen **Projekt**. Om den inte syns öppnar du den från menyn **Visa**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Test your code](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Använd Microsoft.Testing.Platform {#microsoft-testing-platform}

Panelen kör tester genom [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), testköraren som är inbyggd i själva testprojektet. Den äldre VSTest-köraren stöds inte. Det får en följd för projektmallarna: mallarna **xUnit Test Project**, **MSTest Test Project** och **NUnit Test Project** i .NET 10 SDK skapar VSTest-projekt. Panelen listar deras tester från källkoden, men den kan inte köra dem och säger det, med en länk till det här avsnittet.

### Ett nytt projekt {#a-new-project}

Mallar i nyare .NET SDK kan erbjuda rätt körare som ett alternativ i fönstret Nytt projekt, till exempel ett xUnit v3-val eller ett alternativ för testkörare för MSTest och NUnit. Välj den där. Mallarna i .NET 10 har inget sådant alternativ för xUnit och NUnit, så ändra projektfilen efter att du har skapat projektet.

### Ett befintligt VSTest-projekt {#an-existing-vstest-project}

Ändra projektfilen enligt följande, och sätt `OutputType` till `Exe` i alla tre fallen:

- **xUnit:** referera till `xunit.v3` i stället för `xunit` och sätt `UseMicrosoftTestingPlatformRunner` till `true`. Ta bort referenserna `Microsoft.NET.Test.Sdk` och `xunit.runner.visualstudio`.
- **MSTest:** sätt `EnableMSTestRunner` till `true`.
- **NUnit:** sätt `EnableNUnitRunner` till `true`.

Bygg sedan lösningen. Panelen hittar projektet efter bygget.

I OpenDevelop 6.0.0 och tidigare ser panelen inte ändringen förrän du stänger lösningen och öppnar den igen.

## Kör tester {#run-tests}

![Panelen Enhetstester efter en lyckad körning](../../manual/images/unit-tests.png)

Bygg lösningen först, eftersom panelen listar testerna från det senaste bygget. Använd sedan menyn **Analys > Test**:

| För att göra detta | Kommando |
|---|---|
| Kör alla tester i lösningen | **Analys > Test > Kör alla tester** |
| Kör testerna i ett projekt | **Analys > Test > Kör tester i aktuellt projekt** |
| Stoppa en körning | **Analys > Test > Stoppa tester** |

Samma kommandon finns i panelens verktygsfält. För att bara köra vissa tester högerklickar du på ett projekt, en klass eller ett test i panelen och väljer **Kör tester**.

En grön cirkel är ett test som lyckades och en röd ett test som misslyckades. Raden längst ned i panelen räknar dem. Panelen **Utdata** har i sin kategori **Enhetstester** texten från körningen, med en rad för varje test.

## Felsök ett test {#debug-a-test}

Högerklicka på ett test i panelen och välj **Kör med felsökare**. Felsökaren stannar vid de brytpunkter som du har angett, precis som för ett program, och på den rad i testet där en försäkran misslyckas. Se [Felsökning](debugging.md).

## Gå till ett test {#go-to-a-test}

Högerklicka på ett test i panelen och välj **Gå till definition** för att öppna dess källkod.

## Inställningar {#options}

**Verktyg > Inställningar > Verktyg > Enhetstester** har panelens alternativ.
