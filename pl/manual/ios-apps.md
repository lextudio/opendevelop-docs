# Aplikacje na iOS: budowanie i uruchamianie w symulatorze

Ta strona prowadzi przez małą aplikację na iOS, od szablonu do symulatora iOS, najpierw z wierszem polecenia, a potem z **Debugowaniem** w OpenDevelop. Wymaga komputera Mac: narzędzia iOS korzystają z Xcode.

![Aplikacja z szablonu działająca w symulatorze iOS](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Twoja pierwsza aplikacja mobilna](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Czego potrzebujesz najpierw {#what-you-need-first}

- Komputera Mac z **Xcode** zainstalowanym i otwartym przynajmniej raz, aby zaakceptowano licencję i zainstalowano symulatory.
- **Pakietu roboczego iOS** platformy .NET: `dotnet workload install ios`. Sprawdź poleceniem `dotnet workload list`.
- OpenDevelop nie potrzebuje do symulatora tożsamości podpisywania ani konta Apple. Prawdziwe urządzenie ich potrzebuje: zobacz [Debugowanie na iPhonie lub iPadzie](#debug-on-an-iphone-or-ipad).

## Tworzenie i budowanie aplikacji {#create-and-build-the-app}

W terminalu:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

Pierwsze budowanie trwało około minuty. Wypisało jedno ostrzeżenie, że plik ustawień Xamarin `Settings.plist` jest przestarzały; budowanie i tak się udało. Aplikacja jest w `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Na komputerze Mac z procesorem Intel użyj `iossimulator-x64`.

Aby ręcznie umieścić ją w symulatorze:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Aplikacja pokazała „Hello, iOS!”.

## Uruchamianie z OpenDevelop {#run-it-from-opendevelop}

1. Wybierz **Plik > Otwórz** i wskaż `IosApp.csproj`. OpenDevelop utworzy obok niego `IosApp.sln`.
2. W **Debugowanie > Symulator iOS** dostępne są **Automatycznie** oraz każdy symulator wymieniany przez `xcrun simctl`, każdy ze swoją wersją iOS. Uruchomiony ma kropkę. Wybierz jeden albo zostaw **Automatycznie**.
3. Wybierz **Debugowanie > Uruchom** (F5). Dane wyjściowe **Debugowanie** pokazują budowanie, potem „Installing on iPhone 17 (iOS 27.2)...”, a aplikacja uruchamia się w symulatorze z dołączonym debugerem.

**Za pierwszym razem uzbrój się w cierpliwość.** Przy ustawieniu **Automatycznie** OpenDevelop wybrał iPhone 17 z iOS 27.2, który nigdy nie był uruchamiany. Instalacja trwała około pięciu minut, zanim aplikacja się pojawiła, a dane wyjściowe **Debugowanie** nie pokazywały w tym czasie niczego nowego. Symulator uruchamiany wcześniej i drugie uruchomienie były znacznie szybsze: samo budowanie trwało siedem sekund. Jeśli czekanie Cię niepokoi, uruchom raz symulator samodzielnie (`xcrun simctl boot ...` i `xcrun simctl bootstatus ... -b`) przed pierwszym uruchomieniem.

## Debugowanie na iPhonie lub iPadzie {#debug-on-an-iphone-or-ipad}

Aplikacja nie jest tam procesem Twojego komputera Mac, więc debuger nie może dołączyć się do niej z zewnątrz. OpenDevelop umieszcza w aplikacji małego agenta (`SharpDbg.IosAgent`). Agent działa wewnątrz aplikacji i komunikuje się ze środowiskiem IDE przez kabel USB lub Wi-Fi.

**Czego potrzebujesz.**

- Wszystkiego powyższego oraz urządzenia sparowanego z komputerem Mac. Połącz je kablem USB lub miej w tej samej sieci co Mac.
- Konta Apple, do którego zalogowany jest Xcode. Bezpłatne wystarczy, aby wypróbować aplikację: zobacz [Podpisywanie aplikacji](#sign-the-app).

**Kroki.**

1. W **Debugowanie > Urządzenie z iOS** lub na liście rozwijanej obok **Uruchom** na pasku narzędzi obok symulatorów wymienione są sparowane urządzenia znane `devicectl`. Kropka oznacza urządzenie, do którego można się dostać kablem lub przez Wi-Fi. Wybierz swoje urządzenie. Wybór jest zapisywany w projekcie. Jeśli aplikacja nie ma jeszcze ważnego profilu aprowizacji dla urządzenia, po naciśnięciu F5 OpenDevelop pyta, [jak ją podpisać](#sign-the-app).
2. Naciśnij F5. OpenDevelop buduje aplikację dla `ios-arm64` z agentem w środku, aby zestaw iOS SDK podpisał obie części. Uruchamia aplikację za pomocą `devicectl` i łączy się z agentem. Gdy kabel jest podłączony, używa kabla. Dane wyjściowe aplikacji pojawiają się w panelu **Debugowanie**.
3. Ustawiaj punkty przerwania, krokuj i przeglądaj zmienne. **Debugowanie > Zatrzymaj proces** kończy aplikację na urządzeniu.

**Warto wiedzieć.**

- **iOS kończy aplikację, której uruchomienie trwa około 20 sekund,** a czas na punkcie przerwania się liczy. Gdy zatrzymałem się w `FinishedLaunching` dłużej, aplikacji już nie było i sesja debugowania się skończyła. Po uruchomieniu nie ma takiego limitu: trzymałem aplikację w punkcie przerwania w czasomierzu przez 40 sekund i działała dalej.
- **Automatycznie** zawsze oznacza symulator. Wybrane urządzenie, które nie jest podłączone, to błąd. OpenDevelop nigdy nie wybiera za Ciebie innego.
- Aplikacja czeka do 15 sekund na połączenie środowiska IDE, ponieważ iOS kończy aplikację, która uruchamia się zbyt długo.
- Przez Wi-Fi debuger używa szyfrowanego tunelu, który macOS utrzymuje między komputerem Mac a sparowanym urządzeniem. Port debugowania nie jest otwarty dla innych w sieci.
- Dołączanie do aplikacji już działającej na urządzeniu nie jest obsługiwane.
- Jeśli F5 zaraz po otwarciu rozwiązania kończy się błędem `NETSDK1047`, naciśnij ponownie. Zdarzyło mi się to raz.

**Co działa, a co nie.** Wypróbowałem to na iPadzie Pro (10,5 cala) z iOS 17.7 przez USB, z komputera Mac z procesorem Apple silicon i Xcode 27.2, na kompilacji rozwojowej.

| Działa | Nie działa na urządzeniu |
|---|---|
| Punkty przerwania, także dodane w trakcie działania aplikacji, punkty przerwania funkcji i komunikat dziennika w punkcie przerwania | Nowa wartość w oknie **Zmienne lokalne** |
| Przekrocz, Wkrocz i Wyjdź oraz **Przerwij** | Ustawianie następnej instrukcji |
| Zmienne lokalne, składowe obiektu, Automatyczne i wartości w edytorze | Pamięć, Rejestry i Dezasemblacja |
| Obliczanie wyrażenia, także wywołującego metodę lub przypisującego wartość, takiego jak `count = 5` | |
| Stos wywołań, wątki, stosy równoległe i załadowane moduły | |
| Zatrzymywanie na obsłużonym wyjątku z jego typem i komunikatem na karcie | |
| Dane wyjściowe aplikacji, **Uruchom bez debugera** i ponowne uruchomienie już działającej aplikacji | |
| **Uruchom ponownie**, które buduje projekt i uruchamia aplikację od nowa. Trwało to 100 sekund | |

**Przez Wi-Fi** te funkcje przetestowano na jednym iPadzie z iOS 17.7: uruchamianie, punkt przerwania, zmienne lokalne, komunikat dziennika w punkcie przerwania, **Uruchom ponownie** i **Zatrzymaj proces**.

**Nie wypróbowano:** iPhone’a, nowszych wersji iOS, konfiguracji Release, warunków w punktach przerwania ani niepodłączonego urządzenia.

## Podpisywanie aplikacji {#sign-the-app}

Apple pozwala aplikacji działać na urządzeniu tylko wtedy, gdy podpisał ją zespół. Zespoły pochodzą z kont w Xcode, ponieważ Apple pozwala logować się na konto Apple tylko w Xcode.

**Narzędzia > Opcje > Narzędzia > Podpisywanie iOS** wymienia zespoły Xcode. Jeśli nie ma tam Twojego, kliknij przycisk **Zaloguj się przez Xcode** obok **Zespoły**. Okno prowadzi przez logowanie i kończy się, gdy Xcode ma nowy zespół. Hasło wpisujesz w Xcode; OpenDevelop go nie widzi. Aby usunąć zespół, wyloguj się w Xcode.

| Konto | Warto wiedzieć |
|---|---|
| Bezpłatne | Profil jest ważny 7 dni, a na urządzeniu mogą być najwyżej 3 takie aplikacje |
| Zespół programu Apple Developer Program (płatny) | OpenDevelop tworzy też certyfikat deweloperski i rejestruje urządzenie, gdy ich brakuje |

Gdy uruchamiasz aplikację bez ważnego profilu dla urządzenia, otwiera się okno **Podpisz dla urządzenia z iOS**:

1. Wybierz zespół.
2. Sprawdź **Identyfikator aplikacji**, taki jak `com.example.app`. Nie może należeć do innego zespołu.
3. Wybierz **Utwórz i kontynuuj**.

Tworzy to identyfikator aplikacji i profil deweloperski na Twoim koncie Apple. **Użyj symulatora** tym razem uruchamia aplikację w symulatorze.

- Przy opcji **Odnawiaj automatycznie po wygaśnięciu** OpenDevelop tworzy nowy profil przy następnym uruchomieniu po wygaśnięciu starego. Aby nie tworzył profili, w opcjach w **Profile aprowizacji** wybierz **Używaj tylko istniejących**.
- OpenDevelop przechowuje zespół i identyfikator aplikacji w Twoich własnych ustawieniach projektu, a nie w pliku projektu.
- Projekt, który sam podaje `CodesignKey` lub `CodesignProvision`, pozostaje bez zmian.
- Klucz App Store Connect nie jest tu potrzebny. Służy tylko do [aplikacji na Mac](publishing.md#macos).

Logowanie przez Xcode wypróbowano na komputerze Mac. Programiści utworzyli też profil dla aplikacji, która potem działała na iPadzie. Zrobili to poleceniem, a nie klawiszem F5 i oknem **Podpisz dla urządzenia z iOS**, którego nie wypróbowano.

## Co wypróbowano {#what-was-tried}

W systemie macOS (Apple silicon) z Xcode 27.2, pakietem roboczym iOS 27.2, OpenDevelop 6.0 i powyższym szablonem: budowanie, instalację i uruchomienie z wiersza polecenia na symulatorze iOS 26.5 oraz **Debugowanie > Uruchom** w środowisku IDE, które zbudowało aplikację, zainstalowało ją na symulatorze iOS 27.2 i doszło do etapu „debugging” z działającą aplikacją. **Nie wypróbowano:** punktów przerwania w aplikacji na iOS w symulatorze, Hot Reload, kompilacji wydaniowych i App Store, komputera Mac z procesorem Intel ani aplikacji MAUI na iOS (o projektancie MAUI zobacz [Projektanci](designers.md)).
