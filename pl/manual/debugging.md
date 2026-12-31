---
description: Debugowanie programu .NET w OpenDevelop. Punkty przerwania, krokowanie, zmienne, śledzenie wyrażeń, dołączanie do procesu i profile uruchamiania, ze skrótami klawiszowymi.
---

# Debugowanie

Na tej stronie używany jest mały program. Aby wykonywać opisane czynności, utwórz aplikację konsolową zgodnie ze stroną [Twój pierwszy projekt](first-project.md) i zastąp zawartość pliku `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Naucz się C#](walkthroughs/learn-csharp.md), [Twój pierwszy program konsolowy](walkthroughs/first-console-program.md), [Napisz program w TypeScript](walkthroughs/first-node-program.md), [Zaawansowane debugowanie](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Zatrzymywanie w wierszu {#stop-at-a-line}

1. Kliknij margines po lewej stronie wiersza `total += i;` albo ustaw kursor w tym wierszu i naciśnij F9. Punkt przerwania jest oznaczony czerwonym znacznikiem.
2. Naciśnij F5. Program uruchomi się i zatrzyma przed wykonaniem tego wiersza.
3. Spójrz na panel **Zmienne lokalne**: `total` ma wartość 0, a `i` wartość 1.
   ![Program jest zatrzymany w punkcie przerwania, a panel pokazuje zmienne](../../manual/images/debugging.png)

4. Naciśnij F10, aby wykonać ten wiersz. `total` zmieni się na 1.
5. Naciśnij F5, aby kontynuować do ponownego osiągnięcia punktu przerwania, albo Shift+F5, aby zakończyć program.

## Polecenia {#commands}

| Aby to zrobić | Polecenie | Skrót |
|---|---|---|
| Uruchomić w debugerze | **Debugowanie > Uruchom** | F5 |
| Uruchomić bez debugera | **Debugowanie > Uruchom bez debugera** | Ctrl+F5 (Alt+F5 w systemie macOS) |
| Ustawić lub usunąć punkt przerwania | **Debugowanie > Przełącz punkt przerwania** | F9 |
| Wykonać wiersz | **Debugowanie > Przekrocz** | F10 |
| Wejść do wywoływanej metody | **Debugowanie > Wkrocz** | F11 |
| Dokończyć metodę i zatrzymać się w metodzie wywołującej | **Debugowanie > Wyjdź** | Shift+F11 |
| Wykonać program do następnego punktu przerwania | **Debugowanie > Kontynuuj debugowanie** | F5 |
| Zatrzymać działający program w bieżącym miejscu | **Debugowanie > Przerwij** | |
| Zakończyć program | **Debugowanie > Zatrzymaj proces** | Shift+F5 |
| Zakończyć debugowanie, pozostawiając program uruchomiony | **Debugowanie > Odłącz** | |

Gdy program jest zatrzymany, menu kontekstowe edytora zawiera także polecenia **Uruchom do kursora** i **Ustaw bieżącą instrukcję**.

Od wersji 6.0.1 klawisze Ctrl+F10 (Cmd+F10 w systemie macOS) podczas debugowania uruchamiają program do wiersza z kursorem. Również od wersji 6.0.1 dokumenty we własnych oknach i grupy kart pozostają na swoich miejscach, gdy debugowanie się rozpoczyna lub kończy, a fokus klawiatury wraca do dokumentu.

## Punkty przerwania o większych możliwościach {#breakpoints-that-do-more}

Kliknij punkt przerwania prawym przyciskiem myszy, aby zmienić, kiedy zatrzymuje program:

- **Warunkowy**: tylko wtedy, gdy wyrażenie jest prawdziwe, na przykład `i == 2`.
- **Liczba trafień**: tylko wtedy, gdy wiersz został osiągnięty określoną liczbę razy. Wpisz `5`, `>=5` lub `%3`, aby zatrzymywać się co trzeci raz.
- **Rejestruj**: nie zatrzymuj programu, tylko zapisz komunikat w danych wyjściowych.

Panel **Punkty przerwania** zawiera listę wszystkich punktów przerwania. Możesz tam wyłączyć punkt przerwania bez jego utraty.

## Podgląd programu {#look-at-the-program}

Te panele znajdują się w menu **Widok > Debugowanie**:

| Panel | Co pokazuje |
|---|---|
| **Zmienne lokalne** | Zmienne bieżącej metody |
| **Śledzenie** | Wyrażenia, które wprowadzisz |
| **Stos wywołań** | Wywołania, które doprowadziły do bieżącego wiersza; kliknij wywołanie dwukrotnie, aby do niego przejść |
| **Wątki** | Wątki programu |
| **Konsola** | Oblicza wyrażenie, które wpiszesz |
| **Załadowane moduły** | Załadowane zestawy |

## Wybór tego, co uruchamia F5 {#choose-what-f5-starts}

F5 uruchamia projekt startowy, który ustawia się poleceniem **Projekt > Ustaw jako projekt startowy**. Lista na pasku narzędzi debugowania zawiera profile z pliku `Properties/launchSettings.json` tego projektu, które określają argumenty, zmienne środowiskowe i adresy URL. W projekcie przeznaczonym dla kilku platform lista decyduje także o tym, która z nich jest uruchamiana.

Folder, który [otwierasz bez rozwiązania](projects.md#open-a-folder), można debugować za pomocą jego pliku `.vscode/launch.json`. Wypróbowano jedną konfigurację `node`: przycisk **Uruchom** na pasku narzędzi uruchomił program z jego argumentami `args`, a program zatrzymał się w punkcie przerwania. Wymaga to Node.js. Innych typów konfiguracji nie wypróbowano.

## Debugowanie programu, który już działa {#debug-something-that-already-runs}

Polecenie **Debugowanie > Dołącz do procesu** łączy debuger z działającym programem .NET. Polecenie **Debugowanie > Debuguj plik wykonywalny** uruchamia program, który nie należy do rozwiązania. Do procesu możesz dołączyć także wtedy, gdy debugujesz już inny program.

Aby zakończyć debugowanie, wybierz jedno z tych poleceń:

| Polecenie | Program, do którego dołączono debuger | Program uruchomiony przez OpenDevelop |
|---|---|---|
| **Debugowanie > Zatrzymaj proces** | Działa dalej | Kończy się |
| **Debugowanie > Odłącz** | Działa dalej | Działa dalej |

Oba polecenia dotyczą wszystkich debugowanych programów. Program, do którego dołączono debuger, działa dalej także po zamknięciu OpenDevelop. Oba polecenia wypróbowano w systemie macOS z aplikacjami konsolowymi, ale nie w systemie Windows ani Linux; nie wypróbowano też zamykania OpenDevelop.

Polecenie **Debugowanie > Ponownie dołącz do procesu** dołącza debuger jeszcze raz do ostatniego programu, także gdy w międzyczasie uruchomiono go ponownie. Wypróbowano je z aplikacją konsolową w systemie macOS.

## Debugowanie kilku programów {#debug-several-programs}

Debuger może debugować więcej niż jeden program naraz, na przykład kilka [projektów startowych](projects.md#the-startup-project), usługi aplikacji [Aspire](aspire.md) lub proces, do którego dołączasz podczas debugowania. Gdy jeden program się zatrzyma, pozostałe też są wstrzymywane, a polecenie **Kontynuuj** wznawia wszystkie. Aby pozostałe programy działały dalej, wyczyść pole wyboru **Przerwij wszystkie programy, gdy jeden z nich się zatrzyma** na stronie **Narzędzia > Opcje > Debugowanie**. Tego wstrzymywania nie wypróbowano.

Panele debugera, polecenie **Kontynuuj** i polecenia krokowania dotyczą jednego programu. Aby go wybrać, użyj listy procesów na pasku narzędzi debugowania albo kliknij go dwukrotnie w oknie **Procesy**. Jeśli inny program zatrzyma się, gdy oglądasz już zatrzymany program, środowisko IDE pokaże go, gdy wznowisz działanie.

Polecenie **Zatrzymaj** kończy debugowanie wszystkich programów. Te, do których dołączono debuger, działają dalej.

Wypróbowano dwa projekty startowe i dwie usługi aplikacji Aspire w systemie macOS z procesorem Apple, za pomocą automatyzacji środowiska IDE: oba programy były na liście, każdy można było wybrać, a polecenie **Zatrzymaj** je zakończyło. Dołączono także do drugiego programu: polecenie **Zatrzymaj** zakończyło program uruchomiony przez środowisko IDE, a program, do którego dołączono debuger, działał dalej. Nie wypróbowano sytuacji, w której inny program zatrzymuje się podczas oglądania zatrzymanego programu.

## Wchodzenie do kodu pakietu {#step-into-a-package}

Debuger może otworzyć kod źródłowy pakietu NuGet za pomocą SourceLink, jeśli pakiet zawiera informację o tym, gdzie znajduje się jego kod źródłowy. Kod jest pobierany, gdy wejdziesz krokiem do pakietu lub wybierzesz jedną z jego ramek. Nie wypróbowano tego.

## Debugowanie kodu bez kodu źródłowego {#decompiled-code}

Bibliotekę możesz debugować bez jej kodu źródłowego. OpenDevelop dekompiluje ją do C#.

1. Wstrzymaj program, na przykład w punkcie przerwania.
2. Okno **Stos wywołań** pomija ramki bibliotek. Kliknij w nim prawym przyciskiem myszy i wybierz polecenie **Pokaż kod zewnętrzny**. Zdekompilowana ramka, w której program się zatrzymał, jest zawsze na liście.
3. Kliknij dwukrotnie ramkę biblioteki. Zdekompilowany plik otworzy się na wykonywanej instrukcji.
4. Ustaw w tym pliku punkty przerwania, obejrzyj zmienne lokalne lub wykonuj kroki.

Karta ma kłódkę i napis **[zdekompilowane]** po nazwie, a biblioteka pojawia się w panelu **Projekty**. Kod możesz czytać, ale nie możesz go zmieniać. Punkty przerwania działają także po ponownym uruchomieniu programu. Gdy debuger znajdzie oryginalne symbole i kod źródłowy biblioteki, pokazuje je i nie dekompiluje kodu.

Możesz także kliknąć bibliotekę prawym przyciskiem myszy w oknie **Załadowane moduły** i wybrać polecenie **Otwórz zdekompilowany kod**. Zobacz stronę [Czytanie zestawu bez kodu źródłowego](assemblies.md).

Polecenie **Wkrocz** wchodzi do kodu biblioteki tylko wtedy, gdy opcja **Używaj funkcji "Tylko mój kod" podczas krokowania** na stronie **Narzędzia > Opcje > Debugowanie** jest wyłączona. Domyślnie jest włączona i wtedy polecenie **Wkrocz** pozostaje w Twoim kodzie. Gdy opcja jest wyłączona, debuger zatrzymuje się także w małych metodach pomocniczych .NET; polecenie **Wyjdź** pozwala z nich wrócić.

Duża biblioteka wymaga czasu przy pierwszym użyciu: podstawowa biblioteka .NET potrzebowała od 20 do 25 sekund na komputerze użytym do testów i ponad dwóch minut na wolnej maszynie wirtualnej. Pasek stanu pokazuje postęp, a przycisk **Anuluj** przerywa pracę. Kod nie jest wtedy dostępny do czasu ponownego rozpoczęcia debugowania.

Jeśli kod się nie otwiera:

- Opcja **Dekompiluj kod bez symboli podczas debugowania** na stronie **Narzędzia > Opcje > Dekompilator** może być wyłączona. Informuje o tym wtedy pasek stanu.
- Niektóre biblioteki nie mają wpisu katalogu debugowania i OpenDevelop nie może utworzyć dla nich symboli. Informuje o tym panel **Dane wyjściowe**.

Na potrzeby tego podręcznika wypróbowano to w systemach macOS i Linux, a deweloperzy wypróbowali to w systemie Windows, z bibliotekami .NET i Newtonsoft.Json.

## Jednoczesne debugowanie C# i C++ {#native-code}

W systemie Windows x64 jedna sesja debugowania może obejmować program C# i wywoływane przez niego biblioteki C++.

1. Zbuduj bibliotekę C++ z informacjami debugowania i zachowaj jej plik `.pdb`.
2. Otwórz opcje projektu C# poleceniem **Projekt > Opcje projektu**. Na stronie **Debugowanie** zaznacz opcję **Debuguj także kod natywny (C++, w systemie Windows x64)**. Domyślnie jest wyłączona.
3. Ustaw punkty przerwania w plikach `.cs` i `.cpp` i naciśnij F5.

Okno **Stos wywołań** pokazuje wtedy wywołania obu języków na jednej liście. Zmienne lokalne i parametry funkcji C++ są pokazywane wraz ze swoimi strukturami, a polecenia **Wkrocz**, **Przekrocz** i **Wyjdź** przechodzą z C# do C++ i z powrotem.

Ta opcja to właściwość `EnableUnmanagedDebugging` projektu. Aby włączyć ją tylko dla jednego profilu uruchamiania, wpisz w pliku `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Ograniczenia:

