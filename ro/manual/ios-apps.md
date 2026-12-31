# Aplicații iOS: compilați și rulați în Simulator

Această pagină parcurge o mică aplicație iOS, de la șablon până la iOS Simulator, mai întâi din linia de comandă și apoi cu **Depanare** în OpenDevelop. Are nevoie de un Mac: instrumentele iOS folosesc Xcode.

![Aplicația șablonului rulând în iOS Simulator](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Prima dumneavoastră aplicație mobilă](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Ce vă trebuie mai întâi {#what-you-need-first}

- Un Mac cu **Xcode** instalat și deschis o dată, astfel încât să fi acceptat licența și să fi instalat simulatoarele.
- **Workload-ul iOS** .NET: `dotnet workload install ios`. Verificați cu `dotnet workload list`.
- OpenDevelop nu are nevoie de o identitate de semnare sau de un cont Apple pentru Simulator. Un dispozitiv real are nevoie: consultați [Depanați pe un iPhone sau iPad](#debug-on-an-iphone-or-ipad).

## Creați și compilați aplicația {#create-and-build-the-app}

Într-un terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

Prima compilare a durat aproximativ un minut. A afișat un singur avertisment, că fișierul de setări Xamarin `Settings.plist` este depreciat; compilarea a reușit totuși. Aplicația este în `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Pe un Mac Intel folosiți `iossimulator-x64`.

Pentru a o pune manual pe un Simulator:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Aplicația a arătat „Hello, iOS!”.

## Rulați-o din OpenDevelop {#run-it-from-opendevelop}

1. Alegeți **Fișier > Deschide** și selectați `IosApp.csproj`. OpenDevelop creează alături un `IosApp.sln`.
2. Sub **Depanare > iOS Simulator**, opțiunile sunt **Automată** și fiecare simulator pe care îl listează `xcrun simctl`, fiecare cu versiunea iOS. Cel pornit are un punct. Alegeți unul sau lăsați **Automată**.
3. Alegeți **Depanare > Rulează** (F5). Ieșirea **Depanare** arată compilarea, apoi „Installing on iPhone 17 (iOS 27.2)...”, iar aplicația pornește în Simulator cu depanatorul atașat.

**Aveți răbdare prima dată.** Cu **Automată**, OpenDevelop a ales un iPhone 17 cu iOS 27.2 care nu fusese pornit niciodată. Pasul de instalare a durat aproximativ cinci minute până să apară aplicația, iar ieșirea **Depanare** nu a arătat nimic nou între timp. Un simulator pornit anterior și o a doua rulare au fost mult mai rapide: numai compilarea a durat șapte secunde. Dacă așteptarea vă îngrijorează, porniți dumneavoastră simulatorul o dată (`xcrun simctl boot ...` și `xcrun simctl bootstatus ... -b`) înaintea primei rulări.

## Depanați pe un iPhone sau iPad {#debug-on-an-iphone-or-ipad}

Acolo aplicația nu este un proces al Mac-ului, așa că depanatorul nu se poate atașa la ea din exterior. OpenDevelop pune în aplicație un mic agent (`SharpDbg.IosAgent`). Agentul rulează în interiorul aplicației și comunică cu IDE-ul prin cablul USB sau prin Wi-Fi.

**Ce vă trebuie.**

- Tot ce este mai sus și dispozitivul asociat cu Mac-ul. Conectați-l cu un cablu USB sau aveți-l în aceeași rețea cu Mac-ul.
- Un cont Apple cu care Xcode este conectat. Unul gratuit este suficient pentru a încerca aplicația: consultați [Semnați aplicația](#sign-the-app).

**Pași.**

1. Sub **Depanare > Dispozitiv iOS** sau în lista derulantă de lângă **Rulează** din bara de instrumente, dispozitivele asociate pe care le cunoaște `devicectl` sunt listate lângă simulatoare. Un punct marchează unul la care se poate ajunge, prin cablu sau Wi-Fi. Alegeți dispozitivul. Alegerea este stocată odată cu proiectul. Dacă aplicația nu are încă un profil de aprovizionare valid pentru dispozitiv, OpenDevelop întreabă [cum să o semneze](#sign-the-app) când apăsați F5.
2. Apăsați F5. OpenDevelop compilează aplicația pentru `ios-arm64` cu agentul în interior, astfel încât SDK-ul iOS să le semneze pe amândouă. Pornește aplicația cu `devicectl` și se conectează la agent. Cu un cablu conectat, folosește cablul. Ieșirea aplicației apare în panoul **Depanare**.
3. Puneți puncte de întrerupere, rulați pas cu pas și examinați variabile. **Depanare > Oprește procesul** încheie aplicația pe dispozitiv.

**Bine de știut.**

- **iOS încheie o aplicație care are nevoie de aproximativ 20 de secunde ca să pornească,** iar timpul petrecut la un punct de întrerupere contează. Când m-am oprit în `FinishedLaunching` mai mult de atât, aplicația dispăruse, iar sesiunea de depanare s-a încheiat. După pornire nu mai există o asemenea limită: am ținut aplicația la un punct de întrerupere într-un cronometru 40 de secunde și a continuat.
- **Automată** înseamnă întotdeauna un simulator. Un dispozitiv pe care l-ați ales și care nu este conectat este o eroare. OpenDevelop nu alege niciodată altul în locul dumneavoastră.
- Aplicația așteaptă până la 15 secunde ca IDE-ul să se conecteze, deoarece iOS încheie o aplicație care durează prea mult să pornească.
- Prin Wi-Fi, depanatorul folosește tunelul criptat pe care macOS îl păstrează între Mac și un dispozitiv asociat. Portul de depanare nu este deschis altora din rețea.
- Atașarea la o aplicație care rulează deja pe dispozitiv nu este acceptată.
- Dacă F5 imediat după deschiderea soluției eșuează cu `NETSDK1047`, apăsați din nou. Mi s-a întâmplat o dată.

**Ce funcționează și ce nu.** Am încercat acest lucru pe un iPad Pro (10,5 inchi) cu iOS 17.7 prin USB, de pe un Mac cu Apple silicon și Xcode 27.2, cu o compilare de dezvoltare.

| Funcționează | Nu funcționează pe un dispozitiv |
|---|---|
| Puncte de întrerupere, și unul adăugat în timp ce aplicația rulează, puncte de întrerupere de funcție și un mesaj în jurnal la un punct de întrerupere | O valoare nouă în fereastra **Variabile locale** |
| Pas peste, în interior și în afară și **Întrerupe** | Setarea următoarei instrucțiuni |
| Variabile locale, membrii unui obiect, Variabile automate și valorile din editor | Memorie, Registre și Dezasamblare |
| Evaluarea unei expresii, și a uneia care apelează o metodă sau atribuie o valoare, cum ar fi `count = 5` | |
| Stiva de apeluri, fire de execuție, stive paralele și module încărcate | |
| Oprirea la o excepție tratată, cu tipul și mesajul ei pe un card | |
| Ieșirea aplicației, **Rulează fără depanator** și pornirea din nou a unei aplicații care rulează deja | |
| **Repornește**, care compilează proiectul și pornește din nou aplicația. A durat 100 de secunde | |

**Prin Wi-Fi**, acestea au fost testate pe un iPad cu iOS 17.7: pornire, un punct de întrerupere, variabile locale, un mesaj în jurnal la un punct de întrerupere, **Repornește** și **Oprește procesul**.

**Neîncercate:** un iPhone, versiuni mai noi de iOS, configurația Release, condiții pe punctele de întrerupere și un dispozitiv neconectat.

## Semnați aplicația {#sign-the-app}

Apple permite unei aplicații să ruleze pe un dispozitiv numai când a semnat-o o echipă. Echipele provin din conturile din Xcode, deoarece Apple permite numai Xcode să se conecteze la un cont Apple.

**Instrumente > Opțiuni > Instrumente > Semnare iOS** listează echipele din Xcode. Dacă a dumneavoastră lipsește, faceți clic pe butonul **Autentificare cu Xcode** de lângă **Echipe**. Fereastra vă conduce prin conectare și se încheie când Xcode are o echipă nouă. Introduceți parola în Xcode; OpenDevelop nu o vede. Pentru a elimina o echipă, deconectați-vă în Xcode.

| Cont | Bine de știut |
|---|---|
| Gratuit | Un profil este valabil 7 zile și cel mult 3 astfel de aplicații pot fi pe un dispozitiv |
| O echipă din Apple Developer Program (plătită) | OpenDevelop creează și un certificat de dezvoltare și înregistrează dispozitivul, când acestea lipsesc |

Când porniți o aplicație care nu are un profil valid pentru dispozitiv, se deschide fereastra **Semnare pentru un dispozitiv iOS**:

1. Alegeți echipa.
2. Verificați **ID aplicație**, de exemplu `com.example.app`. Nu trebuie să aparțină altei echipe.
3. Alegeți **Creează și continuă**.

Aceasta creează ID-ul de aplicație și un profil de dezvoltare în contul Apple. **Folosește un simulator** pornește de data aceasta aplicația acolo.

- Cu **Reînnoiește automat la expirare**, OpenDevelop creează un profil nou la următoarea pornire după ce cel vechi a expirat. Pentru a-l opri să creeze profiluri, alegeți **Folosește doar profilurile existente** la **Profiluri de aprovizionare** în opțiuni.
- OpenDevelop păstrează echipa și ID-ul de aplicație în propriile setări ale proiectului, nu în fișierul de proiect.
- Un proiect care își numește propriul `CodesignKey` sau `CodesignProvision` este lăsat așa cum este.
- Aici nu este nevoie de o cheie App Store Connect. Ea este numai pentru [aplicațiile Mac](publishing.md#macos).

Conectarea cu Xcode a fost încercată pe un Mac. Dezvoltatorii au creat și un profil pentru o aplicație care apoi a rulat pe un iPad. Au făcut-o cu o comandă, nu cu F5 și fereastra **Semnare pentru un dispozitiv iOS**, care nu a fost încercată.

## Ce s-a încercat {#what-was-tried}

Pe macOS (Apple silicon) cu Xcode 27.2, workload-ul iOS 27.2, OpenDevelop 6.0 și șablonul de mai sus: compilarea din linia de comandă, instalarea și lansarea pe un simulator iOS 26.5; și **Depanare > Rulează** în IDE, care a compilat, a instalat pe un simulator iOS 27.2 și a ajuns la „debugging” cu aplicația rulând. **Neîncercate:** puncte de întrerupere într-o aplicație iOS în Simulator, Hot Reload, compilări de lansare și App Store, un Mac Intel, aplicații iOS MAUI (consultați [Designere](designers.md) pentru designerul MAUI).
