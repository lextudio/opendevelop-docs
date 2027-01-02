# Aspire

[Aspire](https://aspire.dev/) uruchamia zestaw usług z jednego projektu C#, **AppHost**. Dodatek Aspire tworzy takie aplikacje i uruchamia je z OpenDevelop za pomocą Twojego własnego narzędzia wiersza polecenia `aspire`.

> **Nowość, wersja zapoznawcza.** Dodatek jest częścią wydania `v6.0.2` repozytorium [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) i działa z OpenDevelop 6.0.0 i nowszymi. Zainstaluj go z **Menedżera dodatków**, jak opisuje strona [Dodatkowe dodatki](extra-addins.md).

## Czego potrzebujesz {#what-you-need}

- **Aspire CLI**. Zobacz [jak je zainstalować](https://aspire.dev/get-started/install-cli/). Używałem wersji 17.0.2.
- Zestawu .NET SDK.
- Docker lub Podman tylko dla zasobów działających w kontenerach, takich jak pamięć podręczna Redis.

OpenDevelop szuka `aspire` w ścieżce z **Narzędzia > Opcje > Narzędzia > Aspire**, następnie w zmiennej `OD_ASPIRE`, a potem w `PATH` i zwykłych folderach instalacyjnych. Interfejs CLI używa zestawu .NET SDK wybranego w **Narzędzia > Opcje > .NET SDK**. W folderze, któremu nie ufasz, polecenia **Dodaj obsługę Aspire**, **Uruchom** i **Dodaj integrację** nie działają.

## Zacznij pracę z Aspire {#start-with-aspire}

**Nowa aplikacja.** Wybierz polecenie **Plik > Nowa aplikacja Aspire...** albo ten sam przycisk w oknie Aspire. Podaj folder i nazwę. OpenDevelop utworzy rozwiązanie startowe Aspire (AppHost, ustawienia domyślne usług, frontend WWW i interfejs API), otworzy je i ustawi AppHost jako projekt startowy. Za pierwszym razem pobiera też szablony.

**Istniejące rozwiązanie.** Wybierz polecenie **Dodaj obsługę Aspire...** w menu kontekstowym rozwiązania lub projektu WWW i zaznacz projekty, które ma uruchamiać Aspire. Do rozwiązania zostanie dodany nowy projekt AppHost, który stanie się projektem startowym. Jeśli rozwiązanie ma już AppHost, projekty zostaną do niego dodane. Twoje projekty usług nie są zmieniane. Aby połączyć jedną usługę z drugą, sam użyj `WithReference` w kodzie źródłowym AppHost.

## Uruchamianie klawiszem F5 {#run-with-f5}

Gdy AppHost jest projektem startowym, **F5** uruchamia AppHost i jego usługi .NET ze środowiska IDE, bez polecenia `aspire`. Kontenery i inne programy nadal uruchamia Aspire.

- Debuger dołącza się od startu programu do każdej usługi, która ma punkt przerwania lub używa biblioteki, która go ma. Debuguje AppHost, jeśli AppHost ma punkt przerwania. Bez punktu przerwania nic nie jest debugowane, o czym informuje okno Aspire.
- Aby debugować tylko jeden projekt, kliknij go prawym przyciskiem myszy w oknie Aspire i wybierz **Debuguj ten projekt po naciśnięciu F5**.
- Gdy debugowany jest więcej niż jeden program, zobacz [Debugowanie kilku programów](debugging.md#debug-several-programs).
- **Ctrl+F5** uruchamia wszystko bez debugera. **Shift+F5** zatrzymuje AppHost i wszystkie usługi.
- Usługa spoza rozwiązania lub pojedynczy plik C# działa, ale nie jest debugowany.
- Przeglądarka nie otwiera się sama. Użyj polecenia **Otwórz pulpit nawigacyjny Aspire** w oknie Aspire.
- Dane wyjściowe AppHost znajdują się w panelu Dane wyjściowe, w kategorii **Aspire**. Jeśli debugujesz AppHost, mają je także dane wyjściowe Debugowanie, z tokenem logowania do pulpitu nawigacyjnego. Usuń token, zanim udostępnisz te dane.

## Okno Aspire {#the-aspire-window}

Otwórz je poleceniem **Narzędzia > Aspire...**. Wiersz pod paskiem narzędzi pokazuje wersję CLI, AppHost i to, czy działa.

| Przycisk lub element menu | Działanie |
|---|---|
| **Uruchom** | Uruchamia `aspire run` w panelu Terminal. Lista pokazuje wtedy zasoby wraz z ich stanem, kondycją i punktami końcowymi. |
| **Zatrzymaj** | Zatrzymuje AppHost i jego zasoby. |
| **Dołącz debuger** | Dołącza do zaznaczonego projektu .NET. Punkty przerwania działają od tej chwili, a nie od startu programu. |
| **Śledź dzienniki zaznaczonego zasobu** | Otwiera kartę terminalu z dziennikami. |
| **Dodaj integrację** | Uruchamia `aspire add` w panelu Terminal. |
| **Sprawdź środowisko** | Uruchamia `aspire doctor` i pokazuje wynik w komunikacie. |
| **Otwórz pulpit nawigacyjny Aspire** | Otwiera pulpit nawigacyjny w przeglądarce. |

Menu kontekstowe zasobu pozwala też otworzyć go w przeglądarce oraz uruchomić, zatrzymać, uruchomić ponownie lub przebudować.

## Certyfikat deweloperski HTTPS {#the-https-development-certificate}

**Uruchom** nigdy nie zmienia tego, czemu ufa Twój komputer. Jeśli Terminal informuje, że certyfikat deweloperski HTTPS nie jest zaufany, a chcesz mu zaufać, uruchom to samodzielnie. System poprosi o hasło.

```bash
aspire certs trust
```

## Wpisy tajne {#secrets}

Polecenie `aspire describe` wypisuje całe środowisko każdego zasobu, łącznie z wpisami tajnymi. Przeczytaj jego dane wyjściowe, zanim skopiujesz je do zgłoszenia błędu.

## Co wypróbowano {#what-was-tried}

W systemie macOS z procesorem Apple silicon, z testową wersją 6.0.0 i Aspire CLI 17.0.2, bez środowiska uruchomieniowego kontenerów, przez automatyzację środowiska IDE. Sprawdzenia znajdują się w `tests/check-aspire.py`.

- **Dodaj obsługę Aspire** w rozwiązaniu z dwoma projektami WWW, **Uruchom**, dołączenie debugera i zatrzymanie w punkcie przerwania oraz **Zatrzymaj**.
- **Plik > Nowa aplikacja Aspire**, uruchomione jako polecenie, a nie kliknięte myszą.
- **Śledź dzienniki** i **Dodaj integrację** otworzyły swoje karty terminalu. Nie czytałem dzienników ani nie dodawałem integracji.

W późniejszej wersji testowej wypróbowano też F5 z punktem przerwania w każdej z dwóch usług: obie były debugowane i zatrzymały się w swoich wierszach, a **Zatrzymaj** je zakończyło. Reszty sekcji [Uruchamianie klawiszem F5](#run-with-f5) nie wypróbowano.

Nie wypróbowano: przycisku nowej aplikacji, menu pojedynczego projektu, przycisków pulpitu nawigacyjnego i punktów końcowych, wyniku polecenia **Sprawdź środowisko**, uruchamiania i zatrzymywania pojedynczych zasobów, strony opcji, zasobów w kontenerach, Windows i Linux.
