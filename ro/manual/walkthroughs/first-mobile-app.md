<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Prima dumneavoastră aplicație mobilă

Pregătiți instrumentele pentru Android sau iOS, apoi compilați, rulați și depanați o aplicație.

Acesta este ghidul pas cu pas **Prima dumneavoastră aplicație mobilă** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Instalați pachetul de lucru .NET {#workload}

Deschideți panoul „Terminal” și rulați această linie pentru Android:

```bash
dotnet workload install android
```

Pentru iOS aveți nevoie de un Mac și de această linie:

```bash
dotnet workload install ios
```

Dacă comanda cere drepturi de administrator, puneți sudo înaintea ei pe macOS și Linux sau rulați-o ca administrator pe Windows.

## 2. Instalați instrumentele platformei {#tools}

Android: instalați un JDK 17. Apoi alegeți Unelte > Manager SDK Android, bifați cea mai nouă platformă și, în fila Tools, Platform-Tools, Build-Tools și Emulator, apoi apăsați „Aplică modificările”.

iOS: instalați Xcode din App Store și deschideți-l o dată.

## 3. Pregătiți un dispozitiv {#device}

Deschideți „Manager dispozitive”, creați un emulator Android sau un simulator iOS și porniți-l. Prima pornire durează câteva minute.

Buton în IDE: **Manager dispozitive**

## 4. Creați aplicația {#create}

Alegeți Fișier > Nou > Soluție, apoi „Android Application” sau „iOS Application”. Introduceți un nume și creați soluția.

## 5. Alegeți unde rulează {#target}

Lista de lângă butonul de rulare din bara de instrumente conține dispozitivele, emulatoarele și simulatoarele. „Automată” alege unul care este pregătit.

## 6. Rulați aplicația {#run}

Apăsați F5. OpenDevelop compilează aplicația, o instalează pe dispozitiv și o pornește. Prima dată durează câteva minute; panoul „Jurnal Ieșiri” arată unde a ajuns.

## 7. Opriți la un punct de întrerupere {#breakpoint}

Puneți un punct de întrerupere în MainActivity.cs, în metoda OnCreate, sau pentru iOS în AppDelegate.cs, în metoda FinishedLaunching. Apăsați din nou F5. Depanatorul funcționează ca la un program de pe acest computer.

## 8. Modificați aplicația {#change}

Căutați în proiect "Hello, Android!" sau "Hello, iOS!", scrieți un text propriu și apăsați F5.

## 9. Rulați-o pe propriul telefon {#phone}

Android: activați depanarea USB în opțiunile pentru dezvoltatori ale telefonului și conectați-l.

iOS: asociați iPhone-ul sau iPad-ul cu Mac-ul. Proiectul are nevoie și de o identitate de semnare și de un profil de provizionare.

Telefonul apare apoi în lista de lângă butonul de rulare.

[Mai multe despre dispozitivele iOS](../../../manual/ios-apps.md)

## Mai multe informații {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
