# Testy jednostkowe

Panel **Testy jednostkowe** znajduje testy w Twoim rozwiązaniu, uruchamia je i pokazuje, które przeszły. Jest po lewej, obok panelu **Projekty**. Jeśli nie jest widoczny, otwórz go z menu **Widok**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Przetestuj swój kod](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Użyj Microsoft.Testing.Platform {#microsoft-testing-platform}

Panel uruchamia testy przez [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), mechanizm uruchamiania testów wbudowany w sam projekt testowy. Starszy mechanizm VSTest nie jest obsługiwany. Ma to konsekwencję dla szablonów projektów: szablony **xUnit Test Project**, **MSTest Test Project** i **NUnit Test Project** z zestawu .NET 10 SDK tworzą projekty VSTest. Panel wymienia ich testy na podstawie źródeł, ale nie może ich uruchomić i o tym informuje, z linkiem do tej sekcji.

### Nowy projekt {#a-new-project}

Szablony nowszych zestawów .NET SDK mogą oferować właściwy mechanizm jako opcję w oknie Nowy projekt, na przykład wybór xUnit v3 albo opcję mechanizmu uruchamiania testów dla MSTest i NUnit. Wybierz ją tam. Szablony .NET 10 nie mają takiej opcji dla xUnit i NUnit, więc zmień plik projektu po jego utworzeniu.

### Istniejący projekt VSTest {#an-existing-vstest-project}

Zmień plik projektu następująco i we wszystkich trzech przypadkach ustaw `OutputType` na `Exe`:

- **xUnit:** odwołaj się do `xunit.v3` zamiast `xunit` i ustaw `UseMicrosoftTestingPlatformRunner` na `true`. Usuń odwołania `Microsoft.NET.Test.Sdk` i `xunit.runner.visualstudio`.
- **MSTest:** ustaw `EnableMSTestRunner` na `true`.
- **NUnit:** ustaw `EnableNUnitRunner` na `true`.

Następnie zbuduj rozwiązanie. Panel uwzględnia projekt po zbudowaniu.

W OpenDevelop 6.0.0 i starszych panel nie widzi zmiany, dopóki nie zamkniesz rozwiązania i nie otworzysz go ponownie.

## Uruchamianie testów {#run-tests}

![Panel Testy jednostkowe po udanym przebiegu](../../manual/images/unit-tests.png)

Najpierw zbuduj rozwiązanie, ponieważ panel wymienia testy z ostatniego budowania. Następnie użyj menu **Analiza > Test**:

| Aby to zrobić | Polecenie |
|---|---|
| Uruchomić wszystkie testy w rozwiązaniu | **Analiza > Test > Uruchom wszystkie testy** |
| Uruchomić testy jednego projektu | **Analiza > Test > Uruchom testy w bieżącym projekcie** |
| Zatrzymać przebieg | **Analiza > Test > Zatrzymaj testy** |

Te same polecenia są na pasku narzędzi panelu. Aby uruchomić tylko niektóre testy, kliknij projekt, klasę lub test w panelu prawym przyciskiem myszy i wybierz **Uruchom testy**.

Zielone kółko to test, który przeszedł, a czerwone test, który się nie powiódł. Wiersz na dole panelu je zlicza. Panel **Dane wyjściowe** w kategorii **Testy jednostkowe** ma tekst przebiegu, po jednym wierszu dla każdego testu.

## Debugowanie testu {#debug-a-test}

Kliknij test w panelu prawym przyciskiem myszy i wybierz **Uruchom z debugerem**. Debuger zatrzymuje się na ustawionych punktach przerwania, tak jak w programie, oraz w wierszu testu, w którym asercja się nie powodzi. Zobacz [Debugowanie](debugging.md).

## Przechodzenie do testu {#go-to-a-test}

Kliknij test w panelu prawym przyciskiem myszy i wybierz **Przejdź do definicji**, aby otworzyć jego źródło.

## Opcje {#options}

**Narzędzia > Opcje > Narzędzia > Testy jednostkowe** ma opcje panelu.
