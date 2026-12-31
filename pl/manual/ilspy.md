# Używanie OpenDevelop zamiast ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) to dekompilator .NET z otwartym kodem źródłowym. OpenDevelop ma jego silnik i większość funkcji wewnątrz środowiska IDE, więc skompilowaną bibliotekę można badać bez innego programu.

Zacznij od [Czytania zestawu bez jego kodu źródłowego](assemblies.md): mówi, jak otworzyć zestaw, czytać jego kod i go zapisać. Ta strona dotyczy funkcji znanych z ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Zajrzyj do kodu bez jego źródeł](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Co przeniesiono w 6.0 {#moved}

Przed 6.0 dekompilator OpenDevelop miał własny panel **Zestawy**. Teraz:

| W ILSpy i przed 6.0 | Od 6.0.0 |
|---|---|
| Drzewo zestawów | Panel **Projekty**. Każdy zestaw jest projektem tylko do odczytu |
| Przestrzenie nazw, typy i składowe w drzewie | [Pod zestawem](assemblies.md#find-a-type) w panelu **Projekty** |
| Typy bazowe i pochodne w drzewie | Pod każdym typem. Także **Znajdź symbole bazowe** i **Znajdź symbole pochodne** w menu edytora |
| **Metadata**, **References** i **Resources** | Pod zestawem w panelu **Projekty** |
| Menu zestawu | Menu zestawu w panelu **Projekty** |
| Panele **Szukaj** i **Analizuj** | Te same panele |

Pasek narzędzi dekompilatora ma wyszukiwanie, listy zestawów, język, wersję C# i **Opcje...**. **Okna > Zastosuj układ okien > Układ dekompilatora** umieszcza panel **Szukaj** nad kodem, a panel **Analizuj** pod nim.

## Wyszukiwanie {#search}

Wybierz przycisk wyszukiwania na pasku narzędzi dekompilatora i wpisz nazwę. Przedrostek zawęża wyszukiwanie:

| Przedrostek | Znajduje |
|---|---|
| `t:` | typy, na przykład `t:JsonConvert` |
| `m:` | składowe |
| `n:` | przestrzenie nazw |
| `a:` | zestawy |
| `c:` | stałe |
| `/.../` | nazwy pasujące do wyrażenia regularnego |
| `inassembly:` i `innamespace:` | tylko w danym zestawie lub przestrzeni nazw |

Dla ostatniego wiersza nie trzeba pisać: kliknij w kodzie prawym przyciskiem myszy i wybierz **Ogranicz wyszukiwanie do tego zestawu** lub **Ogranicz wyszukiwanie do tej przestrzeni nazw**. Dwukrotne kliknięcie wyniku otwiera plik projektu w odpowiednim miejscu.

Wyszukiwanie obejmuje otwarte zestawy. Aby uwzględnić biblioteki używane przez zestaw, kliknij zestaw prawym przyciskiem myszy i wybierz **Załaduj zależności**.

## Czytanie IL {#read-il}

Kliknij typ lub metodę w kodzie prawym przyciskiem myszy i wybierz **Pokaż IL**. Dla metody **Pokaż IL z C#** wstawia też instrukcje C# między instrukcjami IL.

Lista języków na pasku narzędzi dekompilatora ma też **C#**, **IL** i **IL z C#**. Liczy się ona dla tego, co pokazuje sam dekompilator; pliki projektu pozostają w C#.

## Znajdowanie miejsc użycia {#find-where-something-is-used}

Kliknij typ lub składową w kodzie prawym przyciskiem myszy i wybierz **Analizuj**. Panel **Analizuj** pokazuje grupy takie jak **Used By**, **Uses**, **Implements** i **Implemented By**; które, zależy od tego, co wybrano. Otwórz grupę, aby uruchomić jej wyszukiwanie. Grupa pokazuje wtedy liczbę wyników i czas, na przykład **Used By (3 in 57ms)**. Grupa, która nic nie znajdzie, pozostaje pusta i nie pokazuje liczby.

Dwukrotne kliknięcie wyniku otwiera kod. Aby usunąć symbol z panelu, kliknij go prawym przyciskiem myszy i wybierz **Usuń**.

## Metadane i zasoby {#metadata}

Otwórz zestaw w panelu **Projekty**. **Metadata** zawiera nagłówki i tabele pliku, a każda otwiera się jako siatka. **References** mówi, z którego pliku wczytano każdą bibliotekę. **Resources** zawiera osadzone pliki.

Skompilowany zasób XAML (`.baml`) otwiera się jako XAML, także w macOS i Linux. Tam zestaw .NET SDK dostarcza zestawy referencyjne Microsoftu dla WPF i przy pierwszym razie może je pobrać z NuGet. Potrzebujesz zestawu .NET SDK, ale nie sieci: bez zestawów referencyjnych XAML i tak się otworzy, tylko z większą liczbą słów niż w oryginale.

Aby zapisać to, co pokazuje jeden element, kliknij go prawym przyciskiem myszy i wybierz **Zapisz kod...**. Dla kilku zaznaczonych odwołań **Dekompiluj na nowej karcie** pokazuje je w jednym dokumencie.

**Zapisz kod...** w menu zasobu `.baml` zapisuje skompilowany plik, a nie XAML. Aby otrzymać pliki `.xaml`, zapisz zestaw jako projekt.

## Więcej w menu zestawu {#assembly-menu}

| Element menu | Działanie |
|---|---|
| **Porównaj z...** | Porównuje zestaw z innym plikiem. Dla dwóch otwartych zestawów zaznacz oba i wybierz **Porównaj** |
| **Utwórz diagram...** | Zapisuje diagram typów jako stronę internetową |
| **Generuj przenośny plik PDB** | Zapisuje symbole dla zestawu, który ich nie ma |
| **Wybierz PDB...** | Używa wskazanego pliku PDB, a zmienne lokalne dostają nazwy z niego |
| **Ustaw platformę docelową...** i **Resetuj platformę docelową** | Określa, dla której platformy wyszukiwane są odwołania zestawu |
| **Wyodrębnij wszystkie wpisy pakietu** | Zapisuje do folderu pliki zawarte w programie jednoplikowym. **Extract package entry** zapisuje jeden |
| **Otwórz folder zawierający w Eksploratorze** i **Otwórz w terminalu** | Przechodzi do folderu pliku |
| **Załaduj ponownie** | Odczytuje plik ponownie, na przykład po zbudowaniu |

## Listy zestawów i opcje {#toolbar}

Lista zestawów to nazwany zbiór otwartych zestawów. Wybierz jedną na pasku narzędzi dekompilatora, a OpenDevelop zamknie zestawy, których na niej nie ma. **Zarządzaj listami zestawów** dodaje i usuwa listy.

**Opcje...** otwiera **Narzędzia > Opcje** na stronie **Dekompilator**.

## Opcje dekompilatora {#options}

**Narzędzia > Opcje > Dekompilator** zawiera wersję C# i wszystkie przełączniki dekompilatora, w grupach według wersji C#, która wprowadziła daną funkcję, a za nimi dalsze grupy. Wpisz tekst w polu **Filtr**, aby znaleźć przełącznik. **Przywróć wartości domyślne** wstawia na stronę wartości domyślne dekompilatora, a **OK** je zapisuje. Po wybraniu **OK** otwarte zestawy są dekompilowane ponownie.

**Narzędzia > Opcje > Dekompilator > Wyświetlanie** zawiera:

- **Wcięcia**: tabulatory lub spacje, rozmiar tabulatora i rozmiar wcięcia;
- **Opcje widoku dekompilacji**: informacje z symboli debugowania, surowe przesunięcia i bajty przed każdą instrukcją oraz zdekodowane dane atrybutów niestandardowych;
- **Opcje widoku drzewa**: tokeny metadanych, puste tabele metadanych i zagnieżdżone przestrzenie nazw;
- **Inne opcje**: sortowanie wyników wyszukiwania według dopasowania.

Numerów wierszy, zawijania wierszy i podobnych ustawień ILSpy tu nie ma. Zdekompilowany kod otwiera się w edytorze środowiska IDE, który ma własne opcje.

## Wybieranie języka interfejsu {#language}

OpenDevelop bierze język z systemu; można go też wybrać w **Narzędzia > Opcje**. Funkcje dekompilatora stosują ten język. Tłumaczenia są maszynowe i nie sprawdził ich żaden rodzimy użytkownik języka.

## Nie wypróbowano {#not-tried}

Wypróbowałem funkcje w systemach macOS i Linux, głównie przez automatyzację środowiska IDE. Nie wypróbowano: przycisków list zestawów oraz tabel metadanych w Windows.

## Zobacz też {#see-also}

- [Czytanie zestawu bez jego kodu źródłowego](assemblies.md)
- [Debugowanie kodu bez źródeł](debugging.md#decompiled-code)
