# Publicarea unui program

Când programul este gata pentru alții, OpenDevelop poate crea ce instalează ei: o imagine de disc pentru macOS, un pachet pentru Windows sau Linux, o aplicație Android sau un folder pentru un server web.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Publicați o aplicație OpenAvalon](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Ce puteți crea {#formats}

| Rezultat | Pentru | Creat pe |
|---|---|---|
| Imagine de disc (`.dmg`) sau aplicație (`.app`, și ca `.zip`) | macOS | macOS |
| Pachet (`.msix`) | Windows și Microsoft Store | Windows |
| Pachet (`.deb`) | Debian și Ubuntu | Linux sau macOS |
| Bundle (`.aab`) sau fișier pentru instalare directă (`.apk`) | Android și Google Play | Orice sistem |
| Folder pentru un server web | Browsere | Orice sistem |

Comanda există pentru programele care folosesc OpenAvalon, pentru programele desktop Uno Platform și pentru proiectele Android și de browser. Pachetele pentru Windows și Linux au nevoie de `OpenAvalon.Sdk` 12.0.0-preview.236 sau mai nou.

Alte programe cu ferestre primesc numai formatele pentru macOS și numai dacă vizează un framework simplu, cum ar fi `net10.0`. Un proiect pentru WPF sau Windows Forms de la Microsoft, cu o țintă precum `net10.0-windows`, nu are comanda: folosiți `dotnet publish` în [Terminal](terminal.md). Un proiect ASP.NET Core are [**Publică în folder**](web-projects.md#publish).

## Publicați {#publish}

1. În panoul **Proiecte**, faceți clic dreapta pe proiect și alegeți **Publică**.
2. **Ce se creează:** alegeți rezultatul. Ceea ce nu se poate crea pe calculatorul dumneavoastră este gri, cu motivul.
3. **Despre aplicație:** introduceți numele, ID-ul aplicației, cum ar fi `com.example.notes`, și versiunea. Pentru un `.deb`, introduceți și **Responsabil pachet**, sub forma `Name <name@example.com>`. Toți cei care primesc pachetul îl pot citi. Aceste valori se salvează în fișierul de proiect.
4. **Opțiuni:** alegeți procesorul și [semnătura](#signing). Aceste alegeri sunt ale dumneavoastră și nu modifică proiectul.
5. Alegeți **Folder pentru rezultat** și porniți. Un rezultat mai vechi din acel folder este păstrat.
6. Ultima pagină listează pașii, cu o bifă și durata fiecăruia. Când s-a terminat, **Afișează în folder** deschide folderul.

Dacă eșuează, panoul **Ieșire** arată de ce.

Ultima pagină arată și comanda: este un singur `dotnet publish` cu proprietăți. Copiați-o pentru a face același lucru într-un script sau în CI. Parolele nu sunt în ea.

Pe macOS, **Personalizează** creează fișiere în proiect, cum ar fi `Platforms/macOS/Info.plist`, în care puteți adăuga mai multe informații. Ele sunt folosite de atunci înainte.

## Aveți nevoie de o semnătură? {#signing}

O semnătură spune sistemului cine a creat programul. Pentru un prim test, vă puteți lipsi de una proprie:

| Pentru | Fără propria semnătură | Cu ea |
|---|---|---|
| macOS | macOS blochează la început descărcarea. Utilizatorii o permit în **System Settings > Privacy & Security** | Se deschide normal, după ce Apple a verificat-o |
| Windows | Microsoft Store preia pachetul și îl semnează singur. În afara Store, Windows nu îl instalează | Windows îl instalează acolo unde certificatul este de încredere |
| Linux | Un `.deb` nu este semnat | |
| Android | O cheie pentru teste, numai pentru probe | Google Play îl acceptă |

Cheile și certificatele vă aparțin dumneavoastră, nu proiectului. Sunt în **Instrumente > Opțiuni > Instrumente**, pe câte o pagină pentru fiecare tip. Parolele sunt păstrate în depozitul de secrete al sistemului. Un calculator Linux fără un astfel de depozit cere parola de fiecare dată.

### macOS {#macos}

Aveți nevoie de un abonament plătit în Apple Developer Program și de o cheie App Store Connect. Alegeți **Adaugă echipă** lângă **Semnătură** și urmați pașii. Cheia are nevoie de accesul **Admin**, iar Apple oferă fișierul ei o singură dată, așa că păstrați-l într-un loc sigur. OpenDevelop îl păstrează în keychain-ul Mac-ului. Aceasta nu este conectarea cu Xcode pe care o folosesc [aplicațiile iOS](ios-apps.md#sign-the-app).

Dacă Mac-ul nu are încă un certificat **Developer ID Application**, OpenDevelop vă conduce prin cerere. Apoi semnează programul, îl trimite la Apple pentru verificare și atașează răspunsul la rezultat.

Pașii de pe ultima pagină sunt semnarea, crearea imaginii de disc, trimiterea la Apple, așteptarea verificării Apple și atașarea răspunsului. În timp ce semnează, numără fișierele, de exemplu „60 / 87”. Verificarea Apple durează de obicei câteva minute, uneori mai mult.

- Dacă macOS cere parola keychain-ului, selectați **Always Allow**. Altfel o cere din nou pentru fiecare fișier.
- macOS nu poate semna o aplicație care are lângă program, în `Contents/MacOS`, un folder cu punct în nume. OpenDevelop spune acest lucru de la început. Asemenea foldere își au locul în `Contents/Resources`.

Pentru o aplicație pe care ați compilat-o deja, folosiți **Instrumente > Semnează aplicația Mac**. Lucrează pe o copie și nu modifică aplicația însăși.

### Windows {#windows}

**Semnare Windows** listează certificatele pentru semnarea codului. Dacă cheia este pe un token de semnare, o fereastră a token-ului poate cere PIN-ul.

**Creează certificat de test** creează un certificat valabil un an. OpenDevelop îl păstrează într-un fișier, nu în depozitul de certificate Windows. Windows instalează un pachet semnat cu el numai pe calculatoarele unde certificatul este de încredere: alegeți **Salvează certificatul**, duceți fișierul acolo și acordați-i încredere chiar dumneavoastră. OpenDevelop nu face acest lucru.

Pentru Microsoft Store, alegeți **Nesemnat, pentru Microsoft Store** și introduceți **Editor** așa cum îl arată Partner Center.

### Android {#android}

**Semnare Android** are cheile dumneavoastră. **Adaugă cheie Android** creează una nouă sau o preia dintr-un fișier.

::: warning Păstrați o copie a cheii
Fiecare actualizare a unei aplicații are nevoie de aceeași cheie ca înainte. Dacă pierdeți cheia sau parola ei, este posibil să nu mai puteți actualiza aplicația. Folosiți **Salvează o copie**.
:::

Eliminarea unei chei din listă nu îi șterge fișierul.

## Ce s-a încercat {#what-was-tried}

Dezvoltatorii au încercat acestea înainte de lansarea 6.0.0:

| Rezultat | Ce s-a încercat |
|---|---|
| `.msix` | Creat cu asistentul pe Windows x64, nesemnat. Programul din el pornește; pachetul nu a fost instalat |
| `.deb` | Creat cu asistentul pe Ubuntu 26.04 pe ARM64 și cu conținutul verificat. Programul pornește. Instalarea cu `apt` nu a fost încercată |
| `.app` și `.zip` | Create pe macOS cu aceeași comandă, fără certificat. Programul nu a fost pornit |
| `.apk` | Semnat cu o cheie creată de OpenDevelop și verificat cu `apksigner` de la Google. Neinstalat |
| `.dmg`, `.aab`, folder pentru un server web | Neîncercate |
| Paginile pentru cheile Android și Windows | Adăugarea, salvarea și eliminarea unei chei Android, pe Windows și Ubuntu |

Semnarea cu un certificat Apple real a fost încercată o dată în **Semnează aplicația Mac**. Certificatul a funcționat, dar macOS a refuzat aplicația, deoarece avea lângă program un folder cu punct în nume. Verificarea Apple nu a fost încercată din această fereastră sau din **Publică**.
