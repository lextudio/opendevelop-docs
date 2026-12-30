<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Twoja pierwsza aplikacja mobilna

Przygotuj narzędzia dla Androida lub iOS, a potem zbuduj, uruchom i debuguj aplikację.

To jest przewodnik **Twoja pierwsza aplikacja mobilna** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Zainstaluj pakiet roboczy .NET {#workload}

Otwórz panel „Terminal” i wykonaj ten wiersz dla Androida:

```bash
dotnet workload install android
```

Do iOS potrzebujesz komputera Mac i tego wiersza:

```bash
dotnet workload install ios
```

Jeśli polecenie wymaga uprawnień administratora, w systemach macOS i Linux poprzedź je sudo, a w Windows uruchom jako administrator.

## 2. Zainstaluj narzędzia platformy {#tools}

Android: zainstaluj JDK 17. Następnie wybierz Narzędzia > Menedżer Android SDK, zaznacz najnowszą platformę oraz Platform-Tools, Build-Tools i Emulator na karcie Tools i naciśnij „Zastosuj zmiany”.

iOS: zainstaluj Xcode z App Store i otwórz go raz.

## 3. Przygotuj urządzenie {#device}

Otwórz „Menedżer urządzeń”, utwórz emulator Androida lub symulator iOS i uruchom go. Pierwsze uruchomienie trwa kilka minut.

Przycisk w środowisku IDE: **Menedżer urządzeń**

## 4. Utwórz aplikację {#create}

Wybierz Plik > Nowy > Rozwiązanie, a następnie „Android Application” lub „iOS Application”. Podaj nazwę i utwórz rozwiązanie.

## 5. Wybierz, gdzie ma działać {#target}

Lista obok przycisku uruchamiania na pasku narzędzi zawiera urządzenia, emulatory i symulatory. „Automatycznie” wybiera to, które jest gotowe.

## 6. Uruchom aplikację {#run}

Naciśnij F5. OpenDevelop buduje aplikację, instaluje ją na urządzeniu i uruchamia. Za pierwszym razem trwa to kilka minut; panel „Dane wyjściowe” pokazuje postęp.

## 7. Zatrzymaj się na punkcie przerwania {#breakpoint}

Ustaw punkt przerwania w MainActivity.cs, w metodzie OnCreate, a dla iOS w AppDelegate.cs, w metodzie FinishedLaunching. Ponownie naciśnij F5. Debuger działa tak samo jak z programem na tym komputerze.

## 8. Zmień aplikację {#change}

Wyszukaj w projekcie "Hello, Android!" lub "Hello, iOS!", wpisz własny tekst i naciśnij F5.

## 9. Uruchom ją na własnym telefonie {#phone}

Android: włącz debugowanie USB w opcjach programisty telefonu i podłącz go.

iOS: sparuj iPhone'a lub iPada z Makiem. Projekt potrzebuje też tożsamości podpisywania i profilu aprowizacji.

Telefon pojawi się wtedy na liście obok przycisku uruchamiania.

[Więcej o urządzeniach iOS](../../../manual/ios-apps.md)

## Więcej informacji {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
