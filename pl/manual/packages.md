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
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

Pakiet jest przywracany przy następnym budowaniu. **Projekt > Przywróć pakiety** pobiera pakiety, do których odwołuje się projekt, bez budowania. Do tego czasu karta **Zainstalowane** mówi przy pakiecie „Jeszcze nie przywrócono”.

**Przywróć pakiety** używa zestawu SDK wybranego w **Narzędzia > Opcje > Ogólne > .NET SDK**. Nie działa w [trybie ograniczonym](workspace-trust.md). Wypróbowałem oba w macOS.

## Usuwanie lub aktualizowanie pakietu {#remove-or-update-a-package}

Karta **Zainstalowane** wymienia pakiety projektu. Naciśnij **Usuń** w wierszu, aby usunąć pakiet; jego wiersz znika z pliku projektu. Karta **Aktualizacje** wymienia pakiety, które mają nowszą wersję. W teście była pusta, więc aktualizacji nie wypróbowano.

Okno ma więcej kart: **Ostatnie**, **Zależności**, **Konsoliduj** i **Pakiety centralne**. Nie wypróbowano ich.

## Źródła pakietów {#package-sources}

Lista rozwijana nad polem wyszukiwania wybiera, gdzie szukać. Jest to lista z **Narzędzia > Opcje > Zarządzanie pakietami > Źródła pakietów**. Zaznacz **Uwzględnij wersje wstępne**, aby widzieć wersje zapoznawcze; tego nie wypróbowano.

## Sprawdzanie podpisów {#signatures}

NuGet sprawdza podpis pakietu przed jego zainstalowaniem. Gdy to sprawdzenie nie udaje się na Twoim komputerze, choć pakiet jest w porządku, można je wyłączyć w macOS i Linux: zaznacz **Nie sprawdzaj podpisów pakietów NuGet** w **Narzędzia > Opcje > Zarządzanie pakietami > Ogólne**. Bez sprawdzania nikt nie zauważy podrobionego lub zmienionego pakietu, więc pozostaw je włączone, chyba że tego potrzebujesz. W Windows NuGet zawsze sprawdza. Nie wypróbowałem tej opcji.

## Konsola zarządzania pakietami {#the-package-manager-console}

**Widok > Konsola zarządzania pakietami** otwiera kartę panelu **Terminal** o nazwie „Package Manager Console” z nazwą projektu. Otworzyła się i pokazała pusty znak zachęty. Nie wypróbowano, co przyjmuje.
