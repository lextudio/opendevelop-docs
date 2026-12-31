# Czytanie zestawu bez jego kodu źródłowego {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop pokazuje skompilowany program lub bibliotekę .NET jako kod C#. Użyj tego, aby zobaczyć, jak działa używana biblioteka, albo zajrzeć do zbudowanego przez siebie programu. Dekompilatorem jest silnik [ILSpy](https://github.com/icsharpcode/ILSpy).

Zestaw otwiera się jako projekt tylko do odczytu w panelu **Projekty**. Panelu **Zestawy** z wcześniejszych wersji już nie ma. Inne funkcje dekompilatora, takie jak **Analizuj**, tabele metadanych i porównywanie, opisuje strona [Używanie OpenDevelop zamiast ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Zajrzyj do kodu bez jego źródeł](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Otwieranie zestawu {#open-an-assembly}

1. Wybierz polecenie **Plik > Otwórz > Zestaw...**.
2. Wskaż jeden lub kilka plików `.dll` lub `.exe`, pakiet NuGet (`.nupkg`) albo program opublikowany jako pojedynczy plik.

Nie potrzebujesz do tego rozwiązania. Jeśli jakieś jest otwarte, zestaw pojawi się obok jego projektów.

Pakiet może zawierać tę samą bibliotekę dla kilku wersji .NET. OpenDevelop pyta wtedy o **Zestawy do otwarcia**, a ten dla najnowszej wersji .NET jest już zaznaczony. Jeśli otworzysz dwa z nich, oba mają w panelu **Projekty** tę samą nazwę; pierwsze wiersze każdego pliku mówią, z którego pochodzi.

### Inne sposoby {#other-ways-in}

- **Plik > Otwórz > Otwórz z uruchomionego procesu...** wymienia programy .NET działające na Twoim koncie. Zaznacz jeden, aby zobaczyć jego zestawy, a potem dodaj te, których chcesz, albo wybierz **Dodaj zestaw wejściowy**.
- **Plik > Otwórz > Otwórz zestaw z GAC...** jest dostępne tylko w Windows.
- **Przejdź do definicji** na typie lub składowej z biblioteki otwiera jej kod, gdy nie ma źródeł.
- Podczas debugowania otwórz ramkę, która nie ma kodu źródłowego. Zobacz [Debugowanie kodu bez źródeł](debugging.md#decompiled-code).

Zestawy otwarte przez Ciebie otwierają się ponownie przy następnym uruchomieniu. Te, które OpenDevelop otworzył dla definicji, nie. Aby zamknąć zestaw, kliknij go prawym przyciskiem myszy w panelu **Projekty** i wybierz **Zamknij**.

## Znajdowanie typu lub składowej {#find-a-type}

Rozwiń zestaw w panelu **Projekty**, aby zobaczyć jego przestrzenie nazw. Rozwiń przestrzeń nazw, aby zobaczyć jej typy, a typ, aby zobaczyć jego składowe. Typ ma też **Typy bazowe**, a jeśli inne typy mogą po nim dziedziczyć, także **Typy pochodne**.

- Kliknij typ lub składową raz, aby zobaczyć, który plik zawiera jej kod. Otworzy się folder **Kod źródłowy**, a ramka oznaczy plik. To, co kliknięto, pozostaje zaznaczone i żaden plik się nie otwiera.
- Kliknij dwukrotnie typ lub składową, aby otworzyć jej kod w odpowiednim wierszu.
- Kliknij prawym przyciskiem myszy i wybierz **Pokaż w kodzie źródłowym**, aby przejść do pliku w panelu. To samo menu zawiera **Analizuj**, **Dekompiluj na nowej karcie** i **Zapisz kod...**.

Folder **Kod źródłowy** zawiera wszystkie pliki C# zestawu, po jednym dla każdego typu, i początkowo jest zwinięty. Plik otwarty w edytorze też jest tam oznaczony.

<a id="the-toolbar"></a>

## Czytanie kodu {#read-the-code}

Otwórz typ lub plik w folderze **Kod źródłowy**. Jego karta ma kłódkę i **[decompiled]** po nazwie. Możesz czytać i kopiować kod, ale nie możesz go zmieniać.

Pierwsze wiersze mówią, skąd pochodzi kod: zestaw i jego wersja, plik lub pakiet oraz wersje silnika dekompilatora i OpenDevelop. Gdy zestaw ma plik PDB, zmienne lokalne zachowują nazwy z jego źródeł.

- **Przejdź do definicji** i **Znajdź odwołania** działają tak jak w Twoim kodzie. **Znajdź odwołania** przechodzi też między Twoim kodem a otwartym zestawem, w obu kierunkach.
- **Znajdź symbole bazowe** i **Znajdź symbole pochodne** wymieniają typy powyżej i poniżej danego typu.
- **Szukaj w dokumentacji Microsoft...** otwiera dokumentację typu lub składowej .NET w przeglądarce internetowej.
- **Pokaż IL** otwiera [IL](ilspy.md#read-il) typu lub metody.

Te elementy znajdują się w menu otwieranym kliknięciem prawym przyciskiem myszy na nazwie. Za pierwszym razem w menu może brakować **Przejdź do definicji**, **Znajdź odwołania** i dwóch następnych, ponieważ OpenDevelop nadal wyszukuje nazwę. Otwórz menu ponownie.

## Zapisywanie jako projekt {#save-as-a-project}

Kliknij zestaw prawym przyciskiem myszy w panelu **Projekty**, wybierz **Zapisz jako projekt C#...** i wskaż folder. OpenDevelop utworzy w nim folder o nazwie zestawu. Jeśli ten folder istnieje i nie jest pusty, nic nie zostanie zapisane. Aby zapisać kilka zestawów razem, zaznacz je i wybierz **Zapisz jako rozwiązanie...**.

Komunikat podaje, ilu części nie udało się zdekompilować. Zapisywane są też zasoby, a skompilowany XAML znów staje się plikami `.xaml`.

Zapisany kod to początek i może nie zbudować się bez zmian. Projekt biblioteki .NET Standard może odwoływać się do plików środowiska uruchomieniowego .NET na Twoim komputerze. Jeśli się nie buduje, zastąp te odwołania pakietami NuGet, których używa biblioteka.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Opcje {#options}

**Narzędzia > Opcje > Dekompilator** ustawia wersję C# i styl kodu. Po wybraniu **OK** otwarte zestawy są dekompilowane ponownie. Zobacz [opcje dekompilatora](ilspy.md#options).

Wyczyść opcję **Dekompiluj kod bez symboli podczas debugowania**, jeśli nie chcesz zdekompilowanego kodu w sesji debugowania.

## Wypróbowane i niewypróbowane {#tried-and-not-tried}

Wypróbowałem te kroki w systemach macOS i Linux z Newtonsoft.Json, Serilog, bibliotekami .NET i własnymi programami, głównie przez automatyzację środowiska IDE. W Windows programiści wypróbowali otwieranie z GAC i z uruchomionego procesu.

Typy i składowe w panelu **Projekty** wypróbowałem z Newtonsoft.Json w testowej wersji 6.0.0 w systemie macOS, przez automatyzację, a nie prawdziwą myszą.
