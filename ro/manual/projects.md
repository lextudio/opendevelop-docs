# Proiecte și soluții

O **soluție** grupează proiectele care țin unele de altele, iar un **proiect** compilează un program sau o bibliotecă. Panoul **Proiecte** le arată pe amândouă ca arbore: soluția, proiectele ei și fișierele și dependențele fiecărui proiect. Dacă panoul nu este vizibil, deschideți-l din meniul **Vizualizare**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Deschideți un proiect pe care îl aveți deja](walkthroughs/open-existing-project.md), [Lucrați cu mai multe proiecte](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Deschideți o soluție {#open-a-solution}

Alegeți **Fișier > Deschide > Proiect/soluție** (Ctrl+Shift+O) și selectați un fișier de soluție (`.sln` sau `.slnx`) sau un fișier de proiect. Un fișier de proiect se deschide într-o soluție proprie. Pentru a crea o soluție nouă, consultați [Primul dumneavoastră proiect](first-project.md).

### Când OpenDevelop este deja deschis {#choose-a-window}

Începând cu 6.0.1: dacă porniți din nou OpenDevelop cu fișiere de deschis, de exemplu dintr-un manager de fișiere sau din linia de comandă, acesta întreabă **în ce fereastră** să le deschidă. Alegeți una dintre ferestrele deschise sau **Fereastră nouă** și faceți clic pe **OK**. **Anulează** nu deschide nimic. O soluție, un proiect sau un folder se deschide întotdeauna într-o fereastră proprie.

## Proiectele trebuie să fie în stil SDK {#sdk-style}

OpenDevelop acceptă numai proiecte în stil SDK. Fișierul unui astfel de proiect numește un SDK, de obicei în prima linie:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Un fișier de proiect vechi are un `ToolsVersion`, importă el însuși fișiere precum `Microsoft.CSharp.targets` și listează fiecare fișier sursă. Adesea are alături un `packages.config`. Un astfel de proiect nu este acceptat, chiar dacă o parte din el pare să funcționeze. Convertiți-l mai întâi:

- **Cu un instrument:** în Visual Studio pe Windows, cereți agentului de modernizare GitHub Copilot să vă convertească proiectele la stilul SDK. Acesta trece și `packages.config` la referințe de pachete. Consultați [Conversia la stilul SDK](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) în documentația Microsoft. Instrumentul mai vechi .NET Upgrade Assistant este depreciat.
- **Manual:** creați un proiect nou de același tip și adăugați la el fișierele sursă, pachetele și referințele dumneavoastră. Microsoft descrie [fișierul de proiect](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Nu am încercat instrumentul.

Proiectele C++ (`.vcxproj`) sunt excepția. Ele au nevoie de un supliment și funcționează numai pe Windows: consultați [Proiecte C++](cpp-projects.md).

## Deschideți un folder {#open-a-folder}

**Fișier > Deschide > Deschide folderul** deschide un folder care nu are nevoie de o soluție. Panoul **Proiecte** arată apoi o **Vizualizare folder** a fișierelor lui, fără `node_modules`, iar titlul panoului indică acest lucru. Butonul **Comută între soluții și vizualizările disponibile** al panoului comută între folder și soluțiile găsite în el.

Vizualizarea folderului urmărește fișierele și folderele pe care alte programe le creează, le redenumesc sau le șterg, așa că nu aveți nevoie de **Reîmprospătează**. Am verificat acest lucru pe macOS cu Apple silicon, nu pe Windows sau Linux.

## Aplicații C# bazate pe fișier {#file-based-apps}

Un singur fișier `.cs` cu directive `#:`, pe care `dotnet run` îl rulează fără proiect, funcționează în IDE. Deschideți folderul lui, apoi fișierul: editorul îl analizează ca pe un astfel de program. **Compilare > Compilează aplicația bazată pe fișier** îl compilează, iar **Compilare > Convertește aplicația bazată pe fișier în proiect** scrie un proiect într-un folder de lângă fișier și păstrează fișierul.

Fișierul nu are nevoie de nicio directivă: funcționează și un fișier `.cs` care are instrucțiuni de nivel superior sau o metodă statică `Main`, cu excepția cazului în care folderul lui sau un folder de deasupra conține un proiect C# (`.csproj` sau `.shproj`). Fișierul aparține atunci acelui proiect.

| Ce doriți să faceți | Comandă |
|---|---|
| Depanați fișierul, cu puncte de întrerupere | F5 sau **Depanează aplicația bazată pe fișier** din meniul clic dreapta al editorului |
| Rulați-l în panoul **Terminal** | Ctrl+F5 (Alt+F5 pe macOS) sau **Rulează aplicația bazată pe fișier** din meniul clic dreapta al editorului |

Cele două comenzi din meniul clic dreapta funcționează și fără un folder deschis sau cu o soluție deschisă. Când este deschisă o soluție, F5 pornește soluția.

Într-un folder deschis, F5 și Ctrl+F5 pornesc fișierul din editorul activ. Dacă acel fișier nu poate rula singur, ele caută alt program în folder, de exemplu singurul fișier `.cs` de acest fel de la nivelul lui superior. Dacă există mai multe, OpenDevelop vă cere să îl deschideți pe cel care trebuie rulat.

Pentru a da programului argumente sau variabile de mediu, alegeți **Depanare > Setări de lansare ale aplicației bazate pe fișier**. Comanda deschide un fișier de lângă program, de exemplu `hello.run.json` pentru `hello.cs`. Setați acolo `commandLineArgs`. F5 și Ctrl+F5 îl folosesc.

Am încercat acest lucru cu un program mic într-o versiune de test 6.0.0 pe macOS cu Apple silicon: punctul de întrerupere, variabilele și ieșirea au funcționat. Am încercat argumentele prin automatizarea IDE-ului. Nu am încercat Windows și Linux.

## Proiecte Node {#node-projects}

OpenDevelop are și proiecte Node (`.nodeproj`). Într-un folder cu un `package.json`, **Comută între soluții și vizualizările disponibile** vă oferă posibilitatea de a crea unul.

Un proiect nou se încarcă pe macOS. Nu am verificat Windows și Linux.

## Adăugați elemente la un proiect {#add-to-a-project}

Meniul **Proiect** și meniul clic dreapta al panoului **Proiecte** au în comun comenzile **Adaugă**:

| Ce doriți să faceți | Comandă |
|---|---|
| Creați un proiect în soluție | **Adaugă > Proiect nou** |
| Creați un fișier dintr-un șablon, de exemplu o clasă | **Adaugă > Element nou** |
| Creați un fișier sau un folder gol | **Adaugă > Fișier nou**, **Adaugă > Folder nou** |
| Folosiți un fișier sau un folder care există deja | **Adaugă > Adaugă fișier existent**, **Adaugă > Adaugă folder existent** |

Unele comenzi apar numai acolo unde au sens. **Adaugă > Proiect nou**, de exemplu, este oferită pentru o soluție.

Începând cu 6.0.1, **Adaugă > Element nou** are șabloane pentru **Fereastră WPF**, **Control utilizator WPF**, **Pagină WPF** și **Dicționar de resurse WPF**, precum și pentru **Formular Windows** și **Control utilizator Windows Forms**, în C# și Visual Basic. Sunt la începutul listei și apar numai într-un proiect care folosește WPF sau Windows Forms (`UseWPF` sau `UseWindowsForms`). Un fișier C# nou primește spațiul de nume rădăcină al proiectului, urmat de numele folderelor sale.

Un folder nou apare imediat în panou, iar numele îl tastați în rândul lui, la fel ca atunci când [redenumiți](#rename) ceva.

### Trageți, copiați și mutați fișiere {#drop-and-paste}

Puteți aduce fișiere într-un proiect cu mouse-ul sau prin clipboard:

- **Din Explorer sau Finder:** trageți fișiere sau foldere pe un proiect, pe un folder sau pe un fișier din panoul **Proiecte** ori copiați-le acolo și lipiți-le în panou. OpenDevelop le copiază în proiect.
- **În interiorul panoului:** trageți un fișier în alt folder pentru a-l muta. Țineți apăsată tasta Ctrl pentru a-l copia. Un fișier pe care îl trageți în alt proiect este copiat.
- **Cu tastatura:** Ctrl+X, Ctrl+C și Ctrl+V funcționează în panou.

Când trageți un fișier pe alt fișier al proiectului, OpenDevelop întreabă unde să îl pună. **Sub acel fișier** îl face să aparțină acelui fișier, așa cum `Form1.Designer.cs` aparține de `Form1.cs`. **În folderul lui** îl pune lângă fișier.

Un fișier cu același nume este înlocuit numai după o întrebare. Când mutați, redenumiți, copiați, excludeți, includeți sau ștergeți un formular sau o fereastră, fișierele de designer și de resurse îl însoțesc.

Panoul arată, de asemenea, toate fișierele unui proiect, de exemplu pagini Razor, foi de stil și imagini.

Această secțiune provine din codul sursă și din notele de lansare. Nu am încercat aceste funcții.

Panoul urmărește fișierele pe care alt program le creează sau le șterge într-un folder al proiectului. Puteți, de asemenea, să faceți clic dreapta în panou și să alegeți **Reîmprospătează** pentru a încărca din nou arborele de pe disc.

### Setați cum este compilat un fișier {#file-properties}

Selectați un fișier în panoul **Proiecte**. Panoul **Proprietăți** are aceste setări ale fișierului:

- **Acțiune de compilare** arată ce face compilarea cu fișierul, de exemplu `Compile`, `Content`, `Resource` sau `None`. Lista conține acțiunile proiectului.
- **Copiază în directorul de ieșire** arată dacă fișierul este copiat lângă program.
- **Instrument personalizat** și **Spațiu de nume al instrumentului personalizat** numesc instrumentul care generează cod din fișier, ca în cazul [șabloanelor text](text-templates.md).

O modificare este scrisă imediat în fișierul de proiect. Acest lucru nu este valabil pentru proiectele C++. Nu am încercat încă.

## Vedeți tipurile și membrii unui fișier {#types-in-a-file}

Puteți extinde un fișier C# al unui proiect în panoul **Proiecte**. Sub el se află tipurile lui, iar sub un tip, membrii acestuia.

- Faceți dublu clic pe un tip sau pe un membru pentru a deschide fișierul la acea linie. Un singur clic doar îl selectează.
- Faceți dublu clic pe fișierul însuși pentru a-l deschide, ca înainte.
- Și Enter deschide fișierul selectat. Nu am încercat încă această tastă.

Lista urmează editorul: când modificați codul, ea este actualizată la o clipă după ce vă opriți din tastat. Nu este nevoie să salvați fișierul.

Codul pe care `#if` îl exclude în configurația curentă a proiectului nu apare în listă. Un fișier care are doar instrucțiuni de nivel superior nu are tipuri de afișat. Fișierele care țin de altul, de exemplu `Form1.Designer.cs`, rămân sub fișierul lor principal, deasupra tipurilor.

Am încercat acest lucru cu clase, înregistrări (records), enumerări și interfețe într-o versiune de test 6.0.0 pe macOS cu Apple silicon, prin automatizarea IDE-ului. Dezvoltatorii OpenDevelop l-au încercat pe Windows. Pentru un ansamblu compilat, consultați [Găsiți un tip sau un membru](assemblies.md#find-a-type).

## Ștergeți fișiere {#delete}

Faceți clic dreapta pe un fișier sau folder în panoul **Proiecte** și alegeți **Șterge**. Prima dată, OpenDevelop întreabă și unde ajung fișierele șterse: **Mută în Coșul de reciclare** sau **Șterge definitiv**. **Anulează** nu șterge nimic, iar întrebarea apare din nou data viitoare. Pe macOS și Linux, coșul de reciclare este coșul de gunoi al sistemului.

OpenDevelop reține răspunsul dumneavoastră. Pentru a-l schimba, folosiți **Folosește coșul de reciclare la ștergerea fișierelor** în **Instrumente > Opțiuni > General > Încărcare/Salvare**. Dacă un fișier nu poate fi mutat în coșul de reciclare, fișierul rămâne unde este.

În vizualizarea folderului, **Redenumește** și **Șterge** funcționează pentru fișiere. Meniul unui folder nu le are.

Tasta Delete face același lucru cu ce ați selectat, inclusiv cu mai multe fișiere deodată. Pe un Mac este tasta marcată „delete”. Un folder rămâne în panou și după ce ultimul lui fișier a fost șters.

**Arată toate fișierele** din bara de instrumente a panoului arată și fișierele care nu aparțin proiectului. Pentru a adăuga unul, faceți clic dreapta pe el și alegeți **Include în proiect**. Am încercat butonul, precum și comanda tastei Delete cu ultimul fișier dintr-un folder, într-o versiune de test 6.0.0 pe macOS, prin automatizarea IDE-ului. Nu am încercat tasta însăși, mai multe fișiere sau **Include în proiect**.

Am încercat **Șterge** din meniu pe macOS cu Apple silicon, nu pe Windows sau Linux.

## Eliminați un fișier care lipsește {#missing-files}

Un proiect poate numi un fișier care nu mai există pe disc. Pentru a-l scoate din proiect, faceți clic dreapta pe el în panoul **Proiecte** și alegeți **Elimină** sau **Elimină din proiect**. Am încercat **Elimină** pe macOS.

## Referințe și pachete {#references-and-packages}

**Proiect > Adaugă referință** adaugă la proiectul selectat alt proiect sau un ansamblu. **Proiect > Gestionează pachetele** instalează pachete NuGet; consultați [Compilarea](building.md#packages).

## Proiectul de pornire {#the-startup-project}

Rularea și depanarea pornesc **proiectul de pornire**. Pentru a-l schimba, faceți clic dreapta pe un proiect și alegeți **Setează ca proiect de pornire**. Când o soluție are mai multe programe, faceți clic dreapta pe soluție și alegeți **Configurează proiectele de pornire**.

F5 (depanare) și Ctrl+F5 (rulare fără depanator) pornesc întotdeauna proiectul de pornire, orice ar fi selectat în panoul **Proiecte**.

Pe Windows, Ctrl+F5 ține deschisă fereastra unui program de consolă până când apăsați o tastă. Nu am încercat acest lucru. Pe macOS și Linux, programul rulează în panoul **Terminal**, dacă nu dezactivați **Rulează programele de consolă în fereastra Terminal, care le preia intrarea** în **Instrumente > Opțiuni > Depanare**.

F5 depanează fiecare proiect setat la **Pornește**, nu numai pe primul. **Oprește** le încheie pe toate, iar **Repornește** le compilează și le pornește din nou pe toate. Consultați [Depanați mai multe programe](debugging.md#debug-several-programs). La o rulare se depanează o singură pagină web și o singură aplicație Android; celelalte pagini se deschid în browserul dumneavoastră obișnuit, iar altă aplicație Android rulează fără depanator. Ieșirea Depanare numește pagina care nu este depanată.

Am încercat F5 și **Oprește** cu două proiecte de consolă pe macOS cu Apple silicon, precum și F5 și Ctrl+F5 cu un fișier sau cu soluția selectată pe Windows, cu versiuni de test 6.0.0. Nu am încercat **Repornește**, pagini web sau aplicații Android.

Comenzile **Rulează proiectul** și **Rulează proiectul fără depanator** din același meniu pornesc un singur proiect, oricare ar fi proiectul de pornire.

## Dockerfile și Containerfile {#dockerfile-and-containerfile}

Un fișier numit `Dockerfile` sau `Containerfile` este unul dintre fișierele unui proiect. Alte fișiere fără extensie, de exemplu `README` și `Makefile`, nu sunt.

Un `Dockerfile` pe care l-am scris în folderul unui proiect de consolă, în afara IDE-ului, a apărut singur.

## Proiecte partajate {#shared-projects}

Un proiect partajat (`.shproj`) conține fișiere sursă pe care alte proiecte le compilează ca și cum ar fi ale lor. El nu produce nimic propriu. OpenDevelop îl încarcă: apare în panoul **Proiecte** cu fișierele lui, iar un proiect care îi importă fișierul `.projitems` le compilează. Am încercat acest lucru cu un proiect de consolă pe macOS; fișierele au fost scrise manual, nu create în IDE.

## Editați fișierul de proiect {#edit-the-project-file}

Faceți clic dreapta pe un proiect și alegeți **Editează fișierul de proiect** pentru a-i modifica fișierul `.csproj` în editor. **Proiect > Opțiuni proiect** are setările proiectului într-o fereastră; consultați [Opțiunile unui proiect](building.md#project-options). Alegeți **Proprietăți** pentru a vedea proprietățile elementului selectat.

Când modificați un fișier pe care îl importă un proiect, cum ar fi `Directory.Build.props`, `Directory.Build.targets` sau `Directory.Packages.props`, începând cu 6.0.1 modificarea are efect fără repornire. Acest lucru funcționează și pentru un fișier nou cu unul dintre aceste nume și pentru o modificare făcută de Git sau de alt editor. OpenDevelop verifică aceste fișiere când reveniți la fereastra lui, când salvați unul dintre ele și după o comandă Git din IDE. Pentru modificările din exterior, opțiunea **Detectează modificările externe ale fișierelor** din **Instrumente > Opțiuni > General > Încărcare/Salvare** trebuie să fie activată, așa cum este implicit.

## Găsiți fișierele pe disc {#find-the-files-on-disk}

Faceți clic dreapta pe un proiect sau pe un fișier pentru aceste comenzi:

- **Deschide folderul în Explorer** arată folderul în managerul dumneavoastră de fișiere. Începând cu 6.0.1, pe macOS comanda se numește **Deschide folderul în Finder**, iar pe Linux **Deschide folderul în managerul de fișiere**.
- **Deschide folderul de ieșire** arată unde scrie compilarea programul.
- **Deschide în terminal** pornește un terminal în acel folder.

Primele două comenzi folosesc managerul de fișiere al sistemului dumneavoastră. Nu le-am încercat pe macOS și Linux.

## Redenumiți {#rename}

Faceți clic dreapta pe un fișier, un folder, un proiect sau un folder de soluție în panoul **Proiecte** și alegeți **Redenumește**. F2 face același lucru pentru elementul selectat și puteți redenumi și soluția. În acest caz, și fișierul ei de setări primește noul nume.

Numele nou îl tastați în rândul din arbore:

- Numele curent este selectat; la un fișier, numai partea de dinaintea primului punct.
- Enter preia numele nou, la fel și un clic în altă parte. Escape îl păstrează pe cel vechi.
- Un nume care nu este posibil este marcat în timp ce tastați, cu motivul dedesubt. Atunci Enter nu face nimic. Dacă părăsiți rândul, rămâne numele vechi, iar bara de stare arată de ce.

Nu am încercat încă tastarea acolo.

Un fișier deschis în editor rămâne deschis sub noul lui nume, cu modificările pe care nu le-ați salvat. Dacă alt fișier are deja numele nou, nu se schimbă nimic.

Numai fișierul primește numele nou. Pentru a redenumi o clasă în toate fișierele care o folosesc, consultați [editorul](editor.md#rename).

Cu versiuni de test 6.0.0, am redenumit o soluție, un fișier, un fișier deschis cu modificări nesalvate și un folder pe macOS cu Apple silicon, prin automatizarea IDE-ului. Nu am încercat Linux.
