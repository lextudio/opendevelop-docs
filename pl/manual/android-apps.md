# Aplikacje na Androida: budowanie i uruchamianie w emulatorze

Ta strona prowadzi przez małą aplikację na Androida, od szablonu do emulatora Androida, najpierw z wierszem polecenia, a potem z **Debugowaniem** w OpenDevelop. Instalowanie Android SDK i tworzenie emulatorów opisuje strona [Android SDK i emulatory](android.md).

![Aplikacja z szablonu działająca w emulatorze Androida](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Twoja pierwsza aplikacja mobilna](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Czego potrzebujesz najpierw {#what-you-need-first}

- **Pakiet roboczy Android** platformy .NET: `dotnet workload install android`.
- Android SDK (zobacz [Android SDK i emulatory](android.md)) z platformą, na którą jest przeznaczony szablon, oraz emulator (AVD).
- **JDK 17**. Narzędzia budowania odrzucają niektóre inne wersje; na użytym tu komputerze były zainstalowane JDK 8, 11, 17 i 25, a użyto 17.

## Tworzenie i budowanie aplikacji {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Za pierwszym razem się nie udało**: pojawił się błąd `error XA5207: Could not find android.jar for API level 37.0`. Szablon jest przeznaczony dla najnowszego poziomu API, a budowanie szukało zestawu SDK w `~/Library/Developer/Xamarin/android-sdk-macosx`, a nie w `~/Library/Android/sdk`, gdzie umieszczają go Android Studio i Menedżer Android SDK w OpenDevelop. Własne budowania środowiska IDE znajdują ten folder (zobacz [Który Android SDK jest używany](android.md#which-android-sdk-is-used)); w wierszu polecenia zainstaluj platformę wymienioną w komunikacie albo wskaż budowaniu, gdzie jest zestaw SDK:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Budowanie zajęło około minuty i utworzyło plik `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` sprawia, że APK można zainstalować zwykłym `adb install`; bez tego kompilacja Debug oczekuje szybkiego wdrażania środowiska IDE.

Uruchom emulator (**Narzędzia > Menedżer urządzeń...** lub `emulator -avd NAME`; dodaj `-no-window`, aby uruchomić go bez okna), a następnie:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Nazwa aktywności ma wygenerowany skrót; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` wypisze Twoją. Aplikacja pokazała „Hello, Android!”.

## Uruchamianie z OpenDevelop {#run-it-from-opendevelop}

1. Wybierz polecenie **Plik > Otwórz** i wskaż `AndroidApp.csproj`; OpenDevelop utworzy obok niego `AndroidApp.sln`.
2. Uruchom emulator. Wybór urządzenia dla projektu oferuje **Automatycznie** oraz każde podłączone urządzenie lub emulator (tutaj `emulator-5554`).
3. Wybierz polecenie **Debugowanie > Uruchom** (F5). W danych wyjściowych **Debugowanie** pojawiło się „Connecting to Android debug adapter...”, a potem „Connected to Android debug adapter” mniej więcej minutę po starcie, i aplikacja działała w emulatorze.

## Co wypróbowano {#what-was-tried}

W systemie macOS (Apple silicon) z pakietem roboczym Android 37.2, emulatorem Android 15 arm64 i OpenDevelop 6.0: budowanie, instalację i uruchomienie z wiersza polecenia oraz **Debugowanie > Uruchom**, które połączyło adapter debugowania i uruchomiło aplikację. Uruchomienie w środowisku IDE odbyło się po powyższym budowaniu z wiersza polecenia, więc panel **Debugowanie** nie pokazał danych wyjściowych budowania; **nie** sprawdzono, czy środowisko IDE samo buduje z tym samym ustawieniem SDK. **Nie wypróbowano:** punktów przerwania w aplikacji na Androida, Hot Reload, prawdziwych urządzeń, kompilacji wydaniowych i podpisywania, Windows i Linux ani aplikacji MAUI na Androida.
