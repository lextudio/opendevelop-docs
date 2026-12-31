# Szablony tekstowe (T4)

Szablon T4 to plik z rozszerzeniem `.tt`, który zapisuje inny plik: klasę, listę stałych, plik tekstowy. Dodatek **Text Templating** uruchamia takie szablony w OpenDevelop. Uruchom wszystkie szablony rozwiązania poleceniem **Narzędzia > Przetwórz szablony T4...**

Te kroki wypróbowano w macOS (Apple silicon) z projektem Console App w testowej wersji 6.0.0. 5.9.8 nie wypróbowałem.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Generuj kod za pomocą szablonu](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Konfigurowanie szablonu {#set-up-a-template}

Polecenie uruchamia tylko szablony, których element projektu wskazuje generator. Aby otrzymać taki szablon, kliknij projekt w panelu **Projekty** prawym przyciskiem myszy, wybierz **Dodaj > Nowy element** i zaznacz **Text Template (.tt)**. OpenDevelop zapisze wtedy generator w pliku projektu. Zgodnie z kodem programu **Dodaj > Nowy plik** tego nie robi. Nie wypróbowałem żadnego z nich.

Wiersze napisałem sam, tak jak zapisuje je Visual Studio:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Bez elementu `Generator` polecenie pomija szablon, a panel **Dane wyjściowe** informuje, że nie ma on narzędzia niestandardowego. Generatory to `TextTemplatingFileGenerator`, który uruchamia szablon, oraz `TextTemplatingFilePreprocessor`, który zapisuje klasę (zobacz niżej).

W teście pliki `.tt` i `.ttinclude` nie były wymienione w panelu Projekty, więc otwieraj je poleceniem **Plik > Otwórz**.

Od wersji 6.0.1 właściwości `$(TargetDir)` i `$(TargetPath)` w szablonie wskazują dane wyjściowe budowania projektu.

## Uruchamianie szablonu {#run-a-template}

Szablon `Hello.tt` wyglądał tak:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Zbudowałem projekt raz, a potem wybrałem **Narzędzia > Przetwórz szablony T4...** Obok szablonu pojawił się plik `Hello.txt` z wierszami `Line 1`, `Line 2` i `Line 3`. Tekst dziennika, który OpenDevelop zapisuje na swojej konsoli, nie zawierał błędów. Plik wyjściowy zaczyna się od znacznika kolejności bajtów.

Uwagi z testu:

- Plik wyjściowy bierze rozszerzenie z dyrektywy `output`. Szablon bez tej dyrektywy zapisał plik `.cs`, czyli z rozszerzeniem plików kodu projektu C#.
- Gdy szablon zapisał plik `.cs`, OpenDevelop dodał go do pliku projektu jako element `Compile` z `DependentUpon` wskazującym szablon i `AutoGen` ustawionym na `True`, a plik pojawił się w panelu Projekty.
- Plik `.ttinclude` wczytano poleceniem `<#@ include file="Common.ttinclude" #>`, a blok funkcji klasy (`<#+ ... #>`) w nim zadziałał: wartość z dołączonego pliku pojawiła się w danych wyjściowych.
- Tekst `$(ProjectName)` wewnątrz treści szablonu został zapisany bez zmian. Zgodnie z kodem programu symbole zastępcze projektu i rozwiązania, takie jak `$(ProjectDir)`, są zastępowane w ścieżkach dyrektyw; wypróbowałem tylko przypadek z tekstem.

## Zapisywanie szablonu {#saving-a-template}

Otworzyłem `Hello.tt`, zmieniłem `v1` na `v2` i zapisałem plik. `Hello.txt` zawierał potem `v2`, choć nie uruchamiałem polecenia ponownie.

## Generowanie klasy działającej w czasie wykonywania {#generate-a-class-that-runs-at-run-time}

Z generatorem `TextTemplatingFilePreprocessor` wynikiem nie jest tekst, lecz klasa C#. Dla szablonu `Pre.tt` zapisał `Pre.cs` z przestrzenią nazw `T4Demo` i klasą `Pre`, z metodą `TransformText()` i klasą bazową `PreBase`. Nie skompilowałem programu, który ją wywołuje.

## Błędy w szablonie {#errors-in-a-template}

Szablon z błędem składni (`<# int x = ; #>` w wierszu 2) nie zapisuje pliku wyjściowego. Zapisanie szablonu dodało pozycję do **Listy błędów**: „Invalid expression term ';'”, z plikiem `Broken.tt`, wierszem 2 i kolumną 10. Kategoria **Narzędzie niestandardowe** panelu **Dane wyjściowe** zawierała ten sam komunikat po wierszu „Custom tool 'TextTemplatingFileGenerator' failed for” i ścieżce szablonu.

Gdy błąd był w dołączonym pliku (`<#@ include file="Common.ttinclude" #>`), pozycja wskazywała `Common.ttinclude` i wiersz w tym pliku. Po poprawieniu błędu i ponownym zapisaniu szablonu pozycja zniknęła, a plik wyjściowy został zapisany.

## Nie wypróbowano {#not-tried}

- Windows i Linux.
- Szablonu **Text Template (.tt)** z okna Nowy element oraz poleceń menu kontekstowego panelu Projekty dla szablonu.
- Szablonów w Visual Basic oraz dyrektyw `assembly` i `parameter`.
- Szablonu w projekcie innym niż Console App.