- Funkcja działa tylko w systemie Windows x64. W innych systemach debugowany jest tylko kod C#.
- Jest przeznaczona dla programów uruchamianych klawiszem F5, a nie dla polecenia **Dołącz do procesu**.
- Wartości zmiennych C++ możesz oglądać, ale nie możesz ich zmieniać. Śledzone wyrażenie może zawierać tylko nazwy zmiennych, składowych i elementów, na przykład `a.b->c[1]`.
- Punkt przerwania w kodzie C++ nie może mieć warunku.
- Hot Reload jest wyłączony. Informują o tym dane wyjściowe **Debugowanie**.
- Program kończy się, gdy zatrzymasz debugowanie. Nie można odłączyć od niego debugera.
- Kod C++ bez symboli nie ma kodu źródłowego, w którym można się zatrzymać.

Biblioteki C++/CLI, budowane z opcją `/clr`, nie potrzebują tej opcji: ich kod zarządzany jest debugowany tak jak C#.

Deweloperzy wypróbowali to w środowisku IDE w systemie Windows x64, z testową wersją 6.0.0 i dostarczanym z nią debugerem. Na potrzeby tego podręcznika nie wypróbowano tego.

Informacje o otwieraniu i budowaniu także biblioteki C++ w OpenDevelop zawiera strona [Projekty C++](cpp-projects.md).

