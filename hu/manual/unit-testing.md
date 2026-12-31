# Egységtesztelés

Az **Egységtesztek** panel megkeresi a megoldás tesztjeit, lefuttatja őket, és megmutatja, melyek sikeresek. A bal oldalon van, a **Projektek** panel mellett. Ha nem látható, a **Nézet** menüből nyissa meg.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [A kód tesztelése](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Használja a Microsoft.Testing.Platformot {#microsoft-testing-platform}

A panel a [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro) segítségével futtatja a teszteket, amely a magába a tesztprojektbe épített tesztfuttató. A régebbi VSTest-futtató nem támogatott. Ennek következménye van a projektsablonokra: a .NET 10 SDK **xUnit Test Project**, **MSTest Test Project** és **NUnit Test Project** sablonja VSTest-projektet készít. A panel a forráskódból felsorolja a tesztjeiket, de nem tudja futtatni őket, és ezt jelzi, egy erre a szakaszra mutató hivatkozással.

### Új projekt {#a-new-project}

Az újabb .NET SDK-k sablonjai felkínálhatják a megfelelő futtatót az Új projekt ablak beállításaként, például xUnit v3 választást vagy tesztfuttató-beállítást MSTesthez és NUnithoz. Ott válassza ki. A .NET 10 sablonjaiban xUnithoz és NUnithoz nincs ilyen beállítás, ezért a projekt létrehozása után módosítsa a projektfájlt.

### Meglévő VSTest-projekt {#an-existing-vstest-project}

Módosítsa a projektfájlt az alábbiak szerint, és mindhárom esetben állítsa az `OutputType` értékét `Exe` értékre:

- **xUnit:** hivatkozzon az `xunit.v3` csomagra az `xunit` helyett, és állítsa a `UseMicrosoftTestingPlatformRunner` értékét `true` értékre. Távolítsa el a `Microsoft.NET.Test.Sdk` és az `xunit.runner.visualstudio` hivatkozást.
- **MSTest:** állítsa az `EnableMSTestRunner` értékét `true` értékre.
- **NUnit:** állítsa az `EnableNUnitRunner` értékét `true` értékre.

Ezután állítsa össze a megoldást. A panel az összeállítás után észreveszi a projektet.

Az OpenDevelop 6.0.0-s és korábbi verzióiban a panel addig nem látja a változást, amíg be nem zárja, majd újra meg nem nyitja a megoldást.

## Tesztek futtatása {#run-tests}

![Az Egységtesztek panel egy sikeres futtatás után](../../manual/images/unit-tests.png)

Előbb állítsa össze a megoldást, mert a panel a legutóbbi összeállítás tesztjeit sorolja fel. Ezután használja az **Elemzés > Teszt** menüt:

| Teendő | Parancs |
|---|---|
| A megoldás összes tesztjének futtatása | **Elemzés > Teszt > Az összes teszt futtatása** |
| Egy projekt tesztjeinek futtatása | **Elemzés > Teszt > Az aktuális projekt tesztjeinek futtatása** |
| Futtatás leállítása | **Elemzés > Teszt > Tesztek leállítása** |

Ugyanezek a parancsok megtalálhatók a panel eszköztárán. Ha csak néhány tesztet szeretne futtatni, kattintson a jobb gombbal egy projektre, osztályra vagy tesztre a panelen, és válassza a **Tesztek futtatása** parancsot.

A zöld kör sikeres, a piros sikertelen tesztet jelöl. A panel alján lévő sor megszámolja őket. A **Kimenet** panel **Egységtesztek** kategóriája tartalmazza a futtatás szövegét, tesztenként egy sorral.

## Teszt hibakeresése {#debug-a-test}

Kattintson a jobb gombbal egy tesztre a panelen, és válassza a **Futtatás hibakeresővel** parancsot. A hibakereső megáll a beállított törésponton, mint egy programnál, és a teszt azon sorában, ahol egy ellenőrzés (assertion) meghiúsul. Lásd: [Hibakeresés](debugging.md).

## Ugrás egy teszthez {#go-to-a-test}

Kattintson a jobb gombbal egy tesztre a panelen, és válassza az **Ugrás a definícióra** parancsot a forráskódja megnyitásához.

## Beállítások {#options}

A panel beállításai az **Eszközök > Beállítások > Eszközök > Egységtesztek** lapon találhatók.
