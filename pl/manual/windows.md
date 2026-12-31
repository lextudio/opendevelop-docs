# Okna, panele i układy

Okno środowiska IDE składa się z **paneli** wokół edytora. Panel Projekty, panel Właściwości i panel Dane wyjściowe to panele. **Układ** to ich rozmieszczenie.

Części tej strony powstały z czytania źródeł OpenDevelop i nie zostały wypróbowane w środowisku IDE. Te części o tym mówią.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Poznaj OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Pokazywanie i ukrywanie panelu {#show-and-hide-a-pad}

Menu **Widok** wymienia panele: Narzędzia, Konspekt, Błędy, Lista zadań, Dane wyjściowe, Właściwości (F4), Projekty, Konsola zarządzania pakietami i Widok miniatur projektanta WPF. Pozycja **Narzędzia** pod nim zawiera więcej: Wyniki wyszukiwania, Zakładki, Widok definicji, Testy jednostkowe i Zapytanie XPath. Pozycja **Debugowanie** zawiera panele do debugowania: Punkty przerwania, Stos wywołań, Konsola, Załadowane moduły, Zmienne lokalne, Wątki i Śledzenie. **Terminal**, [C# Interactive i F# Interactive](interactive.md) są też w menu Widok.

Panel, który nie jest otwarty, nie pojawia się w oknie. Wybierz jego pozycję w menu Widok, aby go pokazać. Przycisk zamykania na pasku tytułu panelu znów go ukrywa. Ukryty panel otwiera się ponownie po swojej stronie, na przykład Terminal na dole. W świeżym oknie panel Konspekt jest ukryty po lewej, a panele Wyniki wyszukiwania, Zakładki i Widok definicji na dole.

Czytając źródła: pasek tytułu panelu ma trzy przyciski:

- Strzałka otwiera menu z poleceniami Float, Detach to window, Dock, Auto hide i Hide. Sprawdź dokładne nazwy na ekranie.
- Pinezka włącza i wyłącza automatyczne ukrywanie. Panel, który ukrywa się automatycznie, zwija się do krawędzi okna.
- Krzyżyk zamyka panel.

Przeciągnij panel na inną stronę okna albo pozwól mu pływać. Biblioteka dokowania to obsługuje i nic w OpenDevelop tego nie wyłącza; nie wypróbowano tego. Nie ma polecenia resetującego pojedynczy panel.

W systemach macOS i Linux można też przeciągnąć panel lub dokument do okna pływającego, przesuwać to okno za jego jedyną kartę i ponownie je zadokować, także w innym oknie pływającym. W systemie Linux z Waylandem program nie może wybierać, gdzie znajdują się jego okna. Dlatego pływający panel otwiera się ponownie w miejscu wybranym przez system; jego rozmiar, dokowanie i autoukrywanie są zachowywane.

Po zamknięciu ostatniej karty w grupie lub oknie aktywny staje się dokument używany wcześniej, więc polecenia menu **Okna** pozostają dostępne.

## Układy {#layouts}

Układ to rozmieszczenie paneli zapisane pod nazwą. Układy są w menu **Okna** OpenDevelop 6.0:

| Element menu | Działanie |
|---|---|
| **Zapisz układ okien...** | Zapisuje obecne rozmieszczenie pod wpisaną nazwą. |
| **Zastosuj układ okien** | Podmenu. Wymienia **Domyślny układ**, **Układ dekompilatora** i **Tylko dokumenty**, a następnie zapisane przez Ciebie układy. |
| **Zarządzaj układami okien...** | Otwiera okno dla zapisanych układów. |
| **Resetuj układ okien** | Wraca do standardowego rozmieszczenia. |

Od wersji 6.0.1, aby odzyskać własny układ po **Tylko dokumenty** lub zapisanym układzie, wybierz ponownie zaznaczony układ. Zmiany wprowadzone w panelach w międzyczasie zostaną utracone.

W tej wersji nie ma starszej listy na pasku narzędzi z napisem **Default layout** ani pozycji **&lt;Edit&gt;** z oknem **Edit layouts**.

Te kroki wypróbowano w testowej wersji 6.0.0 w macOS przez automatyzację środowiska IDE, która robi to, co elementy menu, bez ich okien. Nie otworzyłem myszą **Zapisz układ okien...**, **Zarządzaj układami okien...** ani podmenu **Zastosuj układ okien**; nazwy w podmenu pochodzą z listy menu automatyzacji:

- Przy otwartych panelach Projekty, Właściwości i Lista zadań zapisałem układ jako `Mine`. Potem ukryłem wszystkie panele. Okno pokazywało tylko paski narzędzi i obszar edytora. Zastosowanie `Mine` przywróciło trzy panele na swoje miejsca.
- **Tylko dokumenty** tak samo ukryło wszystkie panele.
- Zmiana nazwy układu i jego usunięcie działały, a zapisana lista się do tego dostosowała. Zastosowanie nazwy, która nie istnieje, zgłosiło niepowodzenie i niczego nie zmieniło.
- **Resetuj układ okien** przywróciło karty Projekty, Testy jednostkowe i Narzędzia po lewej, panel Właściwości po prawej i pozostawiło Listę zadań na dole, jak w Domyślnym układzie. Otwarty panel Lista zadań pozostał otwarty.

Więcej z tej samej wersji:

- Zapisany przeze mnie układ był nadal wymieniony po zamknięciu środowiska IDE i ponownym uruchomieniu z tym samym folderem ustawień, a jego zastosowanie zgłosiło powodzenie.
- Przełączenie na **Układ dekompilatora** umieściło karty Projekty, Przybornik i Testy jednostkowe po lewej, panel Szukaj nad edytorem, karty Właściwości i Czat po prawej, a panele Analizuj, Lista błędów, Dane wyjściowe i Lista zadań na dole.
- Debugowałem mały program konsolowy do punktu przerwania. Podczas sesji aktywny układ nazywał się Debug, a po zatrzymaniu sesji znów był Default.

Czego nie wypróbowałem: otwierania myszą **Zapisz układ okien...** i **Zarządzaj układami okien...**. Gdy uruchomiłem te polecenia z automatyzacji środowiska IDE, żadne okno się nie pojawiło, więc nie widziałem, jak wyglądają. Same menu to wyskakujące okna, których moje narzędzie testowe nie potrafi klikać.

## Pełny ekran {#full-screen}

**Widok > Pełny ekran** sprawia, że okno zajmuje cały główny ekran bez ramki. Wybierz to ponownie, aby wyjść. Nie ma skrótu. Wynika to ze źródeł; nie sprawdzono, jak to wygląda w macOS.

## Gdzie przechowywane są układy {#where-layouts-are-stored}

Zapisane układy to pliki w folderze `layouts/saved` folderu ustawień. Jeden plik, `Index.xml`, je wymienia, a każdy układ to plik z wygenerowaną nazwą, taką jak `27bb7569974c484eadfeae97ace0019a.xml`. Wbudowane rozmieszczenie to `layouts/Default.xml`.

| System | Folder ustawień |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Obejrzałem pliki tylko w folderze ustawień testowego uruchomienia w macOS; foldery dla Windows i Linux pochodzą ze źródeł. Opcja startowa `-configdir:<folder>` przenosi cały folder ustawień.