## Zmienianie kodu podczas działania programu {#change-code-while-it-runs}

Polecenie **Debugowanie > Uruchom Hot Reload** uruchamia program z Hot Reload, jeśli ten rodzaj projektu to obsługuje. Edytuj kod, a potem wybierz polecenie **Debugowanie > Zastosuj zmiany Hot Reload**. Na stronie **Narzędzia > Opcje > Debugowanie > Ogólne** możesz włączyć stosowanie zmian przy każdym zapisie. Hot Reload jest wyłączony, gdy [debugujesz także kod C++](#native-code).

Hot Reload dla C# działa także po użyciu polecenia **Debugowanie > Dołącz do procesu**, jeśli program uruchomiono ze zmienną środowiskową `DOTNET_MODIFIABLE_ASSEMBLIES=debug` i jest to kompilacja z folderu wyjściowego Twojego projektu. Wypróbowano to w systemie macOS z aplikacją konsolową: zastosowana została zmiana, której nie zapisano. W systemie Linux jeszcze tego nie uruchamiano. Gdy program nie może przyjąć zmian, na przykład dlatego, że brakuje tej zmiennej, dane wyjściowe **Debugowanie** zawierają wiersz, który zaczyna się od „No Hot Reload:” i podaje przyczynę. Informacje o kontenerach zawiera sekcja [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Więcej okien i poleceń {#more-debugger-windows}

Tę część wypróbowano w testowej wersji 6.0.0 w systemie macOS z procesorem Apple, z małą aplikacją konsolową, za pomocą automatyzacji środowiska IDE. To, czego nie wypróbowano, jest zaznaczone. Własne testy projektu dla tych funkcji działają w systemach Windows i macOS. W systemie Linux sprawdzane jest tylko podstawowe debugowanie.

**Więcej okien.** Nowe są okna **Automatyczne**, **Stosy równoległe**, **Pamięć**, **Rejestry** i **Dezasemblacja**. Okno **Szybki podgląd** (Shift+F9) oblicza wyrażenie i śledzi je podczas krokowania. W oknie **Wątki** możesz zamrażać i przełączać wątki oraz oznaczać te, które chcesz później odnaleźć; oznaczania nie wypróbowano.

- Okno **Zadania** zawiera listę niezakończonych zadań programu: metod `async`, które czekają na `await`, i zadań wykonywanych przez wątki. Lista u góry okna **Stosy równoległe** przełącza między wątkami a zadaniami.
- Okno **Równoległy podgląd wyrażeń** pokazuje wartości Twoich wyrażeń w każdym wywołaniu bieżącej metody, we wszystkich wątkach.
- Okno **Eksplorator śladu stosu** przyjmuje wklejony ślad stosu, na przykład z dziennika. Kliknij wiersz dwukrotnie, aby przejść do jego kodu w otwartym rozwiązaniu. Ścieżka z innego komputera jest dopasowywana według nazwy pliku.
- Okna **Drzewo wizualne na żywo** i **Eksplorator właściwości na żywo** pokazują elementy działającego programu WPF i ich właściwości. Uruchom program z Hot Reload. Polecenie **Wybierz element** pozwala kliknąć element w programie, aby odnaleźć go w drzewie, gdzie możesz też zmienić wartość lokalną. Gdy program jest wstrzymany, okna nie pokazują niczego nowego. Tych dwóch okien nie wypróbowano.

  Od wersji 6.0.1 po wskazaniu plakietki Hot Reload na pasku tytułu uruchomionego programu pojawiają się dwa przyciski do nich. **Drzewo wizualne na żywo** przenosi IDE na pierwszy plan z tym oknem, a **Wybierz element** rozpoczyna lub kończy wskazywanie elementu.

Okno **Rejestry** zawiera także rejestry wektorowe i rejestry sterujące operacji zmiennoprzecinkowych: od `V0` do `V31` w architekturze ARM64 i od `XMM0` do `XMM15` w architekturze x64. Program 32-bitowy x86 ich nie ma. Są widoczne tylko wtedy, gdy zaznaczona jest górna ramka stosu wywołań. Etykietka narzędzia rejestru wektorowego odczytuje go jako wartości double, float i całkowite. W systemie macOS z procesorem Apple widoczne były rejestry od `V0` do `V31`; architektury x64 nie wypróbowano.

**Programy konsolowe w terminalu.** Debugowany program konsolowy działa w panelu **Terminal**, gdzie możesz wpisywać jego dane wejściowe. Panel pozostaje na wierzchu podczas debugowania i po zakończeniu programu. Aby dane wyjściowe trafiały zamiast tego do danych wyjściowych **Debugowanie**, wyłącz opcję **Uruchamiaj programy konsolowe w oknie Terminal, które przyjmuje ich dane** na stronie **Narzędzia > Opcje > Debugowanie**. Jeśli programu nie udało się uruchomić, na wierzchu pojawiają się dane wyjściowe **Debugowanie** z podaną przyczyną. Programu, którego nie można uruchomić, nie wypróbowano.

W systemach macOS i Linux program konsolowy uruchomiony bez debugera (Ctrl+F5, w systemie macOS Alt+F5) również działa w panelu **Terminal**, zgodnie z tą samą opcją. W systemie Windows zachowuje własne okno konsoli. Polecenie **Zatrzymaj proces** (Shift+F5) nie jest dostępne dla takiego programu: naciśnij Ctrl+C na jego karcie lub zamknij kartę.

**Zmiana wartości.** W oknie **Zmienne lokalne** nadaj zmiennej lokalnej nową wartość. Możesz tam także zmieniać składowe i elementy tablicy w rozwiniętej wartości. Zmieniania ich w oknach **Śledzenie** i **Szybki podgląd** oraz w etykietce narzędzia nie wypróbowano.

**Wyszukiwanie wartości.** Okna **Zmienne lokalne**, **Automatyczne** i **Śledzenie** mają pasek wyszukiwania, który szuka nazwy, wartości lub typu, także wewnątrz rozwiniętych wartości. Jest ukryty, dopóki go nie potrzebujesz: naciśnij Ctrl+F (Cmd+F w systemie macOS) w panelu albo kliknij prawym przyciskiem myszy obok wierszy i wybierz polecenie **Znajdź**. Klawisz Escape zamyka pasek i znów pokazuje wszystkie wartości. Polecenie **Pokaż wartości szesnastkowo** w menu kontekstowym wartości zmienia sposób wyświetlania wszystkich liczb.

**Kolekcje.** Wizualizator listy lub tablicy pokazuje jeden wiersz dla każdego elementu i jedną kolumnę dla każdej jego składowej. Wiersze możesz filtrować, sortować i eksportować do pliku CSV. Nie wypróbowano tego.

**Punkty przerwania o większych możliwościach.** Kliknij punkt przerwania prawym przyciskiem myszy, aby ustawić go jako **Tymczasowy**, czyli usuwany po zatrzymaniu programu, ograniczyć go do wątku lub procesu za pomocą opcji **Filtr** albo za pomocą opcji **Czekaj na** uzależnić go od innego punktu przerwania. Nadaj punktom przerwania **Etykiety**, aby pogrupować je w oknie **Punkty przerwania**. Pole wyboru grupy włącza lub wyłącza wszystkie jej punkty przerwania. Polecenia **Eksportuj punkty przerwania** i **Importuj punkty przerwania** zapisują je do pliku i odczytują z niego. Opcji **Filtr** i **Czekaj na** nie wypróbowano.

**Poruszanie się po programie.** Polecenie **Wymuś uruchomienie do kursora** przechodzi do wiersza z kursorem i ignoruje punkty przerwania po drodze. Polecenie **Pokaż następną instrukcję** wraca do instrukcji, która zostanie wykonana jako następna, gdy oglądasz inny kod. Pasek narzędzi **Debugowanie** zawiera listy wątków i ramek stosu, gdy program jest wstrzymany. Z tych trzech funkcji wypróbowano tylko pierwszą.

**Drugie wystąpienie.** Polecenie **Debugowanie > Uruchom nowe wystąpienie** w menu kontekstowym projektu uruchamia go ponownie obok programów, które już debugujesz.

**Generatory źródeł.** Projekt generatora lub analizatora z profilem uruchamiania `DebugRoslynComponent` uruchamia się klawiszem F5, a jego punkty przerwania zatrzymują program. Nie wypróbowano tego.

**Punkty przerwania i krokowanie.** Punkt przerwania funkcji zatrzymuje program w metodzie o podanej nazwie: **Debugowanie > Nowy punkt przerwania funkcji**. Punkt migawki zapisuje zmienne w oknie **Migawki** bez zatrzymywania programu. Polecenie **Debugowanie > Wkrocz do określonego wywołania** wyświetla listę wywołań w wierszu, z której wybierasz to, do którego chcesz wejść. Funkcja **Run to Click** pokazuje strzałkę obok wiersza, gdy program jest wstrzymany, a kliknięcie uruchamia program do tego wiersza. Nie wypróbowano opcji, która wstrzymuje pozostałe wątki podczas krokowania.

**W edytorze.** Gdy program jest wstrzymany, wartości zmiennych pojawiają się w małych kolorowych dymkach za wierszami, które ich używają: szaroniebieskich dla wartości, pomarańczowych dla wartości zmienionej od ostatniego zatrzymania i jasnozielonych dla czasu trwania kroku. Wartość, która nie mieści się w szerokości edytora, jest skracana lub pomijana, więc szerszy edytor pokazuje więcej. Aby wyłączyć wartości, wyczyść pole wyboru **Pokazuj wartości zmiennych na końcu wierszy podczas debugowania** na stronie **Narzędzia > Opcje > Debugowanie**.

PerfTips pokazują, ile trwał krok, a etykietkę danych można przypiąć do jej wiersza. Ciągi JSON mają wizualizator, który pokazuje je jako drzewo. Wizualizatorów HTML i obrazów nie wypróbowano.

**Wyjątki.** Gdy wyjątek zatrzyma program, karta pod wierszem pokazuje jego typ i komunikat, zamiast okna z monitem.

**Biblioteki.** Debuger szuka oryginalnych symboli biblioteki w Twoich folderach symboli oraz, jeśli to włączysz, na serwerach symboli. Pokazuje oryginalny kod źródłowy, a dopiero gdy go nie ma, przechodzi do [dekompilacji](#decompiled-code). Wypróbowano to z Newtonsoft.Json. Pokazywany jest także kod źródłowy osadzony w pliku PDB; tego nie wypróbowano.

**Zrzuty pamięci.** Polecenie **Debugowanie > Debuguj zrzut pamięci** otwiera plik zrzutu, dzięki czemu możesz odczytać jego wątki, stosy i zmienne. Zrzut musi pochodzić z tego samego systemu operacyjnego i tej samej architektury co środowisko IDE. Otwarto zrzut, który środowisko uruchomieniowe .NET zapisało po awarii programu (`DOTNET_DbgEnableMiniDump=1`), i zrzut zapisany w punkcie przerwania poleceniem **Debugowanie > Zapisz zrzut jako**.

**Tylko mój kod.** Opcja na stronie **Narzędzia > Opcje > Debugowanie** jest początkowo włączona. Gdy jest wyłączona, polecenie **Wkrocz** wchodzi [do bibliotek](#decompiled-code).

## Jeśli program nie zatrzymuje się w punkcie przerwania {#if-a-breakpoint-is-not-hit}

- Zbuduj konfigurację Debug. Kod w konfiguracji Release jest optymalizowany, więc dany wiersz może już nie istnieć jako osobny.
- Zbuduj program ponownie, jeśli kod zmienił się od ostatniego budowania.
