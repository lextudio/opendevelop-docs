# Suplimente adiționale (previzualizare)

Depozitul [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publică suplimente care nu sunt livrate în pachetul OpenDevelop. Instalați-le din **Managerul de suplimente** când aveți nevoie de ele.

> **Mai puțin stabile, mai puțin suport.** Aceste suplimente sunt mai puțin stabile decât suplimentele care vin cu OpenDevelop. Au și mai puțin suport. Așteptați-vă la părți lipsă, etichete netraduse și funcții care nu funcționează pe toate platformele. Raportați problemele în [problemele (issues) OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Instalați-le {#install-them}

OpenDevelop 6.0 are încredere în `lextudio/opendevelop-addins` din start. Suplimentele sale sunt listate sub **Disponibile** în **Instrumente > Managerul de suplimente**. Vin din lansările GitHub ale acelui depozit, ca fișiere `.odaddin`.

1. Deschideți **Instrumente > Managerul de suplimente**.
2. Selectați un supliment în **Disponibile** și alegeți **Instalează**. Nu apare nicio casetă de confirmare.
3. Reporniți OpenDevelop. Suplimentul se încarcă după repornire.

Managerul oferă cea mai nouă lansare a depozitului. Dacă încă arată una mai veche sau nu arată un supliment nou, alegeți **Reîmprospătează**: lista poate proveni de la o vizită anterioară.

Lansarea curentă este `v6.0.2` și funcționează cu OpenDevelop 6.0.0 și mai nou. Adaugă nouă suplimente: Python, PowerShell, depanatorul Firefox, designerul .NET MAUI, Aspire, Azure Functions, AWS Lambda, Google Cloud și Copilot CLI for Chat. Celelalte suplimente sunt aceleași ca în `v6.0.1`. Notele de lansare pentru [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) și [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) enumeră modificările și problemele cunoscute.

Un supliment care nu acceptă sistemul dumneavoastră nu se instalează. Pe macOS, **C++ Binding** arată „Cpp Binding cannot be installed here: it supports only windows, and this is macos.” Nici **File Type Registerer** nu se instalează pe macOS.

Cele 29 de suplimente din `v6.0.2` au împreună o descărcare de aproximativ 330 MB. Designerul Uno și WinUI are 117 MB din ea, designerul .NET MAUI 87 MB, iar Stride Game Studio 70 MB.

## Suplimentele {#the-addins}

Am instalat 14 suplimente din `v6.0.1` în OpenDevelop 6.0.1 pe macOS (Apple silicon): toate, în afară de Profiler, Code Coverage, Container Manager, File Type Registerer, Stride Game Studio și C++ Binding. Toate s-au încărcat. Acolo unde ultima coloană numește `v6.0.1`, am observat acel lucru în ea. Restul provine din compilări de test și versiuni candidate anterioare, pe macOS dacă nu este numit alt sistem. Pe Windows, dezvoltatorii au instalat cu Managerul de suplimente trei suplimente din lansarea `v6.0.0-rc12`, într-o versiune de test târzie 6.0.0: C++ Binding, Reporting și Workflow Designer. Toate trei s-au încărcat. Compilări puțin mai vechi ale celorlalte s-au încărcat și ele acolo. Pe Ubuntu, dezvoltatorii au instalat Workflow Designer și Code Coverage cu Managerul de suplimente: Workflow Designer a fost folosit, cu casetele sale de dialog deasupra unei ferestre mobile, iar Code Coverage doar s-a încărcat.

| Supliment | Ce face | Unde îl găsiți | Ce s-a observat |
|---|---|---|---|
| [Python](python.md) | Completare, rulare, depanare și teste pentru Python | Deschideți un fișier `.py` | Culori și mesajul despre ty |
| [PowerShell](powershell.md) | Completare, rulare și depanare de scripturi | Deschideți un fișier `.ps1` | Completarea funcționează |
| [Depanatorul Firefox](web-projects.md#debug-in-firefox) | Depanează pagini în Firefox | O configurație `launch.json` de tip `firefox` | Este oferit pentru un dosar |
| [Designerul .NET MAUI](maui-designer.md) | Proiectează pagini MAUI | Deschideți un fișier `.xaml` MAUI | Funcționează, cu lipsuri |
| [Copilot CLI for Chat](chat.md#github-copilot) | Adaugă GitHub Copilot în Chat | **Vizualizare > Chat** | Apare în lista de agenți |
| HTTP Client | Trimite cereri din fișiere `.http` | **Instrumente > HTTP Client** | Funcționează |
| Resource Editor | Editează fișiere `.resx` | Deschideți un fișier `.resx` | Funcționează |
| Regular Expressions Toolkit | Testează expresii regulate | **Instrumente > Regular Expressions Toolkit** | Funcționează |
| [Hex Editor](#hex-editor) | Arată fișierele binare în format hex | **Deschide cu...** pe un fișier din **Proiecte** | Funcționează |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Proiectează activități Windows Workflow Foundation (CoreWF) | Deschideți un fișier `.xaml` de flux de lucru | Funcționează |
| MewUI Designer | Proiectează ferestre Aprillz.MewUI | Deschideți un fișier `.mxaml` | Funcționează |
| [GTK Designer](#gtk-designer) | Proiectează ferestre pentru GTK 4 | Deschideți un fișier `.ui` pentru GTK 4 | Funcționează pe Windows; `v6.0.1` și pe macOS |
| [Designerul Uno și WinUI](#uno-and-winui-designer) | Proiectează XAML pentru Uno Platform și WinUI | Deschideți un fișier `.xaml` al unui astfel de proiect | Nou în `v6.0.1` |
| Class Diagram | Desenează tipurile unui proiect | **Class Diagram** în meniul contextual al proiectului | Funcționează, cu lipsuri |
| Profiler | Înregistrează profiluri de CPU și de alocare | **Analiză > Profiler** | Funcționează, cu lipsuri |
| Code Coverage | Arată ce cod au rulat testele | **Analiză > Test > Rulează toate testele cu acoperire de cod** | Funcționează, cu lipsuri |
| Container Manager | Listează containere și imagini | **Vizualizare > Containere** | Parțial |
| [Google Cloud](google-cloud.md) | Arată `gcloud`, serviciile și jurnalele Cloud Run și implementează în Cloud Run | **Instrumente > Google Cloud...** | Se deschide |
| [AWS Lambda](aws-lambda.md) | Arată `aws`, funcțiile și jurnalele Lambda și implementează în Lambda | **Instrumente > AWS Lambda...** | Se deschide |
| [Azure Functions](azure-functions.md) | Creează și rulează local proiecte Azure Functions | **Instrumente > Azure Functions...** | Se deschide |
| [Aspire](aspire.md) | Creează aplicații Aspire, rulează AppHost și atașează depanatorul | **Instrumente > Aspire...** | Funcționează, cu lipsuri |
| Database Explorer | Răsfoiește conexiuni la baze de date | **Vizualizare > Explorator de baze de date** | Panoul se deschide |
| Code Quality | Arată matricile de dependențe ale ansamblurilor | **Analiză > Analizează calitatea codului** | Se deschide |
| Icon Editor | Editează fișiere `.ico` | Deschideți un fișier `.ico` | Funcționează pe Windows; `v6.0.1` afișează o pictogramă și pe macOS |
| AddIn Scout | Răsfoiește arborele AddIn încărcat | **Instrumente > AddIn Scout** | Funcționează în `v6.0.1` |
| File Type Registerer | Înregistrează tipurile de fișiere OpenDevelop | **Instrumente > Opțiuni > General > Tipuri de fișiere** | Numai Windows |
| [Reporting](#report-designer) | Proiectează rapoarte | Deschideți un fișier `.srd` | Funcționează pe Windows, cu lipsuri; `v6.0.1` deschide unul pe macOS |
| [Stride Game Studio](#stride-game-studio) | Găzduiește editoarele de resurse și scene Stride | Deschideți fișierul `.sdpkg` al unui joc Stride | Funcționează, cu lipsuri |
| [C++ Binding](cpp-projects.md) | Deschide și compilează proiecte C++ | Deschideți un fișier `.vcxproj` | Funcționează pe Windows, cu lipsuri. Numai Windows |

Pentru cele nouă suplimente noi din `v6.0.2`, dezvoltatorii le-au instalat pe toate nouă cu Managerul de suplimente în OpenDevelop 6.0.2 pe Ubuntu (ARM64). Toate au apărut în listă și s-au încărcat. Ultima coloană spune ce s-a observat acolo. Paginile suplimentelor spun mai multe.

## Note pentru fiecare supliment {#notes-per-addin}

### HTTP Client {#http-client}

Fișierele `.http` primesc colorarea sintaxei. Puneți cursorul pe o cerere și alegeți **Instrumente > HTTP Client > Send HTTP Request** sau aceeași comandă din meniul clic dreapta. Răspunsul se deschide într-un document nou, cu linia de stare, antetele și corpul.

Toate comenzile acestui supliment sunt în **Instrumente > HTTP Client**.

Funcționează bine cu un proiect ASP.NET Core. Șablonul `webapi` creează `Api.http` cu o cerere `GET {{Api_HostAddress}}/weatherforecast/`:

1. Rulați proiectul cu **Rulează proiectul fără depanator**. Fereastra Ieșire arată adresa, de exemplu `Now listening on: http://localhost:5104`. `@Api_HostAddress` de la începutul `Api.http` are aceeași adresă.
2. Puneți cursorul pe linia `GET` și trimiteți-o. Răspunsul arată `HTTP/1.1 200 OK` și prognoza în format JSON.

Documentul de răspuns se deschide nemodificat, așa că **Salvează tot** și compilările nu vă cer să îl salvați.

O cerere care eșuează arată o fereastră de eroare cu motivul, cum ar fi „Request failed: Connection refused (127.0.0.1:18766)”. Alegeți **Continuă** pentru a o închide.

### Resource Editor {#resource-editor}

Arată **Nume**, **Tip**, **Conținut** și **Comentariu** pentru fiecare resursă, cu o casetă **Filtru**.

### Hex Editor {#hex-editor}

Un fișier binar se deschide în editorul de text. Pentru a-l vedea în format hex, faceți clic dreapta pe el în panoul **Proiecte**, alegeți **Deschide cu...** și apoi **Hex editor**.

Editorul hex arată decalajul, octeții și textul, câte 16 octeți pe rând, cu etichetele de coloană de la `0` la `F`. Când editorul este îngust, o bară de derulare orizontală mută octeții și textul, iar coloana decalajului rămâne pe loc.

Coloana de text arată câte un caracter pentru fiecare octet: caracterele ASCII imprimabile așa cum sunt și un punct pentru orice alt octet.

Trageți peste octeți în oricare coloană pentru a-i selecta. Selecția este evidențiată în acea coloană și conturată în cealaltă. Un clic pe un octet pune cursorul pe el, iar un dreptunghi punctat marchează același octet în cealaltă coloană. Ambele funcționează când vizualizarea este derulată. Copierea octeților nu a fost încercată.

### Workflow Designer și MewUI Designer {#workflow-designer-and-mewui-designer}

Ambele se deschid cu o vizualizare **Proiectare** și una de sursă alături și cu o casetă de instrumente.

- **Workflow Designer:** Creați un flux de lucru dintr-unul dintre șabloanele sale sau deschideți un fișier `.xaml` care are unul. Într-un proiect de consolă, caseta de instrumente din `v6.0.1` listează 43 de activități, iar linia de stare raportează numărul de activități din fluxul de lucru.
- **MewUI Designer:** previzualizarea desenează fereastra.

Cu `v6.0.1` pe macOS, am adăugat un flux de lucru din șablon într-un proiect de consolă, am adăugat o activitate **WriteLine** și l-am rulat până la capăt. Am deschis și un fișier `.mxaml`.

**Găsiți un defect într-un flux de lucru.** Selectați o activitate și alegeți butonul **Punct de întrerupere** de deasupra designului (Ctrl+E, B), apoi **Rulează**. Butoanele de alături continuă:

| Buton | Ce face | Taste |
|---|---|---|
| **Continuă** | Rulează până la următorul punct de întrerupere | Ctrl+E, D |
| **Step** | Trece la următoarea activitate, și una interioară | Ctrl+E, S |
| **Step Over** | Trece la următoarea activitate de pe același nivel și rulează cele interioare fără oprire | |
| **Step Out** | Rulează până când se părăsește activitatea din jurul celei curente | |

Un punct de întrerupere oprește înainte ca activitatea lui să ruleze și rămâne la activitate când modificați fluxul de lucru. Se arată și pașii unei diagrame de flux care nu sunt conectați. Dezvoltatorii au încercat un punct de întrerupere și **Step Over** cu lansarea `v6.0.0-rc12` pe Windows. Celelalte butoane și restul acestui paragraf urmează notele lansării și sursa.

Vizualizarea de proiectare arată activitatea la care se oprește o execuție.

Motorul care rulează fluxul de lucru provine din [Rehosted Workflow Designer](/ro/openavalon/showcase#rehosted-workflow-designer) de Andrei Oros.

### GTK Designer {#gtk-designer}

Adaugă o filă **Proiectare** la fișierele `.ui` făcute pentru GTK 4. Fișierele pentru GTK 3 se deschid numai în editorul de text. GTK 4 trebuie să fie instalat pe calculator.

Un obiect pe care îl redenumiți în designer primește noul nume și în cod, iar **Anulează** le retrage pe amândouă. Dezvoltatorii au deschis o fereastră cu designerul pe Windows. Eu nu am încercat.

În timp ce trageți un control în interiorul unui container de tip box, o linie arată unde va ajunge. Pentru aceasta este necesar OpenDevelop 6.0.1.

### Designerul Uno și WinUI {#uno-and-winui-designer}

Este designerul XAML pentru proiectele Uno Platform pe Windows, macOS și Linux și pentru proiectele WinUI pe Windows, cu Hot Reload. Compilați proiectul înainte de a-i deschide XAML-ul. Previzualizarea unui proiect WinUI este întotdeauna luminoasă. În **Instrumente > Opțiuni**, păstrați gazda Surface, care este cea implicită: gazda Microsoft WinUI nu face parte din supliment. Am instalat acest supliment, dar nu am deschis niciun proiect cu el.

### Designerul de rapoarte {#report-designer}

Suplimentul **Reporting** proiectează rapoarte, care sunt fișiere `.srd`. Alegeți **Fișier > Nou > Fișier** și căutați `report` pentru a crea unul gol. Un raport are trei file: designul, XML-ul lui în **XmlView** și o previzualizare în **WpfPreview**.

Lucrați cu mouse-ul:

- **Adăugați un element:** trageți-l din panoul **Casetă de instrumente** pe o secțiune sau selectați-l acolo și desenați-l. Există `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` și `Image`.
- **Modificați-l:** mutați-l, și în altă secțiune, sau trageți-i mânerele. Desenați un chenar în jurul mai multor elemente pentru a le selecta. Panoul **Proprietăți** arată ce au în comun.
- **Mai multe comenzi:** faceți clic dreapta pe un element pentru **Decupează**, **Copiază**, **Lipește**, **Șterge** și **Vizualizează codul**. Pe un loc gol al unei secțiuni există numai **Lipește**. Secțiunile în sine nu pot fi șterse.

Un raport din SharpDevelop 4 păstrează la salvare ceea ce acest designer nu cunoaște.

**Grupurile și sortarea** se editează în **Proprietăți** sau într-un dialog. Previzualizarea arată rânduri de exemplu, nu date din baza dvs. de date, și exportă în PDF.

Ce s-ar putea să nu funcționeze așa cum vă așteptați:

- `sum()` din subsolul paginii adună toate rândurile raportului, nu pe cele ale paginii, ca în SharpDevelop 4.
- Un element cu un text de peste 200 de caractere poate să nu poată fi șters.
- **Fișier > Deschide** cu tastele sale, Ctrl+O, nu face nimic cât timp designul are focalizarea. Faceți mai întâi clic pe alt panou.

Cu `v6.0.1` pe macOS, am deschis în designer un raport creat din șablon. Nu l-am editat.

Dezvoltatorii au încercat restul pe Windows cu propriile compilări ale OpenDevelop și ale suplimentului. Cu lansarea `v6.0.0-rc12`, au mutat un element, au salvat raportul și au deschis meniul clic dreapta. Ultimele două puncte din listă au fost observate cu acea lansare.

### Stride Game Studio {#stride-game-studio}

Dezvoltatorii OpenDevelop au deschis scene cu lansarea `v6.0.0-rc9` pe macOS. Poate fi deschis un singur joc Stride în același timp.

Un joc făcut cu o versiune mai veche de Stride are nevoie de o actualizare, de exemplu de la 4.3 la 4.4. OpenDevelop întreabă mai întâi și listează ce se schimbă:

- **Omite** nu schimbă nimic. Jocul nu se deschide.
- **Upgrade** modifică proiectul și deschide jocul. Fișierul de proiect original este păstrat într-un folder `.stride-backup-` cu data și ora, lângă joc.

O actualizare poate strica resurse, așa că faceți commit sau copiați jocul înainte. Reporniți OpenDevelop după **Omite**: în lansarea `v6.0.0-rc9`, până atunci nu se deschide niciun joc Stride, deși mesajul spune că puteți închide fișierul și îl puteți deschide din nou.

Am încercat ambele răspunsuri cu un joc mic fără resurse, într-o versiune de test OpenDevelop 6.0.0 pe macOS cu Apple silicon.

### Class Diagram {#class-diagram}

Alegeți **Class Diagram** în meniul contextual al unui proiect în panoul **Proiecte**. Creează `<project>.cd` și desenează tipurile proiectului. Linia de stare numără tipurile și relațiile lor.

Proprietățile pe care un `record` le declară în constructorul primar nu sunt arătate. Apar numai proprietățile din corpul record-ului.

### Profiler {#profiler}

**Analiză > Profiler > Profilează proiectul curent (CPU)** pornește proiectul de pornire și arată o fereastră mică, „Se colectează eșantioanele...”. Folosiți programul, apoi alegeți **Oprește și afișează raportul**. Raportul se deschide ca `cpu.nettrace`, cu o cronologie și un **Arbore de apeluri**. Fișierele lui sunt păstrate în folderul `.od/profiling` al soluției.

Pentru un proiect ASP.NET Core, cea mai mare parte a arborelui de apeluri a fost procesul `dotnet run` (`Microsoft.DotNet.Cli...`), nu aplicația web. Profiler-ul nu a fost încercat cu un proiect de consolă sau desktop.

### Code Coverage {#code-coverage}

**Analiză > Test > Rulează toate testele cu acoperire de cod** compilează testele, le rulează cu AltCover și deschide panoul **Acoperire de cod**.

Cu un proiect xUnit făcut din șablonul `xunit`, panoul a listat ansamblurile framework-ului de testare (`xunit.core`, `Microsoft.TestPlatform...`) și a raportat că niciun cod al lor nu a fost vizitat. Șablonul nu are un proiect testat. Acoperirea unui proiect separat testat nu a fost încercată.

### Container Manager {#container-manager}

Panoul **Containere** a găsit instrumentul din linia de comandă `container` de la Apple și a arătat versiunea lui și un număr, de exemplu „1 containers (1 running), 8 images”. Lista în sine a rămas goală. **Instrumente > Container Manager...** nu a fost încercat.

Suplimentul colorează și fișierele Dockerfile. Consultați [Evidențiere și completare pentru Dockerfile](dockerfile.md).

**Depanați un proiect .NET într-un container.** Nu am încercat acest lucru. Proiectul trebuie să vizeze .NET 10 sau mai nou.

- **Add Container Launch Profile** din meniul contextual al unui proiect scrie un profil de lansare cu `"commandName": "Docker"`. Cu acel profil, F5 depanează proiectul într-un container Linux nou, iar Ctrl+F5 îl rulează acolo. Containerul este eliminat când programul se încheie.
- **Attach Debugger** din lista containerelor conectează depanatorul la un program .NET dintr-un container care rulează.
- [Hot Reload](debugging.md#change-code-while-it-runs) pentru C# funcționează într-un container. Cu F5 nu are nevoie de nimic în plus. Cu **Attach Debugger**, containerul trebuie să fi fost pornit cu `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` și trebuie să ruleze aceeași compilare care se află în folderul de ieșire al proiectului. Dacă nu, ieșirea **Depanare** are o linie care începe cu „No Hot Reload:” și dă motivul, iar dumneavoastră puteți depana fără el.
- Imediat după ce deschideți un proiect, referințele lui încă se încarcă. OpenDevelop vă poate cere atunci să aplicați din nou modificarea peste puțin timp.

Hot Reload a fost testat cu o aplicație de consolă .NET 10 în `container` de la Apple pe macOS cu Apple silicon. Proiectele web, Docker, Podman, Windows și Linux nu au fost testate.

### Database Explorer {#database-explorer-and-chat}

Panoul arată **Adaugă conexiune...** și un nod **Baze de date**. Dezvoltatorii au făcut o conexiune la SQLite pe Linux și macOS. Eu nu am încercat niciuna.

[Chat](chat.md) face parte din OpenDevelop și nu este un supliment pe care îl instalați.

### Code Quality {#code-quality}

Deschide **Code Quality Analyzer** cu o filă **Matricea dependențelor**, butoanele **Adaugă ansamblu** și **Adaugă ansamblul proiectului curent** și „Selectați un ansamblu”. Încărcarea unui ansamblu nu a fost încercată.

### Regular Expressions Toolkit {#regular-expressions-toolkit}

Se deschide ca o filă de document. Tastați un model în **Regex** și un text în caseta de dedesubt, apoi alegeți **Caută**. Potrivirile sunt listate cu **Valoare**, **Index**, **Sfârșit**, **Lungime** și **Grupuri**. S-a încercat numai **Caută**.

### AddIn Scout {#addin-scout}

Fila se deschide cu lista suplimentelor și a căilor lor în stânga și detaliile în dreapta.

### Icon Editor {#addins-that-did-not-work}

Arată imaginile unei pictograme în toate dimensiunile și adâncimile de culoare. Dezvoltatorii l-au încercat pe Windows, iar eu am deschis o pictogramă cu `v6.0.1` pe macOS.

### Reguli StyleCop {#stylecop}

Suplimentul Source Analysis, care verifica codul cu StyleCop, nu se mai lansează. Dacă îl aveți, eliminați-l din **Managerul de suplimente**. Nu este necesar: [adăugați pachetul NuGet](packages.md#add-a-package) `StyleCop.Analyzers` la proiectul C#. Când compilați, compilatorul raportează regulile ca avertismente cu numere precum SA1300. Am încercat versiunea 1.2.0-beta.556 a pachetului cu un mic proiect de consolă pe macOS și cu `dotnet build`, nu în IDE.

## Eliminați un supliment {#remove-an-addin}

Selectați-l în **Instalate** și alegeți **Dezinstalează** sau **Dezactivează**, apoi reporniți. Consultați [Suplimente](addins.md).
