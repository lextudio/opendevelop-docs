# Manualul utilizatorului OpenDevelop

Acest manual este pentru cei care folosesc OpenDevelop ca să scrie programe. El descrie versiunea 6.0.0 pe Windows, macOS și Ubuntu, [sistemele acceptate](installation.md#supported-systems). Pentru alte distribuții Linux facem ce putem, fără garanții.

## Începeți aici {#start-here}

1. [Instalarea OpenDevelop](installation.md): descărcați-l, porniți-l și alegeți un SDK .NET.
2. [Primul dumneavoastră proiect](first-project.md): creați, compilați și rulați o aplicație de consolă.
3. [Proiecte și soluții](projects.md): deschideți o soluție, adăugați fișiere și referințe și alegeți proiectul de pornire.

Paginile de mai jos sunt grupate după nevoile dumneavoastră: tutorialele vă învață prin practică, ghidurile practice ajută la o anumită sarcină, iar paginile de referință listează informații de consultat.

## Tutoriale {#tutorials}

- [Primul dumneavoastră proiect](first-project.md): creați, compilați și rulați o aplicație de consolă.
- [Mai multe proiecte într-o soluție](../../manual/several-projects.md): adăugați o bibliotecă de clase, faceți referire la ea și rulați.
- [Ghiduri pas cu pas](walkthroughs.md): ghiduri scurte pentru C#, programe desktop, web și mobile, depanare, Git, Chat și suplimente.

## Ghiduri practice {#everyday-work}

### Configurare {#setting-up-the-ide}

- [Instalarea OpenDevelop](installation.md): descărcați-l, porniți-l și alegeți un SDK .NET.
- [OpenDevelop în browser](../../manual/web.md): folosiți IDE-ul în Chrome sau Edge fără să îl instalați (previzualizare) și aflați unde sunt fișierele dumneavoastră.
- [Puneți versiunea web pe propriul server](../../manual/web-server.md): oferiți-o de la o adresă proprie.
- [Fonturi, culori și teme](../../manual/appearance.md): tema IDE-ului, fontul editorului și culorile codului.
- [Ferestre, panouri și aspecte](../../manual/windows.md): afișați și ascundeți panouri, salvați și aplicați aspecte și aflați unde sunt stocate acestea.
- [Suplimente](../../manual/addins.md): instalați, actualizați și eliminați suplimente cu Managerul de suplimente.
- [Suplimente adiționale (previzualizare)](../../manual/extra-addins.md): suplimentele din depozitul opendevelop-addins.
- [HTML IntelliSense](../../manual/html-intellisense.md): instalați serverul de limbaj pentru fișiere HTML.
- [Evidențiere și completare pentru Dockerfile](../../manual/dockerfile.md): colorați fișierele Dockerfile și instalați serverul lor de limbaj.

### Scrieți cod {#write-code}

- [Proiecte și soluții](projects.md): deschideți o soluție, adăugați fișiere și referințe și alegeți proiectul de pornire.
- [Editarea codului](../../manual/editor.md): completare, navigare, căutare, refactorizare și formatare.
- [Marcaje](../../manual/bookmarks.md): marcați linii și treceți de la una la alta.
- [Chat și completarea codului cu AI](../../manual/chat.md): lucrați cu un agent de programare pe care îl instalați dumneavoastră.
- [Traducerea fișierelor .resx](../../manual/translator.md): editați traduceri și verificați-le.
- [Traducerea împreună a mai multor fișiere](../../manual/translation-projects.md): o singură listă, cu aceiași termeni, pentru toate fișierele unei aplicații.
- [Căutare](../../manual/search.md): găsiți text în fișiere și citiți panoul Rezultatele căutării.
- [Pachete NuGet](../../manual/packages.md): adăugați, eliminați și restaurați pachetele unui proiect.
- [Șabloane text (T4)](../../manual/text-templates.md): rulați șabloane `.tt` care scriu cod sau text.
- [Designere vizuale](../../manual/designers.md): vizualizarea de design a fișierelor XAML și a formularelor.
- [Proiecte F#](../../manual/fsharp.md): ce funcționează în F#, ordinea fișierelor, scripturi, teste și depanare.
- [Visual Basic și F# cu WPF și Windows Forms](../../manual/vb-fsharp-desktop.md): șabloane, designerul și o limitare la compilare.
- [Proiecte C++](../../manual/cpp-projects.md): ce trebuie instalat pe Windows și ce înseamnă mesajele de eroare.

### Compilați, rulați și testați {#build-run-and-test}

- [Compilarea](../../manual/building.md): comenzi de compilare, configurații, erori și pachete.
- [Erori și activități](../../manual/problems.md): panourile Lista erorilor și Listă de activități.
- [Depanarea](debugging.md): puncte de întrerupere, execuție pas cu pas, variabile și profiluri de lansare.
- [Testarea unitară](../../manual/unit-testing.md): găsiți, rulați și depanați teste cu panoul Teste unitare.
- [Proiecte web](../../manual/web-projects.md): creați și rulați proiecte ASP.NET Core: Web API, Razor Pages, MVC, Blazor, gRPC.
- [SDK Android și emulatoare](../../manual/android.md): Manager SDK Android și Manager dispozitive.
- [Aplicații Android](../../manual/android-apps.md): compilați o aplicație Android și rulați-o în emulator, din linia de comandă și cu Depanare.
- [Aplicații iOS](../../manual/ios-apps.md): compilați o aplicație iOS și rulați-o în Simulator, din linia de comandă și cu Depanare.
- [Publicarea unui program](../../manual/publishing.md): creați o imagine de disc, un pachet, o aplicație Android sau un folder pentru un server web.
- [Citirea unui ansamblu fără codul sursă](../../manual/assemblies.md): deschideți un .dll sau .exe ca proiect doar în citire, cu fișiere C#.
- [OpenDevelop ca înlocuitor pentru ILSpy](../../manual/ilspy.md): căutare, Analizează, metadate, IL, comparare și fișiere PDB.

### Alte instrumente {#other-tools}

- [Git](../../manual/git.md): vedeți fișierele și liniile modificate, faceți commit, comparați și citiți istoricul.
- [GitHub](../../manual/github.md): conectați-vă, apoi clonați și deschideți un depozit.
- [Terminalul](../../manual/terminal.md): o linie de comandă în interiorul IDE-ului.
- [C# Interactive și F# Interactive](../../manual/interactive.md): rulați codul pe măsură ce îl introduceți, fără proiect.
- [Google Cloud](../../manual/google-cloud.md): vedeți serviciile și jurnalele Cloud Run și implementați în Cloud Run cu `gcloud` (supliment în previzualizare).
- [AWS Lambda](../../manual/aws-lambda.md): vedeți funcțiile și jurnalele Lambda și implementați în Lambda cu `dotnet lambda` (supliment în previzualizare).
- [Azure Functions](../../manual/azure-functions.md): creați și rulați local proiecte Azure Functions cu Core Tools (supliment în previzualizare).

### Remediați probleme {#fix-problems}

- [Depanarea problemelor](troubleshooting.md): ce faceți când nu funcționează o compilare, designerul, testele sau editorul.

## Referință {#reference}

- [Tipuri de proiecte și limbaje](../../manual/templates.md): fereastra Proiect Nou și ce șablon se potrivește fiecărei sarcini.
- [Comenzi rapide de la tastatură](../../manual/shortcuts.md): comenzile rapide ale meniurilor, într-un singur loc.
- [Fereastra Opțiuni](../../manual/options.md): la ce folosește fiecare pagină din Instrumente > Opțiuni, cu linkuri către paginile care le explică.
- [Pagina de start și meniul Ajutor](start-page.md): redeschideți soluții recente, linkurile Web și fereastra Despre.

## Explicații {#explanation}

- [Runtime-ul .NET și SDK-ul .NET](../../manual/dotnet-sdks.md): care .NET rulează IDE-ul și care compilează proiectele dumneavoastră.
- [De ce întreabă OpenDevelop dacă aveți încredere într-un folder](../../manual/workspace-trust.md): ce oprește Mod restricționat și de ce.
- [Cum își primește codul culorile](../../manual/coloring.md): gramatica, serviciul de limbaj și setările pentru fiecare.

## Scrieți o pagină {#write-a-page}

Dacă o pagină lipsește sau este greșită, consultați [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Obțineți ajutor {#getting-help}

Întrebările, ideile și rapoartele de erori sunt toate binevenite ca [probleme (issues) pe GitHub](https://github.com/lextudio/OpenDevelop/issues). Spuneți ce versiune folosiți, din **Ajutor > Despre**, și ce sistem de operare.

## Convenții {#conventions}

**Compilare > Compilează soluția** înseamnă: deschideți meniul **Compilare** și alegeți **Compilează soluția**. **Instrumente > Opțiuni** deschide fereastra de opțiuni; numele de după acestea sunt categoria și pagina din acea fereastră.

Comenzile rapide sunt scrise pentru Windows și Linux. Pe macOS, Command funcționează în locul tastei Ctrl, deci Ctrl+S este și Command+S. macOS păstrează unele comenzi rapide pentru sine. Puteți schimba orice comandă rapidă în **Instrumente > Opțiuni > General > Tastatură**.
