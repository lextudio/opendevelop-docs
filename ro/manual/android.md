# SDK Android și emulatoare

Două ferestre ale OpenDevelop se ocupă de instrumentele Android: **Manager SDK Android** instalează și elimină părțile SDK-ului Android, iar **Manager dispozitive** listează dispozitivele pe care le pot viza designerele, inclusiv emulatoarele Android. Amândouă pornesc instrumentele din linia de comandă ale SDK-ului Android (`sdkmanager`, `avdmanager`) și arată ce raportează acestea.

Aceste ferestre au fost încercate pe macOS (Apple silicon) cu un SDK Android deja instalat în `~/Library/Android/sdk` și cu OpenDevelop 5.9.8 și o versiune de test 6.0.0, după cum se notează mai jos. Windows și Linux nu au fost încercate.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Prima dumneavoastră aplicație mobilă](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Deschideți ferestrele {#open-the-windows}

Ambele intrări sunt în meniul **Instrumente**: **Manager SDK Android** și **Manager dispozitive**.

## Ce SDK Android se folosește {#which-android-sdk-is-used}

Compilările și depanarea din IDE folosesc același SDK. IDE-ul îl ia pe primul dintre acestea:

1. `AndroidSdkDirectory`, dacă proiectul îl setează.
2. O variabilă de mediu `AndroidSdkDirectory` cu care a fost pornit IDE-ul.
3. Folderul pe care l-ați ales în Manager SDK Android.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Folderul obișnuit al sistemului, de exemplu `~/Library/Android/sdk` pe macOS.

Pentru folderele din punctele 3–6, un folder fără `platform-tools/adb` sau fără `platforms` este omis, fără niciun mesaj care să spună acest lucru. O compilare din linia de comandă nu citește alegerea din Manager SDK.

Pe macOS cu Apple silicon, o aplicație Android nouă s-a compilat în IDE fără nicio setare de SDK, în timp ce `dotnet build` din linia de comandă a eșuat cu XA5207 pe aceeași mașină. Nu am încercat ordinea de mai sus și nici depanarea.

## Manager SDK Android {#android-sdk-manager}

![Fereastra Manager SDK Android](../../manual/images/android-sdk-manager.png)

Fereastra are titlul **SDK-uri și instrumente Android**. De sus în jos:

- **Android SDK Location** este o casetă cu o listă derulantă și un buton **...** pentru a răsfoi la folder. SDK-ul de test, din `~/Library/Android/sdk`, a fost găsit fără nicio setare.
- Filele **Platforme** și **Instrumente**. Fiecare este un arbore cu coloanele Nume, Versiune, Dimensiune și Stare. Indicația de deasupra arborelui spune „Bifați sau debifați elementele pentru a instala sau elimina.”
- Un buton în stânga jos care spune, de exemplu, „2 actualizări disponibile”, contorul „Instalare: 0” și butonul **Aplică modificările**. **Aplică modificările** este estompat în captură, unde nu este bifat nimic.

Fila **Platforme** are câte un nod pentru fiecare nivel de API, de exemplu „API Level 36” și „Android 15.0 (API 35)”, și un nod pentru fiecare versiune preliminară. Un pătrat plin în caseta de selectare înseamnă că unele pachete de sub nod sunt instalate, dar nu toate.

Pe mașina de test, instrumentul a listat 613 pachete, dintre care 13 instalate: trei platforme, patru versiuni de Build-Tools, Platform-Tools, două versiuni de Command-line Tools, Emulator, o imagine de sistem și un NDK. Citirea listei durează câteva secunde.

### Instalați și eliminați pachete {#install-and-remove-packages}

Bifați pachetul sau debifați unul instalat și apăsați **Aplică modificările**. Coloana Stare a arătat „Urmează să fie instalate” cât timp rula instalarea, apoi „Instalate”. Nu am văzut textul din timpul unei eliminări.

Am încercat acest lucru cu pachetul mic `sources;android-30` („Sources for Android 30”). A arătat „Urmează să fie instalate”, apoi „Instalate” după aproximativ 20 de secunde, iar folderul `~/Library/Android/sdk/sources/android-30` exista. L-am eliminat la fel, iar folderul a dispărut. Aceasta a fost într-o versiune de test 6.0.0. Dezvoltatorii OpenDevelop spun că instalarea unui pachet în 5.9.8 putea eșua cu „Broken pipe”; nu am încercat acest lucru în 5.9.8. Pachetele mai mari și imaginile de sistem nu au fost încercate.

Neîncercate: fila **Instrumente**, butonul **...**, alegerea altei locații a SDK-ului și butonul „Updates Available”.

## Manager dispozitive {#device-manager}

![Fereastra Manager dispozitive](../../manual/images/android-device-manager.png)

Fereastra are titlul **Gestionează dispozitivele**. Are o singură listă pentru toate tipurile de dispozitive:

- **Acest computer**,
- **Simulatoare iOS**, cu runtime-ul și starea lor,
- **Emulatoare Android**, cu nivelul de API și starea lor.

O linie deasupra listei spune dacă fiecare sursă este pregătită, de exemplu „iOS simulators: ready   Android emulators: ready”. Lista emulatoarelor Android apare la câteva secunde după deschiderea ferestrei. Fereastra o citește rulând `avdmanager list avd`. Pe mașina de test a arătat singurul dispozitiv virtual existent, `maui_preview_35`, cu runtime-ul „Android API 35” și starea Shutdown. Am verificat că `avdmanager` listează același dispozitiv.

Butoanele din dreapta sunt **Pornește**, **Oprește**, **Editează**, **Șterge** și **Ascunde din selectoare**, apoi **New iOS simulators...** și **Emulator Android nou**, și **Reîmprospătează**. Primele cinci acționează asupra liniei selectate și sunt estompate cât timp nu este selectat nimic. **Reîmprospătează** citește din nou toate sursele; a fost încercat, iar lista a rămas aceeași.

Nu am putut selecta o linie cu mouse-ul în test, așa că **Pornește**, **Oprește**, **Editează**, **Șterge** și **Ascunde din selectoare** nu au fost încercate.

### Emulator Android nou {#new-android-emulator}

![Fereastra Create Android Virtual Device](../../manual/images/android-new-emulator.png)

**Emulator Android nou** deschide fereastra **Create Android Virtual Device**:

- În stânga: **Nume**, **Dispozitiv de bază**, **Procesor**, **SO** și casetele de selectare **Google APIs** și **Google Play Store**.
- La mijloc: un tabel de proprietăți cu o valoare pentru fiecare (Battery, camere, nuclee CPU, GPS, modul de emulare GPU, densitatea LCD, Memory (RAM), dimensiunea cardului SD și altele), un buton la capătul fiecărui rând pentru a o elimina și **Adaugă proprietate** cu un buton **Adaugă** pentru altele.
- În dreapta: **Detalii**.
- **Anulează** și **Salvează** jos.

În test, casetele **Dispozitiv de bază** și **SO** erau goale la deschiderea ferestrei, iar **Procesor** arăta `x86_64`, deși Mac-ul are un procesor arm64, iar imaginea de sistem instalată este pentru arm64. Singura imagine instalată era `arm64-v8a`; nu am verificat dacă fereastra o oferă. Nu am completat formularul, nu am apăsat **Salvează** și nu am pornit un emulator.

## Ce nu s-a încercat {#what-was-not-tried}

- Crearea, editarea, pornirea, oprirea și ștergerea unui dispozitiv virtual.
- Manager dispozitive pe Windows și Linux și Manager SDK Android pe orice alt sistem decât macOS.
- Rularea unui program pe un emulator sau pe un telefon.
