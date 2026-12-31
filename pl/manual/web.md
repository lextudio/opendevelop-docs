---
description: Korzystaj z bezpłatnego środowiska OpenDevelop IDE w Chrome lub Edge bez instalowania. Co działa, co nie, gdzie przeglądarka przechowuje pliki i jak ich nie stracić.
---

# OpenDevelop w przeglądarce

Wersja przeglądarkowa to środowisko IDE na stronie internetowej: [ide.opendevelop.net](https://ide.opendevelop.net/). Nie trzeba niczego instalować, nawet .NET. Edytor, kompilator i Twoje programy działają w przeglądarce na Twoim komputerze. [Utwórz nowy projekt](#make-a-project), kiedy tylko chcesz wypróbować pomysł. Możesz też [otworzyć repozytorium GitHub](#open-a-repository) po jego adresie.

::: warning To wersja zapoznawcza
To kompilacja rozwojowa. Może być nowsza niż ostatnie wydanie i nie jest tak stabilna jak wersja instalowana na komputerze. Projekty, które się liczą, trzymaj w [folderze na swoim komputerze](#where-your-files-are) lub wypychaj na GitHub. Do codziennej pracy [zainstaluj OpenDevelop](installation.md).
:::

## Kiedy używać wersji instalowanej na komputerze {#desktop-version}

Wersja przeglądarkowa nadaje się do wypróbowania pomysłu w nowym projekcie w dowolnym momencie, do zajrzenia do repozytorium i do małych programów. [Zainstaluj wersję na komputerze](installation.md), gdy chcesz:

- uruchamiać programy ASP.NET Core lub testy jednostkowe
- zmieniać kod podczas działania programu dzięki Hot Reload
- opublikować program
- pracować z agentami programistycznymi w panelu **Czat** lub instalować dodatki
- używać serwera Git innego niż GitHub

[Ta tabela](../features/mobile-and-web.md#at-a-glance) porównuje wszystkie wersje, a szczegóły są na [liście poniżej](#what-does-not-work).

## Otwarty kod źródłowy, bez ukrytego serwera {#open-source}

- **Każdy może pobrać kod.** OpenDevelop jest oprogramowaniem open source na licencji MIT, łącznie z wersją przeglądarkową: oto [jej źródła](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), a oto [gotowa witryna](https://github.com/lextudio/opendevelop-web). Możesz go czytać, budować, zmieniać i [umieścić na własnym serwerze](web-server.md). Historia repozytorium witryny podaje commit OpenDevelop, z którego zbudowano każdą aktualizację.
- **Cała praca nad programem na jednej stronie.** Utwórz projekt lub sklonuj go, edytuj, projektuj jego okna, buduj, uruchamiaj i debuguj, i wypychaj swoje zmiany. [Tabela poniżej](#project-types) mówi, co działa dla którego projektu.
- **Wszystko działa w piaskownicy przeglądarki.** Środowisko IDE, kompilatory i Twoje programy to WebAssembly w Chrome lub Edge. Nie ma żadnego naszego konta.
- **Serwer robi dwie rzeczy.** Wysyła pliki witryny. A gdy używasz Git z GitHub, przekazuje żądania Git dalej, ponieważ GitHub nie odpowiada stronom innych witryn. To, co klonujesz lub wypychasz, przechodzi wtedy przez niego, ale nie ma on kodu, który by to przechowywał. [Strona o prywatności](../privacy.md#opendevelop-in-the-browser) mówi, co może rejestrować Cloudflare. Możesz też przeczytać [jego program](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Nie musisz wierzyć nam na słowo. Otwórz narzędzia deweloperskie przeglądarki i spójrz na kartę **Network**. Poza samą witryną środowisko IDE łączy się z nuget.org i dodanymi przez Ciebie źródłami pakietów, gdy wyszukujesz lub przywracasz pakiety. Żądania Git trafiają do witryny, na adresy zaczynające się od `/github/`. Uruchomiony przez Ciebie program może sam łączyć się z innymi serwerami. Zobacz [stronę o prywatności](../privacy.md#opendevelop-in-the-browser).

## Czego potrzebujesz {#what-you-need}

- Aktualnej przeglądarki Chrome lub Edge na komputerze, z włączoną akceleracją grafiki. Firefox, Safari i telefony nie działają.
- Ekranu 1440 × 900 lub większego. Dla projektantów lepsze jest 1920 × 1080. To rozmiary po skalowaniu systemu: ekran 2880 × 1800 przy 200% liczy się jako 1440 × 900. Strona nie uruchamia się na ekranie, którego krótszy bok ma mniej niż 500.
- Dobrego łącza przy pierwszej wizycie: około 90 MB, zanim pojawi się okno, i około 130 MB więcej przy otwarciu pierwszego projektu, na zestaw .NET SDK, budowanie i usługę C#. Te liczby obliczono na podstawie plików witryny. Przeglądarka przechowuje pliki, więc kolejne wizyty startują szybciej.

Na mniejszym ekranie zrób miejsce dla projektanta: włącz [automatyczne ukrywanie](windows.md) dla paneli takich jak **Dane wyjściowe** i **Zmiany Git** albo je zamknij.

Jeśli przeglądarka lub ekran nie są w stanie obsłużyć OpenDevelop, strona przed rozpoczęciem dużego pobierania mówi, czego brakuje, i podaje link do wersji instalowanej na komputerze.

## Wypróbowanie pomysłu w nowym projekcie {#make-a-project}

Gdy chcesz coś wypróbować, utwórz nowy projekt. Nie wymaga logowania, instalacji ani folderu na komputerze. Wybierz pasujący szablon:

| Aby wypróbować | Szablon |
|---|---|
| Kawałek kodu, algorytm lub pakiet NuGet | **Console App** |
| Okno z XAML | **OpenAvalon WPF Application** |
| Formularz z kontrolkami | **OpenAvalon Windows Forms App** |
| Kod współdzielony przez kilka programów | **Class Library** |

Każdy jest dostępny dla C#, Visual Basic i F#. [Ta tabela](#project-types) mówi, co działa dla którego.

Dla programu konsolowego są następujące kroki. Różnią się od [tych w wersji instalowanej na komputerze](first-project.md).

1. Wybierz **Plik > Nowy > Rozwiązanie**, zaznacz **Console App** i wybierz **Dalej**. Jeśli lista jest krótka, zawiera tylko szablony, których już używałeś: wybierz **Wszystkie typy projektów**.
2. Wpisz nazwę `HelloWorld`. Zachowaj lokalizację `/home/OpenDevelop Projects`, która jest w przeglądarce, albo wpisz folder swojego komputera pod `/folders`: zobacz [niżej](#open-a-folder-of-your-computer).
3. Pozostaw zaznaczone **Utwórz katalog dla rozwiązania** i wybierz **Utwórz**. Projekt leżący bezpośrednio w `/home` lub `/folders` się nie buduje.
4. Przy pierwszym projekcie strona pobiera zestaw .NET SDK i wyświetla **Loading the .NET SDK…**. Poczekaj, aż projekt pojawi się w panelu **Projekty**. Wtedy otworzy się jego główny plik źródłowy.
5. Naciśnij Ctrl+F5. Program jest budowany i działa w panelu **Terminal**, ponieważ nie ma okna konsoli.
6. Naciśnij F5, aby go debugować. Debuger jest stworzony dla przeglądarki i [potrafi mniej](#what-does-not-work) niż ten w wersji instalowanej na komputerze.

Chrome i Edge zachowują niektóre skróty dla siebie, takie jak Ctrl+N, Ctrl+T i Ctrl+W. Do tych poleceń używaj menu.

Projekt WPF lub Windows Forms zaczyna się tak samo. Jego okno lub formularz otwiera się w projektancie, z wyjątkiem formularza w F#, a [program działa w osobnej karcie](#run-a-wpf-program).

Aby wypróbować pakiet, wybierz **Projekt > Zarządzaj pakietami...**. Aby zachować projekt, [skopiuj go na dysk lub wypchnij](#where-your-files-are).

### Jeśli uczysz się C# {#learn-csharp}

Możesz napisać i uruchomić swój pierwszy program bez przygotowywania do tego komputera. Nie potrzebujesz Visual Studio, Visual Studio Code, zestawu .NET SDK ani konta: otwórz stronę, utwórz **Console App** i naciśnij Ctrl+F5. Uzupełnianie, oznaczenia błędów i debuger z punktami przerwania są od początku. Pomaga to też na komputerze, na którym nie możesz instalować programów, jeśli ma on Chrome lub Edge.

Visual Studio Code też ma wersję przeglądarkową, ale służy ona do czytania i edytowania. Jego [dokumentacja](https://code.visualstudio.com/docs/setup/vscode-web) mówi, że terminal i debuger nie są tam dostępne, i do uruchamiania kodu zaleca aplikację komputerową, GitHub Codespaces lub tunel do innego komputera. OpenDevelop buduje, uruchamia i debuguje Twój program na samej stronie, bez komputera za nią.

Zanim zaczniesz, wiedz o tym: pierwsza wizyta to [duże pobieranie](#what-you-need), a Twoje programy są tylko w tej przeglądarce, dopóki [nie zapiszesz ich gdzie indziej](#where-your-files-are).

## Wypróbuj przykład {#try-a-sample}

1. Wybierz **Plik > Otwórz > Projekt/Rozwiązanie**. Okno zaczyna w folderze `samples`.
2. Otwórz `Menu` i zaznacz `Menu.csproj`. OpenDevelop pyta, czy ufasz folderowi; wybierz **Zaufaj folderowi**.
3. Naciśnij Ctrl+F5. Program jest budowany i działa w panelu **Terminal**, gdzie pyta o Twoje imię.
4. Aby go debugować, ustaw punkt przerwania w `Program.cs` i naciśnij F5. Zobacz [Debugowanie](debugging.md).

Pozostałe przykłady to `FSharp`, `VisualBasic` i `Mouse`.

## Otwieranie repozytorium GitHub {#open-a-repository}

### Ze środowiska IDE {#from-the-ide}

1. Wybierz **Plik > Otwórz repozytorium GitHub** albo przycisk na Stronie startowej.
2. [Zaloguj się](#github-sign-in). Okno wymienia wtedy Twoje repozytoria.
3. Zaznacz jedno albo wpisz `owner/name` lub adres github.com w polu **Repozytorium**. Możesz wybrać inną gałąź.
4. Wybierz **Klonuj**. OpenDevelop klonuje repozytorium wraz z podmodułami i otwiera je.

### Po adresie {#by-an-address}

Wstaw właściciela i nazwę repozytorium po `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Otwórz ten adres w Chrome lub Edge. Podczas ładowania środowiska IDE strona prosi o zalogowanie w GitHub. Wybierz **Zaloguj się** i zezwól aplikacji **OpenDevelop Web** w otwartym oknie. Zobacz [Logowanie w GitHub](#github-sign-in).
2. Repozytorium jest klonowane wraz z podmodułami, a strona pokazuje postęp. **Anuluj** zatrzymuje je.
3. OpenDevelop pyta, czy ufasz folderowi. Następnie otwiera rozwiązanie. Jeśli go nie ma, otwiera projekt lub plik README.

Klon jest w `/home/repos/<owner>/<repository>`, w przeglądarce. Jeśli ponownie otworzysz ten sam adres, OpenDevelop otworzy ten klon z Twoimi zmianami i nie pobierze go drugi raz. Aby pobrać nowe commity, użyj `git pull`.

### Link do własnego repozytorium {#link-to-your-repository}

Z takim adresem w swoim README inni mogą otworzyć Twój projekt bez instalowania czegokolwiek. Skopiuj ten wiersz i wstaw właściciela i nazwę swojego repozytorium:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Odwiedzający potrzebują Chrome lub Edge na komputerze i muszą się zalogować w GitHub, także w przypadku publicznego repozytorium. Napisz o tym obok linku.
- Najpierw sam otwórz link i zbuduj tam projekt. [Nie każdy projekt działa](#project-types).

## Używanie Git {#git}

[Zmiany Git i Git Workbench](git.md) działają jak w wersji instalowanej na komputerze: dodawaj do indeksu, commituj, porównuj pliki i przeglądaj tam historię. Można też wpisywać polecenia `git` w panelu **Terminal**. To [sam Git](https://github.com/lextudio/web-git), w wersji 2.98, na stronie. Przed pierwszym commitem powiedz Git, kim jesteś, i użyj nazwiska i adresu, które mają pokazywać commity:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Następnie w folderze repozytorium:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Działają też gałęzie, `merge`, `rebase`, `stash`, `tag`, `submodule` i klony z `--depth`. Nie działa to, co wymaga innego programu: hooki, SSH, Git LFS, program stronicujący i edytor. Dlatego komunikat commita podawaj z `-m`.

Gdy zarówno Ty, jak i ktoś inny utworzyliście commity, `git pull` pyta, jak je połączyć. Użyj `git pull --rebase` lub `git pull --no-rebase`.

Aby używać Git w nowym projekcie, wpisz `git init` w jego folderze. Nowe projekty nie mają `.gitignore`, więc przed pierwszym `git add .` utwórz taki plik z wierszami `bin/`, `obj/` i `.od/`.

- Działają tylko repozytoria github.com, przez HTTPS. Adres SSH GitHub jest używany jako adres HTTPS.
- W [folderze na Twoim komputerze](#open-a-folder-of-your-computer) nie ma Git, ponieważ jego `.git` pozostaje poza stroną. Użyj tam Git swojego komputera.
- Całe repozytorium musi się zmieścić w pamięci przeglądarki, a jeden push może mieć najwyżej około 100 MB.
- Repozytorium, które się otwiera, może się mimo to nie zbudować. W przypadku projektu Uno Platform podczas przywracania pakietów zabrakło pamięci.

### Logowanie w GitHub {#github-sign-in}

Wszystko, co trafia do GitHub, wymaga zalogowania: klonowanie, także publicznego repozytorium, `git pull` i `git push`. Strona prosi o to, gdy jest potrzebne, a logujesz się na własnej stronie GitHub. Możesz też zalogować się samodzielnie: wybierz **Zaloguj się** na prawym końcu wiersza menu. Tabela pokazuje, co działa bez zalogowania, a co z nim. Potem widać tam Twoje zdjęcie i nazwę z menu do zarządzania dostępem i wylogowania.

**OpenDevelop Web** to aplikacja GitHub, a witryna nie przechowuje konta ani hasła. Zalogowanie jest tylko w pamięci strony. Kończy się, gdy zamkniesz lub przeładujesz stronę, a najpóźniej po ośmiu godzinach.

| Aby to zrobić | Potrzebujesz |
|---|---|
| Sklonować publiczne repozytorium | Zalogowania |
| Sklonować prywatne repozytorium | Zalogowania i aplikacji zainstalowanej dla tego repozytorium |
| Wypchnąć | Zalogowania, aplikacji zainstalowanej dla tego repozytorium i prawa zapisu w nim |

Gdy aplikacja nie jest zainstalowana dla repozytorium, wybierz **Zarządzaj dostępem do repozytoriów** w menu pod swoją nazwą. Komunikat o błędzie `git` też zawiera ten adres. GitHub pozwala wybrać, z których repozytoriów aplikacja może korzystać. Aby zmienić czyjeś repozytorium, najpierw utwórz jego fork w GitHub i otwórz swój fork.

Do nowych projektów, folderów na komputerze, commitów ani do edytowania, budowania, uruchamiania i debugowania nie potrzebujesz logowania.

Programiści przetestowali **Zaloguj się** i **Otwórz repozytorium GitHub** z programem zastępującym GitHub, jeszcze nie z samym GitHub.

## Które projekty działają {#project-types}

**Plik > Nowy > Rozwiązanie** oferuje wszystkie typy z tej tabeli poza dwoma ostatnimi. Nowy program konsolowy lub biblioteka są dla .NET 11, a nowy program WPF dla .NET 10, chyba że wybierzesz inny **Framework**. Oba rodzaje działają.

| Projekt | Edycja | Budowanie | Projektowanie | Uruchamianie | Debugowanie |
|---|---|---|---|---|---|
| **Console App** w C#, Visual Basic lub F# | Tak | Tak | | Tak, w panelu **Terminal** | Tak |
| **Class Library** w C#, Visual Basic lub F# | Tak | Tak | | Z programu, który jej używa | Z programu konsolowego, który jej używa |
| **OpenAvalon WPF Application** w C# lub Visual Basic | Tak | Tak | Tak | Tak, w [osobnej karcie](#run-a-wpf-program) | [Tak](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** w F# | Tak | Tak | Nie wypróbowano | Tak, w [osobnej karcie](#run-a-wpf-program) | [Tak](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** w C# lub Visual Basic | Tak | Tak | [Tak](#design-a-form) | Tak, w [osobnej karcie](#run-a-wpf-program) | [Tak](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** w F# | Tak | Tak | Nie, napisz formularz w kodzie | Tak, w [osobnej karcie](#run-a-wpf-program) | [Tak](#debug-a-wpf-program) |
| Projekty testowe (xUnit, NUnit, MSTest) | Tak | Tak | | Nie | Nie |
| ASP.NET Core i Node.js | Jako tekst | Nie | | Nie | Nie |

Istniejące projekty dwóch ostatnich typów można otwierać, ale do ich uruchamiania użyj [wersji instalowanej na komputerze](installation.md).

## Projektowanie formularza Windows Forms {#design-a-form}

Nowy projekt Windows Forms otwiera swój formularz w [projektancie](designers.md#windows-forms-programs), ze źródłem pod nim. Przeciągaj kontrolki z panelu **Przybornik** na formularz, zmieniaj je w panelu **Właściwości** i dwukrotnie kliknij przycisk, aby napisać obsługę kliknięcia.

- **Zbuduj nowy projekt raz.** Do tego czasu wiersz pod formularzem może mówić, że nie znaleziono typu `System.ComponentModel.Container`. Budowanie go usuwa.
- Kontrolki z Twojego projektu też pojawiają się w formularzu po zbudowaniu.

## Uruchamianie programu WPF lub Windows Forms {#run-a-wpf-program}

Naciśnij Ctrl+F5 lub wybierz **Debugowanie > Uruchom bez debugera**. Program otwiera się w nowej karcie przeglądarki.

- Jeśli żadna karta się nie otworzy, przeglądarka ją zablokowała. Kliknij link **Show** z nazwą programu, który pojawia się wtedy na stronie środowiska IDE.
- Wszystkie okna programu są w tej jednej karcie. Program kończy się, gdy zamkniesz jego ostatnie okno lub kartę.
- Pliki zmienione przez program wracają do środowiska IDE, gdy kończy się on w ten sposób. Jeśli zatrzymasz go ze środowiska IDE, te zmiany zostaną utracone.
- Karta w tle stoi w miejscu, więc program, którego nie debugujesz, czeka, gdy patrzysz na środowisko IDE.
- Okna rysuje własna wersja OpenAvalon tej strony, a nie wersja wskazana w projekcie.
- W przypadku Windows Forms karta jest ekranem: każdy formularz ma w niej pasek tytułu i można go tam przesuwać, zmieniać jego rozmiar, maksymalizować i minimalizować, ale nie wyciągać poza nią. Przeciąganie i upuszczanie działa wewnątrz programu, a nie z innych okien ani do nich.

### Debugowanie programu WPF lub Windows Forms {#debug-a-wpf-program}

Naciśnij F5. Program otwiera się w osobnym oknie przeglądarki, więc można je umieścić obok środowiska IDE. Punkty przerwania, zmienne lokalne i krokowanie działają jak w programie konsolowym, a okno programu nie przyjmuje danych wejściowych, gdy program jest zatrzymany. Shift+F5 kończy program i zamyka jego okno.

**Debugowanie > Przerwij** zatrzymuje taki program tylko wtedy, gdy coś dzieje się w jego oknie, na przykład gdy klikasz przycisk.

W projekcie F# dla WPF błąd w XAML widać tylko w danych wyjściowych budowania. Panel **Lista błędów** mówi tylko, że budowanie się nie powiodło.

## Otwieranie folderu na komputerze {#open-a-folder-of-your-computer}

1. Wybierz **Plik > Otwórz > Projekt/Rozwiązanie**, a następnie **Open a folder of this computer...**. Możesz też upuścić folder na stronę.
2. Przeglądarka pyta, czy strona może widzieć i zmieniać pliki. Zezwól na to.
3. Folder jest teraz w `/folders`, pod własną nazwą. Otwórz tam swój projekt.

To, co zapisujesz, trafia na Twój dysk, a to, co inne programy tam zmieniają, trafia na stronę. Jeśli plik zmienił się po obu stronach, OpenDevelop pyta, który zachować. Jeśli usuniesz więcej niż dziesięć plików, pyta przed usunięciem ich z dysku.

- `bin`, `obj`, `.git` i `node_modules` nie są wymieniane. Dlatego w takim folderze [nie ma Git](#git).
- Folder może mieć do 20 000 plików i 1 GB. Pliki większe niż 100 MB są pomijane.
- Przy następnej wizycie przeglądarka może ponownie poprosić o pozwolenie.

## Gdzie są Twoje pliki {#where-your-files-are}

| Pliki | Gdzie | Kiedy znikają |
|---|---|---|
| Folder na Twoim komputerze, który otworzyłeś | Na Twoim dysku | Jak w przypadku każdego innego programu |
| Wszystko inne: nowe projekty, klony repozytoriów, pakiety, ustawienia | W tej przeglądarce, na tym komputerze, dla tego adresu | Gdy usuniesz dane przeglądarki dla `ide.opendevelop.net` lub zamkniesz okno prywatne |

**Wyczyszczenie danych witryny usuwa Twoje projekty i klony, ze wszystkimi commitami, których nie wypchnąłeś.** Nic nie jest przechowywane na naszym serwerze, więc nikt nie może ich przywrócić, a inna przeglądarka lub komputer ich nie pokazuje. Wypchnij commity poleceniem `git push` albo skopiuj projekt na dysk na czas. Aby przenieść projekt z przeglądarki na dysk, otwórz folder na komputerze i skopiuj projekt w panelu **Terminal**, na przykład poleceniem `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Używaj jednej karty. Druga informuje, że OpenDevelop jest otwarty w innej karcie, i nie zachowuje Twoich zmian.

## Co działa {#what-works}

- Edytowanie C# i Visual Basic z uzupełnianiem i oznaczeniami błędów. F# ma tylko kolory.
- Budowanie, uruchamianie i debugowanie programów konsolowych w C#, Visual Basic i F#, z warunkowymi punktami przerwania, krokowaniem, stosem wywołań, zmiennymi i wyjątkami.
- Projektowanie okien WPF w projektach używających [OpenAvalon](../ui-framework/use-openavalon.md) oraz [uruchamianie i debugowanie tych programów](#run-a-wpf-program) w C#, Visual Basic i F#. Projektanta nie wypróbowano z projektami F#.
- [Projektowanie formularzy Windows Forms](#design-a-form) w C# i Visual Basic oraz [uruchamianie i debugowanie programów](#run-a-wpf-program) w C#, Visual Basic i F#, w projektach używających OpenAvalon.
- [Klonowanie repozytorium GitHub](#open-a-repository) i [używanie Git](#git) w środowisku IDE i w panelu **Terminal**.
- Przywracanie pakietów NuGet z nuget.org. Inne źródło pakietów działa tylko wtedy, gdy pozwala stronom internetowym je odczytywać (CORS).
- Zaglądanie do zestawów za pomocą [dekompilatora](assemblies.md). Aby uzyskać kod, kliknij folder **Kod źródłowy** zestawu prawym przyciskiem myszy i wybierz **Pobierz kod źródłowy (.zip)**. Plik ma wszystkie pliki C#, ale bez pliku projektu i bez zasobów, więc w tej postaci nie można go zbudować.
- Używanie panelu **Terminal** z małym zestawem poleceń, w tym `dotnet build` i `dotnet run`. Wpisz `help`, aby zobaczyć pozostałe.

## Co ma wersja instalowana na komputerze, a czego tej brakuje {#what-does-not-work}

- **Twój program:** programy ASP.NET Core nie działają. Program nie może uruchamiać innych ani otwierać gniazd sieciowych. Nie ma `dotnet publish`: aby opublikować program, użyj wersji instalowanej na komputerze. Pliki C# bez projektu nie działają.
- **Debuger:** bez Hot Reload, dołączania, zrzutów pamięci, **Set Next Statement**, lambd w śledzonych wyrażeniach i wchodzenia w kod bez symboli, taki jak sam .NET.
- **Testy:** panel **Testy jednostkowe** ich nie uruchamia.
- **Git:** jedynym serwerem jest [GitHub](#git), a nie ma hooków, SSH ani Git LFS.
- **Narzędzia:** bez Czatu, C# i F# Interactive, narzędzi Android i iOS ani serwerów językowych dla innych języków. Nie można instalować dodatków.
- **SDK:** strona ma jeden zestaw .NET 11 SDK. Nie można wybrać innego.

## Pliki projektu pytające o system {#msbuild}

Projekt może mieć warunki zależne od systemu operacyjnego oraz kroki uruchamiające inne programy. W wersji przeglądarkowej MSBuild widzi następujące wartości:

| Wyrażenie | Wartość |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, także z `'Linux'` lub `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Separatorem katalogów jest `/`. Nie polegaj tu na `$(NETCoreSdkRuntimeIdentifier)`: jego wartość nic nie mówi o przeglądarce i może się zmienić.

Warunek taki jak `'$(OS)' != 'Windows_NT'` jest więc prawdziwy, ale nie ma powłoki ani poleceń systemowych. Zadanie `Exec` lub inne zadanie uruchamiające program, taki jak Git czy npm, kończy się błędem MSB6003, który mówi, że nie można uruchomić `sh`. Z `ContinueOnError="true"` jest to ostrzeżenie i budowanie trwa dalej.

Aby pominąć taki krok tylko w wersji przeglądarkowej, zapytaj o przeglądarkę:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

W wersji instalowanej na komputerze krok wykonuje się jak przedtem. Sprawdziłem powyższe wartości, ten warunek i błąd na publicznej witrynie 26 grudnia 2026 roku, z zestawem .NET SDK 11.0.101, a warunek także w macOS, gdzie krok się wykonuje.

## Uruchamiaj tylko kod, któremu ufasz {#only-run-code-that-you-trust}

Program dostaje tylko pliki otwartego rozwiązania. Ale działa pod tym samym adresem co środowisko IDE, a kod w nim korzystający z funkcji samej przeglądarki może czytać i zmieniać wszystko, co przeglądarka przechowuje dla tego adresu: Twoje pozostałe projekty i ustawienia. Dlatego obejrzyj cudzy projekt przed uruchomieniem, tak jak na komputerze. Zobacz [Dlaczego OpenDevelop pyta, czy ufasz folderowi](workspace-trust.md).

## Gdy się zatrzyma {#if-it-stops}

- Gdy OpenDevelop zatrzyma się z powodu błędu, strona uruchamia się ponownie sama. Jeśli zdarzy się to dwa razy w ciągu trzech minut, oferuje **Start again** i **Start with nothing open**.
- Zapisane pliki są zachowane. Tekst, którego nie zapisałeś, też wraca, także po zamknięciu karty. Tekst, którego nie dało się przywrócić, jest w folderze `/home/unsaved-` z czasem w nazwie.
- Gdy jest nowa wersja witryny, strona o tym informuje. **Load it now** zachowuje Twoje pliki.

## Własny serwer {#use-your-own-server}

Możesz [umieścić wersję przeglądarkową na własnym serwerze](web-server.md), na przykład aby samemu decydować, kiedy się zmienia.

## Licencje i prywatność {#licenses-and-privacy}

Zobacz [licencje](https://ide.opendevelop.net/licenses/) wszystkiego, co wysyła strona. Git ma własną licencję, GPL 2, a [jego źródła są też publiczne](https://github.com/lextudio/web-git). Zobacz też [stronę o prywatności](../privacy.md#opendevelop-in-the-browser).

## Co wypróbowano {#what-was-tried}

23 grudnia 2026 roku wypróbowałem kompilację rozwojową w Chrome w macOS: przykład, budowanie, uruchamianie i punkty przerwania w trzech językach, folder na komputerze, dekompilator, aktualizację pakietu, zapisane pliki po przeładowaniu i drugą kartę. 26 grudnia 2026 roku wypróbowałem publiczną witrynę w macOS, w przeglądarce opartej na Chromium, która jest częścią innego programu: przykład C# z punktem przerwania i krokowaniem, nowy projekt konsolowy, polecenia w panelu **Terminal** i nowy projekt WPF w C#. Zmieniłem jego okno w XAML, zobaczyłem zmianę w projektancie, uruchomiłem program i debugowałem go z punktem przerwania w obsłudze kliknięcia przycisku. Pliki były tam nadal po przeładowaniu. Ta przeglądarka nie potrafi otwierać folderów na komputerze i nie otworzyła sama karty programu, więc tych dwóch rzeczy nie wypróbowałem na publicznej witrynie.

Programiści uruchomili też i debugowali program WPF w C# na publicznej witrynie, w Ardia, innej przeglądarce opartej na Chromium. W F# uruchomili i debugowali taki program na gotowej witrynie przed jej opublikowaniem. Programu WPF w Visual Basic nie debugowali. Reszta tej strony pochodzi ze źródeł wersji przeglądarkowej i od jej programistów, których testy automatyczne obejmują też projektanta WPF i uruchamianie programu WPF. Edge, Windows i Linux nie wypróbowano. 27 grudnia 2026 roku wypróbowałem następną wersję na publicznej witrynie w tej samej przeglądarce: publiczne repozytorium otwarte po adresie, `git status`, `git log` i `git pull`, które wtedy nie wymagały zalogowania, `dotnet build` i `dotnet run` oraz nowy projekt Windows Forms w C#, który się zbudował i pokazał swój formularz. Później tego dnia włączono logowanie w GitHub i zobaczyłem, że strona o nie prosi. Nie zalogowałem się.

Wieczorem tego dnia wypróbowałem wersję z projektantem Windows Forms i z samym Git na publicznej witrynie: nowy projekt Windows Forms w C# i jeden w Visual Basic, z przyciskiem przeciągniętym z panelu **Przybornik**, a w Visual Basic z jego obsługą kliknięcia. W nowym repozytorium w przeglądarce wypróbowałem commity, tag, `git stash` i `git rebase` w panelu **Terminal**, commit w **Zmianach Git** i **Git Workbench**. Nie wypróbowałem `git push`, podmodułów, obrazków w formularzu, kontrolek z projektu w formularzu, debugowania programu Windows Forms, pobierania zdekompilowanego kodu ani pełnego logowania: te części wynikają ze źródeł i testów programistów. Logowanie i push wypróbowali tylko z symulowanym GitHub.

Rozmiary ekranu pochodzą z testu programistów z 28 grudnia 2026 roku: nowy projekt WPF ze wszystkimi panelami otwartymi, na publicznej witrynie w Ardia. Projektanta Windows Forms i samego pliku C# nie testowano w różnych rozmiarach.
