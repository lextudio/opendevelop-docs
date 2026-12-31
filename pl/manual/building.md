# Budowanie

## Polecenia budowania {#build-commands}

| Aby to zrobić | Polecenie | Skrót |
|---|---|---|
| Skompilować to, co się zmieniło | **Buduj > Buduj rozwiązanie** | Ctrl+Shift+B (Cmd+Shift+B w systemie macOS) |
| Skompilować wszystko od nowa | **Buduj > Przebuduj rozwiązanie** | Alt+F8 (Option+F8 w systemie macOS) |
| Usunąć dane wyjściowe budowania | **Buduj > Czyść rozwiązanie** | |
| Zatrzymać trwające budowanie | **Buduj > Przerwij budowanie** | |

**Przerwij budowanie** kończy `dotnet build` i wszystko, co zostało przez nie uruchomione. Nie wypróbowałem tego polecenia na potrzeby tej strony.

Gdy zaznaczony jest projekt, menu **Buduj** ma też polecenia tylko dla niego: Ctrl+B (Cmd+B w systemie macOS) buduje go, a Alt+F9 (Option+F9 w systemie macOS) przebudowuje.

Budowanie używa MSBuild z zestawu .NET SDK wybranego w **Narzędzia > Opcje > Ogólne > .NET SDK**. Jeśli projekt jest przeznaczony dla wersji .NET, której ten zestaw SDK nie obsługuje, wybierz inny. W Windows można zamiast tego budować za pomocą MSBuild z Visual Studio, zobacz [Build Tools w systemie Windows](installation.md#build-tools).

## Konfiguracje {#configurations}

Rozwiązanie ma zwykle konfigurację Debug, najlepszą do szukania błędów, i konfigurację Release, która jest zoptymalizowana. Wybierz jedną w **Buduj > Ustaw konfigurację**, a platformę w **Buduj > Ustaw platformę**. Aby je dodać lub zmienić, wybierz **Buduj > Edytuj konfiguracje/platformy**.

## Błędy i dane wyjściowe {#errors-and-output}

Panel **Lista błędów** wymienia błędy, ostrzeżenia i komunikaty. Kliknij pozycję dwukrotnie, aby przejść do kodu. Panel **Dane wyjściowe** ma pełny tekst budowania; jeśli pokazuje coś innego, wybierz kategorię **Budowanie**. Jeśli panelu nie widać, otwórz go poleceniem **Widok > Lista błędów** lub **Widok > Dane wyjściowe**.

![Panel Lista błędów pokazuje błąd w pliku Program.cs](../../manual/images/error-list.png)

## Pakiety {#packages}

**Projekt > Zarządzaj pakietami** wyszukuje, instaluje, aktualizuje i usuwa pakiety NuGet. Pokazuje też, które pakiety są przestarzałe lub mają znane luki w zabezpieczeniach. **Projekt > Przywróć pakiety** pobiera pakiety, do których projekt już się odwołuje; budowanie też to robi, gdy trzeba.

Źródła pakietów ustawia się w **Narzędzia > Opcje > Zarządzanie pakietami > Źródła pakietów**. Kroki opisuje strona [Pakiety NuGet](packages.md).

## Opcje budowania {#build-options}

**Narzędzia > Opcje > Ogólne > Projekty i rozwiązania** ustawia

- ile projektów jest budowanych jednocześnie;
- ile szczegółów budowanie zapisuje w panelu **Dane wyjściowe**;
- co jest budowane przed uruchomieniem programu;
- czy budowanie zatrzymuje się po pierwszym projekcie, który się nie powiedzie.

Rozwiązanie może zawierać projekty, których OpenDevelop nie mógł wczytać. Koniec danych wyjściowych budowania je wymienia, ponieważ nie zostały zbudowane.

### Opcje projektu {#project-options}

Opcje pojedynczego projektu są w **Projekt > Opcje projektu**. Dwie z jego stron:

- **Kompilacja** dla C# i F#: opcje kompilatora, takie jak symbole warunkowe i optymalizacja. Dla F# także wywołania ogonowe, wersja języka, typy referencyjne dopuszczające wartość null i inne flagi.
- **Informacje o zestawie** dla C#: tytuł, firma, prawa autorskie, wersje i inne szczegóły pliku programu. Jeśli projekt przechowuje te wartości w kodzie źródłowym, strona o tym informuje i niczego nie zmienia.

Wszystkie strony pokazują wartości, których naprawdę używa budowanie, także te z `Directory.Build.props`. Zapisywanie zapisuje tylko to, co zostało zmienione. Nie wypróbowałem jeszcze tych stron.

## Jeśli budowanie nie rusza {#if-a-build-does-not-start}

Rozwiązania w trybie ograniczonym nie można zbudować. Jeśli chcesz zaufać jego folderowi, wybierz **Narzędzia > Zaufanie obszaru roboczego**.
