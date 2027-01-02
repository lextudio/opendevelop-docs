# Projekty internetowe

OpenDevelop tworzy, buduje i uruchamia typy projektów ASP.NET Core z zestawu .NET SDK. Ta strona pokazuje, co daje każdy z nich i jak go uruchomić. Kroki są takie same dla wszystkich, więc są na początku.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Twoja pierwsza strona internetowa](walkthroughs/first-web-page.md), [Napisz aplikację internetową w Blazor](walkthroughs/first-blazor-app.md), [Napisz internetowy interfejs API](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Tworzenie, uruchamianie i zatrzymywanie {#create-run-and-stop}

1. Wybierz **Plik > Nowy > Rozwiązanie**, wyszukaj szablon (zobacz [Typy projektów i języki](templates.md)), wpisz nazwę, sprawdź lokalizację i wybierz **Utwórz**.
2. Sprawdź porty w `Properties/launchSettings.json`. Zobacz [Ustawianie portów](#set-the-ports).
3. Wybierz **Buduj > Buduj rozwiązanie**.
4. Wybierz **Debugowanie > Uruchom bez debugera**. Aplikacja uruchamia się za pomocą `dotnet`. Serwer wypisuje adres, na którym nasłuchuje, na przykład `Now listening on: http://localhost:5101`. Na potrzeby tej strony nie sprawdzono, gdzie ten tekst pojawia się w środowisku IDE.
5. Otwórz ten adres w przeglądarce. Jeśli profil uruchamiania w `launchSettings.json` ma `"launchBrowser": true`, strona otwiera się sama, gdy tylko serwer odpowie. **Debugowanie > Uruchom** też to robi. Przetestowali to programiści OpenDevelop; ja tego nie wypróbowałem. Przeglądarka otwiera się też, gdy program nic nie wypisuje podczas uruchamiania. Aby serwer najpierw wykonał stronę startową, tak by punkt przerwania tam zatrzymał się przed otwarciem przeglądarki, zaznacz **Zażądaj strony startowej przed otwarciem przeglądarki** na stronie **Uruchomienie ASP.NET Core** w opcjach projektu. Domyślnie jest wyłączone.

Aby zatrzymać się na punkcie przerwania, uruchom zamiast tego poleceniem **Debugowanie > Uruchom**. Zobacz [Debugowanie aplikacji internetowej](#debug-a-web-app).

## Ustawianie portów {#set-the-ports}

`Properties/launchSettings.json` zawiera adresy, na których nasłuchuje aplikacja, po jednej liście dla każdego profilu (`http` i `https`). W wersji użytej na potrzeby tej strony projekt utworzony w OpenDevelop może dostać port `0` w każdym adresie:

```json
"applicationUrl": "http://localhost:0"
```

Aplikacja zatrzymuje się wtedy przy starcie z komunikatem „Dynamic port binding is not supported when binding to localhost”. Zaobserwowano to w przypadku **ASP.NET Core Web API**. Zajrzyj do tego pliku w każdym tworzonym projekcie internetowym i zastąp `0` stałą liczbą, na przykład:

```json
"applicationUrl": "http://localhost:5100"
```

W profilu `https` wartość ma dwa adresy, na przykład `"https://localhost:7100;http://localhost:5100"`. Zapisz plik przed uruchomieniem projektu. Pozostałe projekty na tej stronie uruchomiono z portami ustawionymi w ten sposób na stałe liczby.

## Typy projektów {#the-project-types}

| Szablon | Co dostajesz | Uruchom, a potem |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs`, który na każde żądanie odpowiada tekstem | `GET /` zwraca `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` z punktem końcowym `/weatherforecast`, plik `.http`, dokument OpenAPI | `GET /weatherforecast` zwraca JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` ze stronami `.cshtml` i ich klasami `.cshtml.cs` | `GET /` zwraca stronę Home |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` i `Views/` | `GET /` zwraca stronę Home |
| **Blazor Web App** | `Components/` z `App.razor`, układem i stronami takimi jak `Counter.razor` | `GET /` zwraca stronę aplikacji |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; działa w przeglądarce | `GET /` zwraca stronę ładującą aplikację |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` i `Services/GreeterService.cs` | odpowiada klientom gRPC |
| **Worker Service** | `Program.cs` i `Worker.cs`; bez strony internetowej | co sekundę zapisuje wiersz w dzienniku |

Każdy z nich buduje się i uruchamia z OpenDevelop. Dalej jest sekcja dla każdego, a następnie funkcje wspólne dla wszystkich.

### Web API {#web-api}

`Program.cs` mapuje `GET /weatherforecast`, który zwraca listę pięciu prognoz jako JSON. W środowisku Development szablon udostępnia też dokument OpenAPI pod `/openapi/v1.json`. Projekt ma plik `.http` z przykładowym żądaniem.

### Razor Pages i MVC {#razor-pages-and-mvc}

Oba tworzą strony po stronie serwera. Projekt Razor Pages trzyma każdą stronę jako plik `.cshtml` z klasą `.cshtml.cs` obok i wspólny układ w `Pages/Shared`. Projekt MVC ma `HomeController` w `Controllers/` i po jednym widoku dla każdej akcji w `Views/Home`.

### Blazor {#blazor}

**Blazor Web App** renderuje swoje komponenty, takie jak `Counter.razor`, na serwerze. **Blazor WebAssembly Standalone App** nie ma własnego kodu serwera: przeglądarka pobiera środowisko uruchomieniowe .NET i wykonuje komponenty. W obu komponent to plik `.razor` ze znacznikami i blokiem `@code`. Edytor traktuje pliki `.razor` jako Razor, a pliki `.razor.css` jako CSS.

### gRPC {#grpc}

Usługa jest opisana w `Protos/greet.proto`, a implementuje ją `Services/GreeterService.cs`. Zwykłe żądanie z przeglądarki na adres usługi dostaje odpowiedź `400 Bad Request`, ponieważ adres mówi w gRPC, a nie zwykłym HTTP. Wywołuj ją klientem gRPC. Na potrzeby tej strony nie wypróbowano żadnego klienta.

### Worker Service {#worker-service}

Usługa robocza to program działający w tle, bez strony internetowej. `Worker.cs` zawiera pętlę, która raz na sekundę zapisuje czas w dzienniku, a `Program.cs` ją uruchamia. Uruchom ją poleceniem **Debugowanie > Uruchom bez debugera**; wiersze dziennika pojawiają się w danych wyjściowych konsoli programu.

Okno Nowy projekt może wymieniać dwa szablony o nazwie **Worker Service**. Jeden z nich pochodzi z pakietu szablonów tożsamości Microsoft, jeśli ten pakiet jest zainstalowany w Twoim .NET SDK, i jest starszym, innym projektem. Wybierz pozycję o krótkiej nazwie `worker`; okno pokazuje krótką nazwę pod opisem szablonu.

## Debugowanie aplikacji internetowej {#debug-a-web-app}

Ustaw punkt przerwania w kodzie obsługującym żądanie, na przykład w wierszu obsługi `/weatherforecast` projektu Web API, i wybierz **Debugowanie > Uruchom**. Gdy aplikacja działa, wyślij żądanie z przeglądarki lub z pliku `.http`. Debuger zatrzymuje się w tym wierszu, a panel **Zmienne lokalne** pokazuje zmienne obsługi. W wypróbowanym projekcie Web API panel wymieniał `index` i `summaries`. Kontynuuj poleceniami opisanymi w [Debugowaniu](debugging.md).

Kod samej strony debuguje się w Chrome, Edge lub Chromium. Arc nie jest obsługiwany. Aby użyć innej przeglądarki opartej na Chromium, przed uruchomieniem OpenDevelop ustaw zmienną `CHROME_PATH` na jej program. Nie wypróbowałem tego.

Przeglądarka uruchamia się z nowym, pustym profilem, więc nie jesteś w niej zalogowany do żadnej witryny. Edge otwiera się jako gość, ponieważ w przeciwnym razie loguje się kontem służbowym Windows i synchronizuje Twoje dane. OpenDevelop usuwa profil po zakończeniu debugowania. Przeczytałem to w kodzie i nie wypróbowałem.

## Debugowanie w Firefox {#debug-in-firefox}

Dodatek **Debugger Firefox** z [dodatkowych dodatków](extra-addins.md) debuguje stronę w Firefox i w przeglądarkach na nim opartych. Wymaga [Node.js](https://nodejs.org/). Jest przeznaczony dla folderu, który otwierasz, z jego plikiem `.vscode/launch.json`. Dodaj konfigurację z `"type": "firefox"` i `"request": "launch"`, z `"file"` dla strony na dysku albo `"url"` i `"webRoot"` dla strony z serwera. Następnie wybierz **Debugowanie > Uruchom**. Konfiguracja `attach` nie jest obsługiwana. Punkt przerwania w kodzie wykonywanym podczas ładowania strony może za pierwszym razem zostać pominięty. Załaduj stronę ponownie.

W systemie Ubuntu Firefox jest pakietem snap i nie może odczytać tymczasowego profilu. Debugowanie kończy się wtedy komunikatem "connect ECONNREFUSED", a Firefox pozostaje otwarty. Ustaw w konfiguracji `"tmpDir"` na folder w swoim obszarze roboczym.

Programiści debugowali stronę w przeglądarce Zen z wcześniejszą kompilacją w macOS. Nie wypróbowałem tego.

## Edytowanie plików projektu internetowego {#editing-the-files-of-a-web-project}

Edytor koloruje pliki `.razor` jako Razor, pliki `.razor.css` jako CSS, a pliki `.cs` jako C#. Na potrzeby tej strony nie wypróbowano uzupełniania kodu w plikach `.razor` i `.cshtml` ani Hot Reload działającej aplikacji internetowej.

## Publikowanie {#publish}

W panelu **Projekty** kliknij projekt internetowy prawym przyciskiem myszy i wybierz **Publikuj do folderu...**. Polecenie jest dostępne dla projektów ASP.NET Core. Inne programy mają zamiast niego [**Publikuj…**](publishing.md). Zgodnie z kodem, który za nim stoi, pyta o profil, konfigurację i folder wyjściowy (domyślnie `bin/Release/publish`), uruchamia `dotnet publish` i po powodzeniu otwiera folder. Potrafi odczytywać profile `.pubxml`. Na potrzeby tej strony nie uruchomiono publikowania. Dla innych celów, takich jak kontenery lub usługi w chmurze, uruchom `dotnet publish` z opcjami wymaganymi przez cel w [Terminalu](terminal.md).

## Poza zakresem {#not-covered}

Innych szablonów internetowych z okna Nowy projekt, na przykład tych z tożsamością Microsoft, Angular lub React, nie uruchamiano na potrzeby tej strony.
