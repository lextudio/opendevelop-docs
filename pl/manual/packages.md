# Pakiety NuGet

Pakiet NuGet to biblioteka dodawana do projektu. OpenDevelop dodaje, aktualizuje i usuwa pakiety w oknie **Zarządzaj pakietami** i zapisuje wynik w pliku projektu.

Te kroki wypróbowano w systemie macOS z projektem Windows Forms i źródłem pakietów nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Użyj pakietu NuGet](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Dodawanie pakietu {#add-a-package}

1. Zaznacz projekt w panelu **Projekty**.
2. Wybierz **Projekt > Zarządzaj pakietami...**. Okno otwiera się z kartą **Dostępne** i listą popularnych pakietów.
3. Wpisz nazwę w polu wyszukiwania i naciśnij Enter albo wybierz pakiet z listy. Okienko po prawej pokazuje szczegóły wybranego pakietu, takie jak autor, wersja, licencja i zależności.
4. Naciśnij **Dodaj** w wierszu pakietu.

![Okno Zarządzaj pakietami z kartą Dostępne](../../manual/images/manage-packages.png)

OpenDevelop dodaje wiersz do pliku projektu, na przykład:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Pakiet jest przywracany przy następnym budowaniu. **Projekt > Przywróć pakiety** pobiera pakiety, do których odwołuje się projekt, bez budowania. Do tego czasu karta **Zainstalowane** mówi przy pakiecie „Jeszcze nie przywrócono”.

**Przywróć pakiety** używa zestawu SDK wybranego w **Narzędzia > Opcje > Ogólne > .NET SDK**. Nie działa w [trybie ograniczonym](workspace-trust.md). Wypróbowałem oba w macOS.

## Usuwanie lub aktualizowanie pakietu {#remove-or-update-a-package}

Karta **Zainstalowane** wymienia pakiety projektu. Naciśnij **Usuń** w wierszu, aby usunąć pakiet; jego wiersz znika z pliku projektu. Karta **Aktualizacje** wymienia pakiety, które mają nowszą wersję. W teście była pusta, więc aktualizacji nie wypróbowano.

Okno ma więcej kart: **Ostatnie**, **Zależności**, **Konsoliduj** i **Pakiety centralne**. Nie wypróbowano ich.

## Pakiety całego rozwiązania {#solution-packages}

Od wersji 6.0.1 polecenie **Zarządzaj pakietami** działa także na wszystkich projektach jednocześnie. Zaznacz rozwiązanie w panelu **Projekty**, kliknij je prawym przyciskiem myszy i wybierz **Zarządzaj pakietami...**. Działa to z projektami w stylu SDK. Rozwiązanie z jednym projektem jest traktowane jak ten projekt.

- Karta **Zainstalowane** ma po jednym wierszu dla każdego pakietu, z najwyższą wersją używaną przez któryś projekt. Szczegóły wymieniają projekty i ich wersje.
- Karta **Aktualizacje** wymienia pakiet, gdy tylko choć jeden projekt ma starszą wersję. **Aktualizuj wszystko** aktualizuje wszystkie projekty ze starszą wersją.
- **Zarządzaj** w wierszu wyświetla projekty, każdy z polem wyboru. W kartach **Zainstalowane** i **Dostępne** zaznaczenie oznacza, że projekt ma pakiet: zaznacz pole, aby zainstalować pakiet, a wyczyść je, aby go usunąć. Projekt, który ma już pakiet, zachowuje swoją wersję. Aby zmienić wersję, użyj karty **Aktualizacje** lub **Konsoliduj**. W karcie **Aktualizacje** można zaznaczyć tylko projekty ze starszą wersją.

Jeśli rozwiązanie przechowuje wersje w pliku `Directory.Packages.props`, aktualizacja zmienia wspólną wersję. Obowiązuje ona wtedy także w projektach, których nie zaznaczono, i są one przywracane przy następnym budowaniu. Projekt z `VersionOverride` zmienia tylko własną wersję. Te wersje widać także w menedżerze pakietów, w panelu **Projekty** i w panelu **Właściwości**.

Projekt z kilkoma wpisami `PackageReference` dla jednego pakietu, na przykład po jednym dla każdej platformy docelowej, nie jest aktualizowany. Komunikat informuje, że należy edytować plik projektu. Plik `packages.config` nie jest tu obsługiwany.

## Gdy operacja trwa {#package-operations}

Od wersji 6.0.1 wiersz u dołu okna informuje, co się dzieje, a nad nim widnieje pasek postępu. Wymienia on każdą zmianę i jej numer, na przykład **Aktualizowanie Serilog do wersji 4.4.2 w Lib (2 z 4)**. Najpierw zmieniane są wszystkie projekty, a potem są one przywracane razem. Podczas przywracania wiersz pokazuje czas i ostatni wiersz danych wyjściowych.

Aby przerwać, naciśnij **Anuluj** obok wiersza albo klawisz Escape. To, co zostało już przywrócone, pozostaje, a reszta wraca do poprzedniego stanu. Zamknięcie okna nie anuluje operacji.

Jeśli projektu nie można przywrócić, jego plik wraca do poprzedniego stanu, tak jak w programie Visual Studio. Pozostałe projekty pozostają zmienione. W pliku `Directory.Packages.props` wersje używane przez projekt, którego przywrócenie się nie powiodło, wracają do poprzednich wartości dla wszystkich projektów. OpenDevelop nie nadpisuje pliku, w którym są inne zmiany, o czym informuje komunikat.

## Źródła pakietów {#package-sources}

Lista rozwijana nad polem wyszukiwania wybiera, gdzie szukać. Jest to lista z **Narzędzia > Opcje > Zarządzanie pakietami > Źródła pakietów**. Zaznacz **Uwzględnij wersje wstępne**, aby widzieć wersje zapoznawcze; tego nie wypróbowano.

## Sprawdzanie podpisów {#signatures}

NuGet sprawdza podpis pakietu przed jego zainstalowaniem. Gdy to sprawdzenie nie udaje się na Twoim komputerze, choć pakiet jest w porządku, można je wyłączyć w macOS i Linux: zaznacz **Nie sprawdzaj podpisów pakietów NuGet** w **Narzędzia > Opcje > Zarządzanie pakietami > Ogólne**. Bez sprawdzania nikt nie zauważy podrobionego lub zmienionego pakietu, więc pozostaw je włączone, chyba że tego potrzebujesz. W Windows NuGet zawsze sprawdza. Nie wypróbowałem tej opcji.

## Konsola zarządzania pakietami {#the-package-manager-console}

**Widok > Konsola zarządzania pakietami** otwiera kartę panelu **Terminal** o nazwie „Package Manager Console” z nazwą projektu. Otworzyła się i pokazała pusty znak zachęty. Nie wypróbowano, co przyjmuje.
