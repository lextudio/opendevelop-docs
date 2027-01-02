# Dodatkowe dodatki (wersja zapoznawcza)

Repozytorium [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publikuje dodatki, które nie są dostarczane w pakiecie OpenDevelop. Instaluj je z **Menedżera dodatków**, gdy są potrzebne.

> **Mniejsza stabilność, mniejsze wsparcie.** Te dodatki są mniej stabilne niż dodatki dostarczane z OpenDevelop. Mają też mniejsze wsparcie. Spodziewaj się brakujących części, nieprzetłumaczonych etykiet i funkcji, które nie działają na każdej platformie. Problemy zgłaszaj w [zgłoszeniach OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Instalowanie {#install-them}

OpenDevelop 6.0 od razu ufa `lextudio/opendevelop-addins`. Jego dodatki są wymienione w **Dostępne** w **Narzędzia > Menedżer dodatków**. Pochodzą z wydań GitHub tego repozytorium w postaci plików `.odaddin`.

1. Otwórz **Narzędzia > Menedżer dodatków**.
2. Zaznacz dodatek w **Dostępne** i wybierz **Zainstaluj**. Nie pojawia się okno potwierdzenia.
3. Uruchom ponownie OpenDevelop. Dodatek wczytuje się po ponownym uruchomieniu.

Menedżer oferuje najnowsze wydanie repozytorium. Jeśli nadal pokazuje starsze albo nie pokazuje nowego dodatku, wybierz **Odśwież**: lista może pochodzić z wcześniejszej wizyty.

Bieżące wydanie to `v6.0.2` i działa z OpenDevelop 6.0.0 i nowszymi. Dodaje dziewięć dodatków: Python, PowerShell, debugger Firefox, projektant .NET MAUI, Aspire, Azure Functions, AWS Lambda, Google Cloud i Copilot CLI for Chat. Pozostałe dodatki są takie same jak w `v6.0.1`. Informacje o wydaniach [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) i [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) wymieniają zmiany i znane problemy.

Dodatek, który nie obsługuje Twojego systemu, nie jest instalowany. W macOS **C++ Binding** pokazuje „Cpp Binding cannot be installed here: it supports only windows, and this is macos.” **File Type Registerer** też nie instaluje się w macOS.

29 dodatków z `v6.0.2` to razem około 330 MB do pobrania. Projektant Uno i WinUI to z tego 117 MB, projektant .NET MAUI 87 MB, a Stride Game Studio 70 MB.

## Dodatki {#the-addins}

Zainstalowałem 14 dodatków z `v6.0.1` w OpenDevelop 6.0.1 w macOS (Apple silicon): wszystkie oprócz Profiler, Pokrycie kodu, Container Manager, File Type Registerer, Stride Game Studio i C++ Binding. Wszystkie się wczytały. Tam, gdzie ostatnia kolumna wymienia `v6.0.1`, zaobserwowałem to w tym wydaniu. Reszta pochodzi z wcześniejszych kompilacji testowych i kandydatów do wydania, z macOS, jeśli nie wymieniono innego systemu. W Windows programiści zainstalowali trzy dodatki z wydania `v6.0.0-rc12` za pomocą Menedżera dodatków, w późnej testowej wersji 6.0.0: C++ Binding, Reporting i Workflow Designer. Wszystkie trzy się wczytały. Nieco starsze kompilacje pozostałych też się tam wczytały. W systemie Ubuntu deweloperzy zainstalowali Workflow Designer i Code Coverage za pomocą menedżera dodatków: z Workflow Designer korzystali, także z jego okien dialogowych nad oknem pływającym, a Code Coverage tylko się załadował.

| Dodatek | Działanie | Gdzie go znaleźć | Co zaobserwowano |
|---|---|---|---|
| [Python](python.md) | Uzupełnianie, uruchamianie, debugowanie i testy dla Pythona | Otwórz plik `.py` | Kolorowanie i komunikat o ty |
| [PowerShell](powershell.md) | Uzupełnianie, uruchamianie i debugowanie skryptów | Otwórz plik `.ps1` | Uzupełnianie działa |
| [Debugger Firefox](web-projects.md#debug-in-firefox) | Debuguje strony w Firefox | Konfiguracja `launch.json` typu `firefox` | Jest oferowany dla folderu |
| [Projektant .NET MAUI](maui-designer.md) | Projektuje strony MAUI | Otwórz plik `.xaml` MAUI | Działa, z brakami |
| [Copilot CLI for Chat](chat.md#github-copilot) | Dodaje GitHub Copilot do okna Czat | **Widok > Czat** | Jest na liście agentów |
| HTTP Client | Wysyła żądania z plików `.http` | **Narzędzia > HTTP Client** | Działa |
| Resource Editor | Edytuje pliki `.resx` | Otwórz plik `.resx` | Działa |
| Narzędzia wyrażeń regularnych | Testuje wyrażenia regularne | **Narzędzia > Narzędzia wyrażeń regularnych** | Działa |
| [Hex Editor](#hex-editor) | Pokazuje pliki binarne w postaci szesnastkowej | **Otwórz za pomocą...** na pliku w panelu **Projekty** | Działa |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Projektuje działania Windows Workflow Foundation (CoreWF) | Otwórz plik `.xaml` przepływu pracy | Działa |
| MewUI Designer | Projektuje okna Aprillz.MewUI | Otwórz plik `.mxaml` | Działa |
| [GTK Designer](#gtk-designer) | Projektuje okna dla GTK 4 | Otwórz plik `.ui` dla GTK 4 | Działa w Windows; `v6.0.1` także w macOS |
| [Projektant Uno i WinUI](#uno-and-winui-designer) | Projektuje XAML dla Uno Platform i WinUI | Otwórz plik `.xaml` takiego projektu | Nowość w `v6.0.1` |
| Diagram klas | Rysuje typy projektu | **Diagram klas** w menu kontekstowym projektu | Działa, z brakami |
| Profiler | Rejestruje profile CPU i alokacji | **Analiza > Profiler** | Działa, z brakami |
| Pokrycie kodu | Pokazuje, który kod wykonały testy | **Analiza > Test > Uruchom wszystkie testy z pokryciem kodu** | Działa, z brakami |
| Container Manager | Wymienia kontenery i obrazy | **Widok > Kontenery** | Częściowo |
| [Google Cloud](google-cloud.md) | Pokazuje `gcloud`, usługi i dzienniki Cloud Run oraz wdraża w Cloud Run | **Narzędzia > Google Cloud...** | Otwiera się |
| [AWS Lambda](aws-lambda.md) | Pokazuje `aws`, funkcje i dzienniki Lambda oraz wdraża w Lambda | **Narzędzia > AWS Lambda...** | Otwiera się |
| [Azure Functions](azure-functions.md) | Tworzy i uruchamia lokalnie projekty Azure Functions | **Narzędzia > Azure Functions...** | Otwiera się |
| [Aspire](aspire.md) | Tworzy aplikacje Aspire, uruchamia AppHost i dołącza debuger | **Narzędzia > Aspire...** | Działa, z brakami |
| Eksplorator baz danych | Przegląda połączenia z bazami danych | **Widok > Eksplorator baz danych** | Panel się otwiera |
| Code Quality | Pokazuje macierze zależności zestawów | **Analiza > Analizuj jakość kodu** | Otwiera się |
| Icon Editor | Edytuje pliki `.ico` | Otwórz plik `.ico` | Działa w Windows; `v6.0.1` pokazuje ikonę także w macOS |
| AddIn Scout | Przegląda wczytane drzewo dodatków | **Narzędzia > AddIn Scout** | Działa w `v6.0.1` |
| File Type Registerer | Rejestruje typy plików OpenDevelop | **Narzędzia > Opcje > Ogólne > Skojarzenia formatów plików** | Tylko Windows |
| [Reporting](#report-designer) | Projektuje raporty | Otwórz plik `.srd` | Działa w Windows, z brakami; `v6.0.1` otwiera taki plik w macOS |
| [Stride Game Studio](#stride-game-studio) | Zawiera edytory zasobów i scen Stride | Otwórz plik `.sdpkg` gry Stride | Działa, z brakami |
| [C++ Binding](cpp-projects.md) | Otwiera i buduje projekty C++ | Otwórz plik `.vcxproj` | Działa w Windows, z brakami. Tylko Windows |

W przypadku dziewięciu dodatków nowych w `v6.0.2` programiści zainstalowali wszystkie dziewięć za pomocą Menedżera dodatków w OpenDevelop 6.0.2 w systemie Ubuntu (ARM64). Wszystkie znalazły się na liście i się wczytały. Ostatnia kolumna mówi, co tam zaobserwowano. Więcej mówią strony poszczególnych dodatków.

## Uwagi o poszczególnych dodatkach {#notes-per-addin}

### HTTP Client {#http-client}

Pliki `.http` mają kolorowanie składni. Umieść kursor na żądaniu i wybierz **Narzędzia > HTTP Client > Wyślij żądanie HTTP** albo to samo polecenie w menu prawego przycisku. Odpowiedź otwiera się w nowym dokumencie z wierszem stanu, nagłówkami i treścią.

Wszystkie polecenia tego dodatku są w **Narzędzia > HTTP Client**.

Dobrze działa to z projektem ASP.NET Core. Szablon `webapi` tworzy `Api.http` z żądaniem `GET {{Api_HostAddress}}/weatherforecast/`:

1. Uruchom projekt poleceniem **Uruchom projekt bez debugera**. Okno danych wyjściowych pokazuje adres, na przykład `Now listening on: http://localhost:5104`. `@Api_HostAddress` u góry pliku `Api.http` ma ten sam adres.
2. Umieść kursor w wierszu `GET` i wyślij go. Odpowiedź pokazuje `HTTP/1.1 200 OK` i prognozę w JSON.

Dokument odpowiedzi otwiera się jako niezmieniony, więc **Zapisz wszystko** i budowanie nie proszą o jego zapisanie.

Żądanie, które się nie powiedzie, pokazuje okno błędu z przyczyną, na przykład „Request failed: Connection refused (127.0.0.1:18766)”. Wybierz **Kontynuuj**, aby je zamknąć.

### Resource Editor {#resource-editor}

Pokazuje **Nazwę**, **Typ**, **Zawartość** i **Komentarz** każdego zasobu, z polem **Filtr**.

### Hex Editor {#hex-editor}

Plik binarny otwiera się w edytorze tekstu. Aby zobaczyć go w postaci szesnastkowej, kliknij go prawym przyciskiem myszy w panelu **Projekty**, wybierz **Otwórz za pomocą...**, a potem **Hex editor**.

Edytor szesnastkowy pokazuje przesunięcie, bajty i tekst, po 16 bajtów w wierszu, z etykietami kolumn od `0` do `F`. Gdy edytor jest wąski, poziomy pasek przewijania przesuwa bajty i tekst, a kolumna przesunięcia zostaje na miejscu.

Kolumna tekstowa pokazuje jeden znak na każdy bajt: drukowalne znaki ASCII bez zmian, a dla każdego innego bajtu kropkę.

Przeciągnij po bajtach w dowolnej kolumnie, aby je zaznaczyć. Zaznaczenie jest podświetlone w tej kolumnie i obrysowane w drugiej. Kliknięcie bajtu umieszcza na nim kursor, a kropkowana ramka oznacza ten sam bajt w drugiej kolumnie. Oba działają po przewinięciu widoku. Kopiowania bajtów nie wypróbowano.

### Workflow Designer i MewUI Designer {#workflow-designer-and-mewui-designer}

Oba otwierają się z widokami **Projekt** i źródłowym obok siebie oraz z przybornikiem.

- **Workflow Designer:** utwórz przepływ pracy z jednego z jego szablonów albo otwórz plik `.xaml`, który go zawiera. W projekcie konsolowym przybornik w `v6.0.1` wymienia 43 działania, a wiersz stanu podaje liczbę działań w przepływie pracy.
- **MewUI Designer:** podgląd rysuje okno.

Z `v6.0.1` w macOS dodałem przepływ pracy z szablonu do projektu konsolowego, dodałem działanie **WriteLine** i wykonałem go do końca. Otworzyłem też plik `.mxaml`.

**Znajdowanie usterki w przepływie pracy.** Zaznacz działanie i wybierz przycisk **Punkt przerwania** nad projektem (Ctrl+E, B), a potem **Uruchom**. Przyciski obok pozwalają iść dalej:

| Przycisk | Działanie | Klawisze |
|---|---|---|
| **Kontynuuj** | Wykonuje do następnego punktu przerwania | Ctrl+E, D |
| **Krok** | Przechodzi do następnego działania, także wewnętrznego | Ctrl+E, S |
| **Przekrocz** | Przechodzi do następnego działania na tym samym poziomie i wykonuje wewnętrzne bez zatrzymywania | |
| **Wyjdź** | Wykonuje, aż opuści działanie otaczające to działanie | |

Punkt przerwania zatrzymuje przed wykonaniem swojego działania i pozostaje z działaniem, gdy zmieniasz przepływ pracy. Pokazywane są też niepołączone kroki schematu blokowego. Programiści wypróbowali punkt przerwania i **Przekrocz** z wydaniem `v6.0.0-rc12` w Windows. Pozostałe przyciski i reszta tego akapitu pochodzą z informacji o wydaniu i ze źródeł.

Widok projektu pokazuje działanie, na którym zatrzymuje się uruchomienie.

Silnik wykonujący przepływ pracy pochodzi z [Rehosted Workflow Designer](/pl/openavalon/showcase#rehosted-workflow-designer) Andreia Orosa.

### GTK Designer {#gtk-designer}

Dodaje kartę **Projekt** do plików `.ui` utworzonych dla GTK 4. Pliki dla GTK 3 otwierają się tylko w edytorze tekstu. GTK 4 musi być zainstalowany na Twoim komputerze.

Obiekt, którego nazwę zmienisz w projektancie, otrzymuje nową nazwę także w kodzie, a **Cofnij** cofa obie zmiany. Programiści otworzyli okno w projektancie w Windows. Ja tego nie wypróbowałem.

Gdy przeciągasz kontrolkę wewnątrz pojemnika typu box, linia pokazuje, gdzie trafi. Wymaga to OpenDevelop 6.0.1.

### Projektant Uno i WinUI {#uno-and-winui-designer}

Jest to projektant XAML dla projektów Uno Platform w systemach Windows, macOS i Linux oraz dla projektów WinUI w systemie Windows, z Hot Reload. Zbuduj projekt, zanim otworzysz jego XAML. Podgląd projektu WinUI jest zawsze jasny. W **Narzędzia > Opcje** zostaw hosta Surface, który jest domyślny: host Microsoft WinUI nie jest częścią dodatku. Zainstalowałem ten dodatek, ale nie otworzyłem za jego pomocą żadnego projektu.

### Projektant raportów {#report-designer}

Dodatek **Reporting** projektuje raporty, czyli pliki `.srd`. Wybierz **Plik > Nowy > Plik** i wyszukaj `report`, aby utworzyć pusty. Raport ma trzy karty: projekt, jego XML w **XmlView** i podgląd w **WpfPreview**.

Pracuje się myszą:

- **Dodawanie elementu:** przeciągnij go z panelu **Przybornik** na sekcję albo zaznacz go tam i narysuj. Dostępne są `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` i `Image`.
- **Zmienianie:** przenieś go, także do innej sekcji, albo przeciągnij jego uchwyty. Narysuj ramkę wokół kilku elementów, aby je zaznaczyć. Panel **Właściwości** pokazuje to, co mają wspólne.
- **Więcej poleceń:** kliknij element prawym przyciskiem myszy, aby uzyskać **Wytnij**, **Kopiuj**, **Wklej**, **Usuń** i **Pokaż kod**. W pustym miejscu sekcji jest tylko **Wklej**. Samych sekcji nie można usunąć.

Raport z SharpDevelop 4 przy zapisie zachowuje to, czego ten projektant nie zna.

**Grupy i sortowanie** edytuje się we **Właściwościach** lub w oknie dialogowym. Podgląd pokazuje przykładowe wiersze, a nie dane z Twojej bazy danych, i eksportuje do PDF.

Co może nie działać tak, jak można się spodziewać:

- `sum()` w stopce strony sumuje wszystkie wiersze raportu, a nie wiersze strony, tak jak w SharpDevelop 4.
- Elementu z tekstem dłuższym niż 200 znaków może nie dać się usunąć.
- **Plik > Otwórz** skrótem Ctrl+O nic nie robi, gdy fokus ma projekt. Najpierw kliknij inny panel.

Z `v6.0.1` w macOS otworzyłem w projektancie raport utworzony z szablonu. Nie edytowałem go.

Resztę programiści wypróbowali w Windows z własnymi kompilacjami OpenDevelop i dodatku. Z wydaniem `v6.0.0-rc12` przenieśli element, zapisali raport i otworzyli menu prawego przycisku. Dwa ostatnie punkty listy zaobserwowano w tym wydaniu.

### Stride Game Studio {#stride-game-studio}

Programiści OpenDevelop otwierali sceny z wydaniem `v6.0.0-rc9` w macOS. Jednocześnie może być otwarta tylko jedna gra Stride.

Gra utworzona w starszej wersji Stride wymaga uaktualnienia, na przykład z 4.3 do 4.4. OpenDevelop najpierw pyta i wymienia, co się zmieni:

- **Pomiń** niczego nie zmienia. Gra się nie otwiera.
- **Uaktualnij** zmienia projekt i otwiera grę. Oryginalny plik projektu jest zachowywany w folderze `.stride-backup-` z godziną, obok gry.

Uaktualnienie może uszkodzić zasoby, więc najpierw zatwierdź grę commitem lub ją skopiuj. Po **Pomiń** uruchom ponownie OpenDevelop: w wydaniu `v6.0.0-rc9` do tego czasu nie otwiera się żadna gra Stride, mimo że komunikat mówi, że można zamknąć plik i otworzyć go ponownie.

Wypróbowałem obie odpowiedzi z małą grą bez zasobów, w testowej wersji OpenDevelop 6.0.0 w systemie macOS z procesorem Apple silicon.

### Diagram klas {#class-diagram}

Wybierz **Diagram klas** w menu kontekstowym projektu w panelu **Projekty**. Tworzy on `<project>.cd` i rysuje typy projektu. Wiersz stanu liczy typy i ich relacje.

Właściwości, które `record` deklaruje w konstruktorze podstawowym, nie są pokazywane. Pojawiają się tylko właściwości z treści rekordu.

### Profiler {#profiler}

**Analiza > Profiler > Profiluj bieżący projekt (CPU)** uruchamia projekt startowy i pokazuje małe okno „Collecting samples...”. Używaj programu, a potem wybierz **Zatrzymaj i pokaż raport**. Raport otwiera się jako `cpu.nettrace` z osią czasu i **Drzewem wywołań**. Jego pliki są przechowywane w folderze `.od/profiling` rozwiązania.

W projekcie ASP.NET Core większość drzewa wywołań stanowił proces `dotnet run` (`Microsoft.DotNet.Cli...`), a nie aplikacja webowa. Profilera nie wypróbowano z projektem konsolowym ani desktopowym.

### Pokrycie kodu {#code-coverage}

**Analiza > Test > Uruchom wszystkie testy z pokryciem kodu** buduje testy, uruchamia je z AltCover i otwiera panel **Pokrycie kodu**.

Z projektem xUnit utworzonym z szablonu `xunit` panel wymieniał zestawy platformy testowej (`xunit.core`, `Microsoft.TestPlatform...`) i nie zgłaszał żadnego ich kodu jako odwiedzonego. Szablon nie ma testowanego projektu. Pokrycia osobnego testowanego projektu nie wypróbowano.

### Container Manager {#container-manager}

Panel **Kontenery** znalazł narzędzie wiersza polecenia `container` firmy Apple i pokazał jego wersję oraz liczbę, na przykład „1 containers (1 running), 8 images”. Sama lista pozostała pusta. **Narzędzia > Container Manager...** nie wypróbowano.

Dodatek koloruje też pliki Dockerfile. Zobacz [Kolorowanie i uzupełnianie w plikach Dockerfile](dockerfile.md).

**Debugowanie projektu .NET w kontenerze.** Tego nie wypróbowałem. Projekt musi być przeznaczony dla .NET 10 lub nowszego.

- **Dodaj profil uruchamiania w kontenerze** w menu kontekstowym projektu zapisuje profil uruchamiania z `"commandName": "Docker"`. Z tym profilem F5 debuguje projekt w nowym kontenerze Linux, a Ctrl+F5 go w nim uruchamia. Kontener jest usuwany po zakończeniu programu.
- **Dołącz debuger** na liście kontenerów łączy debuger z programem .NET w działającym kontenerze.
- [Hot Reload](debugging.md#change-code-while-it-runs) dla C# działa w kontenerze. Przy F5 nie potrzeba niczego dodatkowego. Przy **Dołącz debuger** kontener musi być uruchomiony z `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` i musi działać ta sama kompilacja, która jest w folderze wyjściowym projektu. Jeśli nie, w danych wyjściowych **Debugowanie** pojawia się wiersz zaczynający się od „No Hot Reload:” z przyczyną i można debugować bez niego.
- Zaraz po otwarciu projektu jego odwołania są jeszcze wczytywane. OpenDevelop może wtedy poprosić o ponowne zastosowanie zmiany za chwilę.

Hot Reload przetestowano z aplikacją konsolową .NET 10 w narzędziu `container` firmy Apple w macOS z procesorem Apple silicon. Projektów webowych, Docker, Podman, Windows i Linux nie przetestowano.

### Eksplorator baz danych {#database-explorer-and-chat}

Panel pokazuje **Dodaj połączenie...** i węzeł **Bazy danych**. Programiści utworzyli połączenie z SQLite w systemach Linux i macOS. Ja żadnego nie wypróbowałem.

[Czat](chat.md) jest częścią OpenDevelop, a nie dodatkiem, który się instaluje.

### Code Quality {#code-quality}

Otwiera **Code Quality Analyzer** z kartą **Macierz zależności**, przyciskami **Dodaj zestaw** i **Dodaj zestaw bieżącego projektu** oraz komunikatem „Please select an assembly”. Wczytywania zestawu nie wypróbowano.

### Narzędzia wyrażeń regularnych {#regular-expressions-toolkit}

Otwierają się jako karta dokumentu. Wpisz wzorzec w **Regex** i tekst w polu poniżej, a potem wybierz **Znajdź**. Dopasowania są wymienione z ich **Wartością**, **Indeksem**, **Końcem**, **Długością** i **Grupami**. Wypróbowano tylko **Znajdź**.

### AddIn Scout {#addin-scout}

Karta otwiera się z listą dodatków i ich ścieżek po lewej i szczegółami po prawej.

### Icon Editor {#addins-that-did-not-work}

Pokazuje obrazy ikony we wszystkich rozmiarach i głębiach kolorów. Programiści wypróbowali go w Windows, a ja otworzyłem ikonę z `v6.0.1` w macOS.

### Reguły StyleCop {#stylecop}

Dodatek Source Analysis, który sprawdzał kod za pomocą StyleCop, nie jest już wydawany. Jeśli go masz, usuń go w **Menedżerze dodatków**. Nie jest potrzebny: [dodaj pakiet NuGet](packages.md#add-a-package) `StyleCop.Analyzers` do projektu C#. Podczas budowania kompilator zgłasza reguły jako ostrzeżenia z numerami takimi jak SA1300. Wypróbowałem wersję 1.2.0-beta.556 pakietu z małym projektem konsolowym w macOS i `dotnet build`, nie w środowisku IDE.

## Usuwanie dodatku {#remove-an-addin}

Zaznacz go w **Zainstalowane** i wybierz **Odinstaluj** lub **Wyłącz**, a potem uruchom ponownie. Zobacz [Dodatki](addins.md).
