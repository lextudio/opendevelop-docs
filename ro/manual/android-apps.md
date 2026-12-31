# Aplicații Android: compilați și rulați în emulator

Această pagină parcurge o mică aplicație Android, de la șablon până la un emulator Android, mai întâi din linia de comandă și apoi cu **Depanare** în OpenDevelop. Pentru instalarea SDK-ului Android și crearea emulatoarelor, consultați [SDK Android și emulatoare](android.md).

![Aplicația șablonului rulând în emulatorul Android](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Prima dumneavoastră aplicație mobilă](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Ce vă trebuie mai întâi {#what-you-need-first}

- **Workload-ul Android** .NET: `dotnet workload install android`.
- SDK-ul Android (consultați [SDK Android și emulatoare](android.md)) cu platforma pe care o vizează șablonul și un emulator (AVD).
- Un **JDK 17**. Instrumentele de compilare resping unele alte versiuni; mașina folosită aici avea instalate JDK 8, 11, 17 și 25 și s-a folosit 17.

## Creați și compilați aplicația {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**La început a eșuat** cu `error XA5207: Could not find android.jar for API level 37.0`. Șablonul vizează cel mai nou nivel de API, iar compilarea căuta SDK-ul în `~/Library/Developer/Xamarin/android-sdk-macosx`, nu în `~/Library/Android/sdk`, unde îl pun Android Studio și Manager SDK din OpenDevelop. Compilările proprii ale IDE-ului găsesc acel folder (consultați [Ce SDK Android se folosește](android.md#which-android-sdk-is-used)); în linia de comandă, fie instalați platforma numită în mesaj, fie spuneți compilării unde se află SDK-ul:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Acea compilare a durat aproximativ un minut și a produs `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` face ca APK-ul să poată fi instalat cu un simplu `adb install`; fără el, o compilare Debug se așteaptă la implementarea rapidă a IDE-ului.

Porniți un emulator (**Instrumente > Manager dispozitive** sau `emulator -avd NAME`; adăugați `-no-window` pentru unul fără fereastră), apoi:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Numele activității are un hash generat; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` îl afișează pe al dumneavoastră. Aplicația a arătat „Hello, Android!”.

## Rulați-o din OpenDevelop {#run-it-from-opendevelop}

1. Alegeți **Fișier > Deschide** și selectați `AndroidApp.csproj`; OpenDevelop creează alături un `AndroidApp.sln`.
2. Porniți emulatorul. Alegerea dispozitivului pentru proiect oferă **Automată** și fiecare dispozitiv sau emulator conectat (aici `emulator-5554`).
3. Alegeți **Depanare > Rulează** (F5). Ieșirea **Depanare** a afișat „Connecting to Android debug adapter...” și apoi „Connected to Android debug adapter”, la aproximativ un minut de la pornire, iar aplicația rula în emulator.

## Ce s-a încercat {#what-was-tried}

Pe macOS (Apple silicon) cu workload-ul Android 37.2, un emulator arm64 Android 15 și OpenDevelop 6.0: compilarea din linia de comandă, instalarea și lansarea, precum și **Depanare > Rulează**, care a conectat adaptorul de depanare și a rulat aplicația. Rularea din IDE a avut loc după compilarea din linia de comandă de mai sus, așa că panoul **Depanare** nu a arătat nicio ieșire de compilare; dacă IDE-ul compilează singur cu aceeași setare a SDK-ului **nu** s-a verificat. **Neîncercate:** puncte de întrerupere într-o aplicație Android, Hot Reload, dispozitive reale, compilări de lansare și semnare, Windows și Linux, aplicații Android MAUI.
