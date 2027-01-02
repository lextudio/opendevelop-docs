# Azure Functions

Dodatek Azure Functions tworzy projekty Azure Functions za pomocą Azure Functions Core Tools (`func`), dodaje funkcje, uruchamia je na Twoim komputerze i uruchamia emulator magazynu Azurite. Wszystko działa lokalnie: nie potrzebujesz konta platformy Azure i nic nie jest wdrażane na platformie Azure.

> **Nowość, wersja zapoznawcza.** Dodatek jest częścią wydania `v6.0.2` repozytorium [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) i działa z OpenDevelop 6.0.0 i nowszymi. Zainstaluj go z **Menedżera dodatków**, jak opisuje strona [Dodatkowe dodatki](extra-addins.md).

## Czego potrzebujesz najpierw {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local) w wersji 4. Dodatek tworzy projekty w izolowanym modelu procesu roboczego z .NET 8, .NET 9 lub .NET 10.
- [Zestaw .NET SDK](dotnet-sdks.md) dla wybranej platformy docelowej.
- Do uruchamiania funkcji czasomierza, kolejki i obiektów blob, które wymagają połączenia z magazynem, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), na przykład z `npm install -g azurite`. Funkcje HTTP go nie potrzebują.

## Wskaż OpenDevelop, gdzie są narzędzia {#tell-opendevelop-where-the-tools-are}

Jeśli `func` lub Azurite zainstalowano tam, gdzie dodatek nie szuka, wskaż je w obszarze **Narzędzia > Opcje > Narzędzia > Azure Functions**. Każde pole pokazuje, co znajduje wyszukiwanie automatyczne; pozostaw je puste, aby tego użyć. Wskazany plik jest używany jako jedyny: jeśli nie istnieje, informuje o tym okno Azure Functions.

## Tworzenie projektu {#create-a-project}

1. Wybierz polecenie **Narzędzia > Azure Functions...**. Wiersz stanu pokazuje, które z `func`, zestawu .NET SDK i Azurite znaleziono.
2. Wybierz **Nowy projekt...** i wypełnij formularz: folder, w którym utworzyć projekt (**Przeglądaj...** go wskazuje), nazwę projektu, platformę docelową (`net8.0`, `net9.0` lub `net10.0`) oraz szablon wyzwalacza pierwszej funkcji. Wybierz **OK**.
3. Poczekaj. Prawdziwe `func init` i `func new` trwały na komputerze Mac z procesorem Apple silicon po około 30 sekund każde. Po zakończeniu wiersz u dołu okna mówi „Created” wraz z folderem projektu.
4. Otwórz nowy plik `.csproj` poleceniem **Plik > Otwórz > Rozwiązanie**.

**Nowa funkcja...** dodaje funkcję do projektu w otwartym rozwiązaniu, który ma plik `host.json`.

## Uruchamianie {#run-it}

Wybierz **Uruchom (func start)**. Uruchamia to `func start` w panelu **Terminal**, w folderze projektu, i wymaga zaufanego folderu. Terminal wymienia funkcje i ich adresy; funkcja HTTP odpowiada pod `http://localhost:7071/api/<name>`.

**Uruchom Azurite** uruchamia Azurite w terminalu z danymi w lokalnym folderze danych aplikacji OpenDevelop. **Użyj magazynu Azurite** ustawia `AzureWebJobsStorage` na `UseDevelopmentStorage=true` w pliku `local.settings.json` projektu. Projekt utworzony przez `func init` ma już tę wartość, więc dotyczy to projektów, które wskazują gdzie indziej.

## Co wypróbowano {#what-was-tried}

Całą ścieżkę przeszedł w OpenDevelop 6.0 w systemie macOS z Core Tools 4.17.0 i zestawem .NET 11 SDK test sterujący środowiskiem IDE: **Nowy projekt...** utworzył projekt .NET 10 z funkcją HTTP, projekt otwarto, **Nowa funkcja...** dodała funkcję czasomierza, **Użyj magazynu Azurite** zachowało ustawienie, a **Uruchom (func start)** uruchomiło projekt w terminalu, gdzie pod `http://localhost:7071/api/Function1` odpowiedział „Welcome to Azure Functions!”. Trwało to około trzech i pół minuty. Drugi przebieg, z Azurite, utworzył projekt z funkcją czasomierza, uruchomił Azurite poleceniem **Uruchom Azurite** i uruchomił projekt; host zgłosił, że działa. Trzeci przebieg utworzył projekt z funkcją kolejki, umieścił komunikat w jej kolejce, uruchomił projekt, a funkcja pobrała komunikat z kolejki. Bez Azurite ten sam rodzaj projektu zatrzymuje się przy uruchamianiu z „Connection refused” na porcie 10000. Inne szablony wypróbowano tylko ręcznie poza środowiskiem IDE, a systemów Windows i Linux nie wypróbowano.
