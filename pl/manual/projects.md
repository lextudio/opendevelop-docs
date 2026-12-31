# Projekty i rozwiązania

**Rozwiązanie** grupuje projekty, które należą do siebie, a **projekt** buduje jeden program lub jedną bibliotekę. Panel **Projekty** pokazuje oba w postaci drzewa: rozwiązanie, jego projekty oraz pliki i zależności każdego projektu. Jeśli panel nie jest widoczny, otwórz go z menu **Widok**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Otwórz projekt, który już masz](walkthroughs/open-existing-project.md), [Pracuj z kilkoma projektami](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Otwieranie rozwiązania {#open-a-solution}

Wybierz polecenie **Plik > Otwórz > Projekt/Rozwiązanie** (Ctrl+Shift+O) i wskaż plik rozwiązania (`.sln` lub `.slnx`) albo plik projektu. Plik projektu otwiera się we własnym rozwiązaniu. Tworzenie nowego rozwiązania opisuje strona [Twój pierwszy projekt](first-project.md).

### Gdy OpenDevelop jest już otwarty {#choose-a-window}

Od wersji 6.0.1: jeśli uruchomisz OpenDevelop ponownie z plikami do otwarcia, na przykład z menedżera plików lub z wiersza polecenia, program zapyta, **w którym oknie** je otworzyć. Wybierz jedno z otwartych okien lub **Nowe okno** i kliknij **OK**. **Anuluj** niczego nie otwiera. Rozwiązanie, projekt lub folder zawsze otwiera się we własnym oknie.

## Projekty muszą być w stylu SDK {#sdk-style}

OpenDevelop obsługuje tylko projekty w stylu SDK. Plik takiego projektu podaje nazwę zestawu SDK, zwykle w pierwszym wierszu:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Stary plik projektu ma atrybut `ToolsVersion`, sam importuje pliki takie jak `Microsoft.CSharp.targets` i wymienia każdy plik źródłowy. Często obok niego znajduje się plik `packages.config`. Taki projekt nie jest obsługiwany, nawet jeśli wydaje się częściowo działać. Najpierw go przekonwertuj:

- **Za pomocą narzędzia:** w Visual Studio w systemie Windows poproś agenta modernizacji GitHub Copilot o przekonwertowanie projektów do stylu SDK. Przenosi on także zawartość `packages.config` do odwołań do pakietów. Zobacz sekcję [Konwersja do stylu SDK](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) w dokumentacji firmy Microsoft. Starsze narzędzie .NET Upgrade Assistant jest przestarzałe.
- **Ręcznie:** utwórz nowy projekt tego samego typu i dodaj do niego swoje pliki źródłowe, pakiety i odwołania. Microsoft opisuje [plik projektu](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Tego narzędzia nie wypróbowano.

Wyjątkiem są projekty C++ (`.vcxproj`). Wymagają dodatku i działają tylko w systemie Windows: zobacz stronę [Projekty C++](cpp-projects.md).

## Otwieranie folderu {#open-a-folder}

Polecenie **Plik > Otwórz > Otwórz folder** otwiera folder, który nie potrzebuje rozwiązania. Panel **Projekty** pokazuje wtedy **Widok folderu** z jego plikami, bez `node_modules`, o czym informuje tytuł panelu. Przycisk **Przełącz między rozwiązaniami a dostępnymi widokami** w panelu przechodzi między folderem a znalezionymi w nim rozwiązaniami.

Widok folderu uwzględnia pliki i foldery tworzone, usuwane i zmieniające nazwę w innych programach, więc polecenie **Odśwież** nie jest potrzebne. Sprawdzono to w systemie macOS z procesorem Apple, ale nie w systemie Windows ani Linux.

## Aplikacje C# oparte na pliku {#file-based-apps}

Pojedynczy plik `.cs` z dyrektywami `#:`, który `dotnet run` uruchamia bez projektu, działa w środowisku IDE. Otwórz jego folder, a potem plik: edytor analizuje go jako taki program. Polecenie **Buduj > Buduj aplikację opartą na pliku** buduje go, a polecenie **Buduj > Konwertuj aplikację opartą na pliku na projekt** zapisuje projekt w folderze obok pliku i zachowuje plik.

Plik nie potrzebuje dyrektywy: działa także plik `.cs`, który ma instrukcje najwyższego poziomu lub statyczną metodę `Main`, chyba że w jego folderze lub w folderze nadrzędnym jest projekt C# (`.csproj` lub `.shproj`). Plik należy wtedy do tego projektu.

| Aby to zrobić | Polecenie |
|---|---|
| Debugować plik, z punktami przerwania | F5 albo **Debuguj aplikację opartą na pliku** w menu kontekstowym edytora |
| Uruchomić go w panelu **Terminal** | Ctrl+F5 (Alt+F5 w systemie macOS) albo **Uruchom aplikację opartą na pliku** w menu kontekstowym edytora |

Oba polecenia menu kontekstowego działają także bez otwartego folderu i przy otwartym rozwiązaniu. Gdy rozwiązanie jest otwarte, F5 uruchamia rozwiązanie.

W otwartym folderze F5 i Ctrl+F5 uruchamiają plik w aktywnym edytorze. Jeśli tego pliku nie można uruchomić samodzielnie, szukają innego programu w folderze, na przykład jedynego takiego pliku `.cs` na jego najwyższym poziomie. Jeśli jest ich kilka, OpenDevelop prosi o otwarcie tego, który chcesz uruchomić.

Aby przekazać programowi argumenty lub zmienne środowiskowe, wybierz polecenie **Debugowanie > Ustawienia uruchamiania aplikacji opartej na pliku**. Otwiera ono plik obok programu, na przykład `hello.run.json` dla `hello.cs`. Ustaw w nim `commandLineArgs`. Używają go F5 i Ctrl+F5.

Wypróbowano to z małym programem w testowej wersji 6.0.0 w systemie macOS z procesorem Apple: punkt przerwania, zmienne i dane wyjściowe działały. Argumenty wypróbowano za pomocą automatyzacji środowiska IDE. Systemów Windows i Linux nie wypróbowano.

## Projekty Node {#node-projects}

OpenDevelop ma także projekty Node (`.nodeproj`). W folderze z plikiem `package.json` przycisk **Przełącz między rozwiązaniami a dostępnymi widokami** proponuje utworzenie takiego projektu.

Nowy projekt ładuje się w systemie macOS. Systemów Windows i Linux nie sprawdzono.

## Dodawanie do projektu {#add-to-a-project}

Menu **Projekt** i menu kontekstowe panelu **Projekty** mają te same polecenia **Dodaj**:

| Aby to zrobić | Polecenie |
|---|---|
| Utworzyć projekt w rozwiązaniu | **Dodaj > Nowy projekt** |
| Utworzyć plik z szablonu, na przykład klasę | **Dodaj > Nowy element** |
| Utworzyć pusty plik lub folder | **Dodaj > Nowy plik**, **Dodaj > Nowy folder** |
| Użyć istniejącego pliku lub folderu | **Dodaj > Dodaj istniejący plik**, **Dodaj > Dodaj istniejący folder** |

Niektóre polecenia pojawiają się tylko tam, gdzie mają sens. Na przykład polecenie **Dodaj > Nowy projekt** jest dostępne dla rozwiązania.

Od wersji 6.0.1 **Dodaj > Nowy element** ma szablony **Okno WPF**, **Kontrolka użytkownika WPF**, **Strona WPF** i **Słownik zasobów WPF** oraz **Formularz systemu Windows** i **Kontrolka użytkownika Windows Forms**, w językach C# i Visual Basic. Są na początku listy i pojawiają się tylko w projekcie, który używa WPF lub Windows Forms (`UseWPF` lub `UseWindowsForms`). Nowy plik C# otrzymuje główną przestrzeń nazw projektu, po której następują nazwy jego folderów.

Nowy folder od razu pojawia się w panelu, a jego nazwę wpisujesz w jego wierszu, tak jak przy [zmianie nazwy](#rename).

### Upuszczanie, kopiowanie i przenoszenie plików {#drop-and-paste}

Pliki możesz umieszczać w projekcie za pomocą myszy lub schowka:

- **Z Eksploratora lub Findera:** upuść pliki lub foldery na projekt, folder lub plik w panelu **Projekty** albo skopiuj je tam i wklej w panelu. OpenDevelop skopiuje je do projektu.
- **Wewnątrz panelu:** przeciągnij plik do innego folderu, aby go przenieść. Przytrzymaj Ctrl, aby go skopiować. Plik przeciągnięty do innego projektu jest kopiowany.
- **Za pomocą klawiatury:** w panelu działają Ctrl+X, Ctrl+C i Ctrl+V.

Gdy upuścisz plik na inny plik projektu, OpenDevelop zapyta, gdzie ma go umieścić. Opcja **Pod tym plikiem** sprawia, że należy on do tamtego pliku, tak jak `Form1.Designer.cs` należy do `Form1.cs`. Opcja **Do jego folderu** umieszcza go obok tamtego pliku.

Plik o tej samej nazwie jest zastępowany dopiero po pytaniu. Gdy przenosisz, kopiujesz, wykluczasz, dołączasz lub usuwasz formularz albo okno lub zmieniasz jego nazwę, dotyczy to także jego plików projektanta i zasobów.

Panel pokazuje też każdy plik projektu, na przykład strony Razor, arkusze stylów i obrazy.

Ta sekcja powstała na podstawie kodu źródłowego i informacji o wersji. Opisanych funkcji nie wypróbowano.

Panel uwzględnia pliki, które inny program tworzy lub usuwa w folderze projektu. Możesz także kliknąć prawym przyciskiem myszy w panelu i wybrać polecenie **Odśwież**, aby ponownie wczytać drzewo z dysku.

### Ustawianie sposobu budowania pliku {#file-properties}

Zaznacz plik w panelu **Projekty**. Panel **Właściwości** zawiera następujące ustawienia pliku:

- **Akcja budowania** określa, co podczas budowania dzieje się z plikiem, na przykład `Compile`, `Content`, `Resource` lub `None`. Lista zawiera akcje projektu.
- **Kopiuj do katalogu wyjściowego** określa, czy plik jest kopiowany do folderu programu.
- **Narzędzie niestandardowe** i **Przestrzeń nazw narzędzia niestandardowego** określają narzędzie, które tworzy kod z pliku, tak jak w przypadku [szablonów tekstowych](text-templates.md).

Zmiana jest od razu zapisywana w pliku projektu. Nie dotyczy to projektów C++. Jeszcze tego nie wypróbowano.

## Wyświetlanie typów i składowych pliku {#types-in-a-file}

Plik C# projektu możesz rozwinąć w panelu **Projekty**. Pod nim znajdują się jego typy, a pod typem jego składowe.

- Kliknij dwukrotnie typ lub składową, aby otworzyć plik w odpowiednim wierszu. Jedno kliknięcie tylko zaznacza element.
- Kliknij dwukrotnie sam plik, aby go otworzyć, tak jak dotychczas.
- Klawisz Enter także otwiera zaznaczony plik. Tego klawisza jeszcze nie wypróbowano.

Lista nadąża za edytorem: gdy zmieniasz kod, jest aktualna chwilę po tym, jak przestaniesz pisać. Nie trzeba zapisywać pliku.

Na liście nie ma kodu, który `#if` pomija w bieżącej konfiguracji projektu. Plik zawierający tylko instrukcje najwyższego poziomu nie ma typów do pokazania. Pliki, które należą do siebie, na przykład `Form1.Designer.cs`, pozostają pod swoim plikiem głównym, nad typami.

Wypróbowano to z klasami, rekordami, wyliczeniami i interfejsami w testowej wersji 6.0.0 w systemie macOS z procesorem Apple, za pomocą automatyzacji środowiska IDE. Deweloperzy OpenDevelop wypróbowali to w systemie Windows. Informacje dotyczące skompilowanego zestawu zawiera sekcja [Znajdowanie typu lub składowej](assemblies.md#find-a-type).

## Usuwanie plików {#delete}

Kliknij plik lub folder prawym przyciskiem myszy w panelu **Projekty** i wybierz polecenie **Usuń**. Za pierwszym razem OpenDevelop pyta także, dokąd mają trafiać usunięte pliki: **Przenieś do Kosza** lub **Usuń trwale**. Przycisk **Anuluj** niczego nie usuwa, a pytanie pojawi się znowu następnym razem. W systemach macOS i Linux koszem jest systemowy Kosz (Trash).

OpenDevelop zapamiętuje odpowiedź. Aby ją zmienić, użyj opcji **Używaj kosza przy usuwaniu plików** na stronie **Narzędzia > Opcje > Ogólne > Wczytaj/Zapisz**. Jeśli kosz nie przyjmie pliku, plik pozostaje na swoim miejscu.

W widoku folderu polecenia **Zmień nazwę** i **Usuń** działają dla plików. Menu folderu ich nie zawiera.

Klawisz Delete robi to samo z zaznaczonymi elementami, także z kilkoma plikami naraz. Na komputerze Mac jest to klawisz z napisem „delete”. Folder pozostaje w panelu po usunięciu jego ostatniego pliku.

Przycisk **Pokaż wszystkie pliki** na pasku narzędzi panelu pokazuje także pliki, które nie należą do projektu. Aby dodać taki plik, kliknij go prawym przyciskiem myszy i wybierz polecenie **Dołącz do projektu**. Przycisk oraz polecenie klawisza Delete z ostatnim plikiem folderu wypróbowano w testowej wersji 6.0.0 w systemie macOS za pomocą automatyzacji środowiska IDE. Nie wypróbowano samego klawisza, kilku plików ani polecenia **Dołącz do projektu**.

Polecenie **Usuń** w menu wypróbowano w systemie macOS z procesorem Apple, ale nie w systemie Windows ani Linux.

## Usuwanie z projektu brakującego pliku {#missing-files}

Projekt może zawierać nazwę pliku, którego nie ma już na dysku. Aby usunąć go z projektu, kliknij go prawym przyciskiem myszy w panelu **Projekty** i wybierz polecenie **Usuń** lub **Usuń z projektu**. Polecenie **Usuń** wypróbowano w systemie macOS.

## Odwołania i pakiety {#references-and-packages}

Polecenie **Projekt > Dodaj odwołanie** dodaje inny projekt lub zestaw do zaznaczonego projektu. Polecenie **Projekt > Zarządzaj pakietami** instaluje pakiety NuGet; zobacz stronę [Budowanie](building.md#packages).

## Projekt startowy {#the-startup-project}

Uruchamianie i debugowanie dotyczy **projektu startowego**. Aby go zmienić, kliknij projekt prawym przyciskiem myszy i wybierz polecenie **Ustaw jako projekt startowy**. Gdy rozwiązanie zawiera więcej niż jeden program, kliknij rozwiązanie prawym przyciskiem myszy i wybierz polecenie **Konfiguruj projekty startowe**.

F5 (debugowanie) i Ctrl+F5 (uruchamianie bez debugera) zawsze uruchamiają projekt startowy, niezależnie od tego, co jest zaznaczone w panelu **Projekty**.

W systemie Windows Ctrl+F5 pozostawia okno programu konsolowego otwarte do naciśnięcia klawisza. Nie wypróbowano tego. W systemach macOS i Linux program działa w panelu **Terminal**, chyba że wyłączysz opcję **Uruchamiaj programy konsolowe w oknie Terminal, które przyjmuje ich dane** w **Narzędzia > Opcje > Debugowanie**.

F5 debuguje każdy projekt, dla którego ustawiono **Uruchom**, a nie tylko pierwszy. Polecenie **Zatrzymaj** kończy je wszystkie, a polecenie **Uruchom ponownie** jeszcze raz je wszystkie buduje i uruchamia. Zobacz sekcję [Debugowanie kilku programów](debugging.md#debug-several-programs). W jednym uruchomieniu debugowana jest tylko jedna strona internetowa i jedna aplikacja dla Androida; pozostałe strony otwierają się w zwykłej przeglądarce, a kolejna aplikacja dla Androida działa bez debugera. Dane wyjściowe Debugowanie podają nazwę strony, która nie jest debugowana.

F5 i polecenie **Zatrzymaj** wypróbowano z dwoma projektami konsolowymi w systemie macOS z procesorem Apple, a F5 i Ctrl+F5 z zaznaczonym plikiem lub rozwiązaniem w systemie Windows, w testowych wersjach 6.0.0. Nie wypróbowano polecenia **Uruchom ponownie**, stron internetowych ani aplikacji dla Androida.

Polecenia **Uruchom projekt** i **Uruchom projekt bez debugera** w tym samym menu uruchamiają jeden projekt, niezależnie od tego, który jest projektem startowym.

## Dockerfile i Containerfile {#dockerfile-and-containerfile}

Plik o nazwie `Dockerfile` lub `Containerfile` jest jednym z plików projektu. Inne pliki bez rozszerzenia, na przykład `README` i `Makefile`, nie są.

Plik `Dockerfile`, zapisany w folderze projektu konsolowego poza środowiskiem IDE, pojawił się samoczynnie.

## Projekty udostępnione {#shared-projects}

Projekt udostępniony (`.shproj`) zawiera pliki źródłowe, które inne projekty kompilują jako własne. Sam nie tworzy żadnych danych wyjściowych. OpenDevelop go ładuje: projekt pojawia się w panelu **Projekty** ze swoimi plikami, a projekt, który importuje jego plik `.projitems`, buduje je. Wypróbowano to z projektem konsolowym w systemie macOS; pliki napisano ręcznie, a nie utworzono w środowisku IDE.

## Edytowanie pliku projektu {#edit-the-project-file}

Kliknij projekt prawym przyciskiem myszy i wybierz polecenie **Edytuj plik projektu**, aby zmienić jego plik `.csproj` w edytorze. Polecenie **Projekt > Opcje projektu** otwiera okno z ustawieniami projektu; zobacz sekcję [Opcje projektu](building.md#project-options). Wybierz polecenie **Właściwości**, aby zobaczyć właściwości zaznaczonego elementu.

Od wersji 6.0.1 zmiana pliku importowanego przez projekt, takiego jak `Directory.Build.props`, `Directory.Build.targets` lub `Directory.Packages.props`, zaczyna obowiązywać bez ponownego uruchamiania. Dotyczy to także nowego pliku o jednej z tych nazw oraz zmiany wprowadzonej przez Git lub inny edytor. OpenDevelop sprawdza te pliki, gdy wracasz do jego okna, gdy zapisujesz jeden z nich oraz po poleceniu Git w środowisku IDE. W przypadku zmian z zewnątrz opcja **Wykryj zewnętrzne zmiany w plikach** w **Narzędzia > Opcje > Ogólne > Wczytaj/Zapisz** musi być włączona, tak jak jest domyślnie.

## Znajdowanie plików na dysku {#find-the-files-on-disk}

Kliknij projekt lub plik prawym przyciskiem myszy, aby użyć tych poleceń:

- **Otwórz folder w Eksploratorze** pokazuje folder w Twoim menedżerze plików. Od wersji 6.0.1 w systemie macOS polecenie nazywa się **Otwórz folder w Finderze**, a w systemie Linux **Otwórz folder w menedżerze plików**.
- **Otwórz folder wyjściowy** pokazuje, gdzie podczas budowania zapisywany jest program.
- **Otwórz w terminalu** uruchamia terminal w tym folderze.

Pierwsze dwa polecenia używają menedżera plików Twojego systemu. Nie wypróbowano ich w systemach macOS i Linux.

## Zmiana nazwy {#rename}

Kliknij prawym przyciskiem myszy plik, folder, projekt lub folder rozwiązania w panelu **Projekty** i wybierz polecenie **Zmień nazwę**. F2 robi to samo z zaznaczonym elementem; możesz też zmienić nazwę rozwiązania. Nową nazwę otrzymuje wtedy również jego plik ustawień.

Nową nazwę wpisujesz w wierszu drzewa:

- Bieżąca nazwa jest zaznaczona, a w przypadku pliku tylko część przed pierwszą kropką.
- Klawisz Enter przyjmuje nową nazwę, podobnie jak kliknięcie w innym miejscu. Klawisz Escape zachowuje starą.
- Niedozwolona nazwa jest oznaczana podczas pisania, a pod nią podana jest przyczyna. Klawisz Enter wtedy nie działa. Jeśli opuścisz wiersz, stara nazwa pozostanie, a pasek stanu poda przyczynę.

Wpisywania w tym miejscu jeszcze nie wypróbowano.

Plik otwarty w edytorze pozostaje otwarty pod nową nazwą, wraz z niezapisanymi zmianami. Jeśli nową nazwę ma już inny plik, nic się nie zmienia.

Nową nazwę otrzymuje tylko plik. Informacje o zmienianiu nazwy klasy we wszystkich plikach, które jej używają, zawiera strona [Edytor](editor.md#rename).

W testowych wersjach 6.0.0 zmieniono nazwę rozwiązania, pliku, otwartego pliku z niezapisanymi zmianami i folderu w systemie macOS z procesorem Apple, za pomocą automatyzacji środowiska IDE. Systemu Linux nie wypróbowano.
