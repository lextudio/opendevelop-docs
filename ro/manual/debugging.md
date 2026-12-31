---
description: Depanați un program .NET în OpenDevelop. Puncte de întrerupere, execuție pas cu pas, variabile, expresii urmărite, atașare la un proces și profiluri de lansare, împreună cu comenzile rapide.
---

# Depanarea

Această pagină folosește un program mic. Pentru a urma pașii, creați o aplicație de consolă ca în [Primul dumneavoastră proiect](first-project.md) și înlocuiți conținutul fișierului `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Învățați C#](walkthroughs/learn-csharp.md), [Primul dumneavoastră program de consolă](walkthroughs/first-console-program.md), [Scrieți un program în TypeScript](walkthroughs/first-node-program.md), [Depanare avansată](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Opriți programul la o linie {#stop-at-a-line}

1. Faceți clic pe marginea din stânga liniei `total += i;` sau puneți cursorul pe linie și apăsați F9. Un marcaj roșu arată punctul de întrerupere.
2. Apăsați F5. Programul pornește și se oprește înainte de a rula acea linie.
3. Priviți panoul **Variabile locale**: `total` este 0, iar `i` este 1.
   ![Programul este oprit la punctul de întrerupere, iar panoul arată variabilele](../../manual/images/debugging.png)

4. Apăsați F10 pentru a rula linia. `total` devine 1.
5. Apăsați F5 pentru a continua până când punctul de întrerupere este atins din nou sau Shift+F5 pentru a încheia programul.

## Comenzi {#commands}

| Ce doriți să faceți | Comandă | Tastă rapidă |
|---|---|---|
| Porniți în depanator | **Depanare > Rulează** | F5 |
| Porniți fără depanator | **Depanare > Rulează fără depanator** | Ctrl+F5 (Alt+F5 pe macOS) |
| Puneți sau eliminați un punct de întrerupere | **Depanare > Comută punctul de întrerupere** | F9 |
| Rulați linia | **Depanare > Pas peste** | F10 |
| Intrați în metoda pe care o apelează linia | **Depanare > Pas în interior** | F11 |
| Terminați metoda și opriți-vă în apelantul ei | **Depanare > Pas în afară** | Shift+F11 |
| Rulați până la următorul punct de întrerupere | **Depanare > Continuă depanarea** | F5 |
| Opriți un program care rulează acolo unde se află | **Depanare > Întrerupe** | |
| Încheiați programul | **Depanare > Oprește procesul** | Shift+F5 |
| Încheiați depanarea și lăsați programul să ruleze mai departe | **Depanare > Detașează** | |

Cât timp programul este oprit, meniul contextual al editorului are și comenzile **Rulează până la cursor** și **Setează instrucțiunea curentă**.

Începând cu 6.0.1, Ctrl+F10 (Cmd+F10 pe macOS) rulează până la linia cursorului în timpul depanării. Tot începând cu 6.0.1, documentele aflate în ferestre proprii și grupurile de file rămân la locul lor când depanarea începe sau se termină, iar tastatura revine la document.

## Puncte de întrerupere care fac mai mult {#breakpoints-that-do-more}

Faceți clic dreapta pe un punct de întrerupere pentru a schimba când oprește programul:

- **Condițional**: numai dacă o expresie este adevărată, de exemplu `i == 2`.
- **Număr de atingeri**: numai după ce linia a fost atinsă de un anumit număr de ori. Scrieți `5`, `>=5` sau `%3` pentru fiecare a treia oară.
- **Jurnal**: nu oprește programul, ci scrie un mesaj în ieșire.

Panoul **Puncte de întrerupere** listează toate punctele de întrerupere. Acolo puteți dezactiva unul fără să îl pierdeți.

## Examinați programul {#look-at-the-program}

Aceste panouri se află în meniul **Vizualizare > Depanare**:

| Panou | Ce arată |
|---|---|
| **Variabile locale** | Variabilele metodei curente |
| **Urmărire** | Expresiile pe care le introduceți |
| **Stivă de apeluri** | Apelurile care au dus la linia curentă; faceți dublu clic pe unul pentru a merge la el |
| **Fire de execuție** | Firele de execuție ale programului |
| **Consolă** | Evaluează o expresie pe care o tastați |
| **Module încărcate** | Ansamblurile care sunt încărcate |

## Alegeți ce pornește F5 {#choose-what-f5-starts}

F5 pornește proiectul de pornire, pe care îl setați cu **Proiect > Setează ca proiect de pornire**. Lista din bara de instrumente de depanare conține profilurile din fișierul `Properties/launchSettings.json` al proiectului, care setează argumente, variabile de mediu și URL-uri. Pentru un proiect care vizează mai multe platforme, lista decide și care dintre ele rulează.

Un folder pe care îl [deschideți fără soluție](projects.md#open-a-folder) poate fi depanat prin fișierul lui `.vscode/launch.json`. Am încercat o configurație `node`: butonul **Rulează** din bara de instrumente a pornit programul cu valorile din `args`, iar programul s-a oprit la un punct de întrerupere. Pentru aceasta este nevoie de Node.js. Alte tipuri de configurații nu au fost încercate.

## Depanați ceva care rulează deja {#debug-something-that-already-runs}

**Depanare > Atașează la proces** conectează depanatorul la un program .NET care rulează. **Depanare > Depanează executabilul** pornește un program care nu face parte din soluție. Vă puteți atașa la un proces și în timp ce depanați deja un program.

Pentru a încheia depanarea, alegeți una dintre aceste comenzi:

| Comandă | Un program la care v-ați atașat | Un program pornit de OpenDevelop |
|---|---|---|
| **Depanare > Oprește procesul** | Rulează mai departe | Se încheie |
| **Depanare > Detașează** | Rulează mai departe | Rulează mai departe |

Ambele acționează asupra tuturor programelor pe care le depanați. Un program atașat rulează mai departe și când închideți OpenDevelop. Am încercat cele două comenzi pe macOS cu aplicații de consolă, nu pe Windows sau Linux, și nu am încercat închiderea OpenDevelop.

**Depanare > Reatașează la proces** se atașează din nou la ultimul program, chiar dacă acesta a fost repornit între timp. Am încercat comanda cu o aplicație de consolă pe macOS.

## Depanați mai multe programe {#debug-several-programs}

Depanatorul poate depana mai multe programe în același timp, de exemplu mai multe [proiecte de pornire](projects.md#the-startup-project), serviciile unei aplicații [Aspire](aspire.md) sau un proces la care vă atașați în timpul depanării. Când un program se oprește, și celelalte sunt puse în pauză, iar **Continuă** le pornește din nou pe toate. Pentru a le lăsa pe celelalte să ruleze, debifați **Întrerupe toate programele când unul dintre ele se oprește** în **Instrumente > Opțiuni > Depanare**. Nu am încercat această punere în pauză.

Panourile de depanare, **Continuă** și comenzile de execuție pas cu pas urmează un singur program. Pentru a-l alege, folosiți lista de procese din bara de instrumente de depanare sau faceți dublu clic pe el în fereastra **Procese**. Dacă un alt program se oprește în timp ce examinați unul oprit, IDE-ul îl arată după ce continuați.

**Oprește** încheie depanarea tuturor. Cele la care v-ați atașat rulează mai departe.

Am încercat două proiecte de pornire și două servicii ale unei aplicații Aspire pe macOS cu Apple silicon, prin automatizarea IDE-ului: ambele programe au fost listate, fiecare a putut fi ales, iar **Oprește** le-a încheiat. M-am atașat și la un al doilea program: **Oprește** l-a încheiat pe cel pornit, iar cel atașat a rulat mai departe. Nu am încercat situația în care un alt program se oprește în timp ce examinați unul.

## Intrați în codul unui pachet {#step-into-a-package}

Depanatorul poate deschide codul sursă al unui pachet NuGet prin SourceLink, dacă pachetul înregistrează unde se află sursa lui. Sursa este descărcată când intrați pas cu pas în pachet sau selectați unul dintre cadrele lui. Nu am încercat acest lucru.

## Depanați cod fără sursă {#decompiled-code}

Puteți depana o bibliotecă fără codul ei sursă. OpenDevelop o decompilează în C#.

1. Puneți programul în pauză, de exemplu la un punct de întrerupere.
2. Fereastra **Stivă de apeluri** nu arată cadrele bibliotecilor. Faceți clic dreapta în ea și alegeți **Arată codul extern**. Cadrul decompilat în care s-a oprit programul este întotdeauna în listă.
3. Faceți dublu clic pe un cadru al bibliotecii. Fișierul decompilat se deschide la instrucțiunea care rulează.
4. Puneți puncte de întrerupere în acel fișier, priviți variabilele locale sau executați codul pas cu pas.

Fila are un lacăt și **[decompiled]** după nume, iar biblioteca apare în panoul **Proiecte**. Puteți citi codul, dar nu îl puteți modifica. Punctele de întrerupere sunt atinse și când porniți din nou programul. Când depanatorul găsește simbolurile și sursa originale ale bibliotecii, le arată pe acestea și nu decompilează.

Puteți, de asemenea, să faceți clic dreapta pe o bibliotecă în fereastra **Module încărcate** și să alegeți **Deschide codul decompilat**. Consultați [Citirea unui ansamblu fără codul sursă](assemblies.md).

**Pas în interior** intră în codul unei biblioteci numai când opțiunea **Folosește funcția „Just My Code” la pas cu pas** este dezactivată în **Instrumente > Opțiuni > Depanare**. În mod implicit este activată, iar atunci **Pas în interior** rămâne în codul dumneavoastră. Cu opțiunea dezactivată, depanatorul se oprește și în mici metode ajutătoare din .NET; **Pas în afară** vă aduce înapoi.

O bibliotecă mare are nevoie de timp la prima folosire: pentru biblioteca de bază a .NET au fost necesare între 20 și 25 de secunde pe computerul meu și peste două minute într-o mașină virtuală lentă. Bara de stare arată progresul, iar **Anulează** oprește operația. În acest caz, codul nu este disponibil până când porniți din nou depanarea.

Dacă nu se deschide niciun cod:

- Este posibil ca opțiunea **Decompilează codul fără simboluri la depanare** să fie dezactivată în **Instrumente > Opțiuni > Decompilator**. În acest caz, bara de stare vă anunță.
- Unele biblioteci nu au nicio intrare în directorul de depanare, iar OpenDevelop nu poate crea simboluri pentru ele. Panoul **Ieșire** vă anunță.

Am încercat acest lucru pe macOS și Linux, iar dezvoltatorii l-au încercat pe Windows, cu biblioteci din .NET și cu Newtonsoft.Json.

## Depanați împreună C# și C++ {#native-code}

Pe Windows x64, o singură sesiune de depanare poate cuprinde un program C# și bibliotecile C++ pe care le apelează.

1. Compilați biblioteca C++ cu informații de depanare și păstrați fișierul ei `.pdb`.
2. Deschideți opțiunile proiectului C# cu **Proiect > Opțiuni proiect**. Pe pagina **Depanare**, selectați **Depanează și codul nativ (C++, pe Windows x64)**. Opțiunea este dezactivată în mod implicit.
3. Puneți puncte de întrerupere în fișierele `.cs` și `.cpp` și apăsați F5.

Fereastra **Stivă de apeluri** arată apoi apelurile ambelor limbaje într-o singură listă. Variabilele locale și parametrii funcțiilor C++ sunt afișați împreună cu structurile lor, iar **Pas în interior**, **Pas peste** și **Pas în afară** trec din C# în C++ și înapoi.

Opțiunea este proprietatea `EnableUnmanagedDebugging` a proiectului. Pentru a o activa numai pentru un profil de lansare, scrieți aceasta în `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Ce nu face:

- Funcționează numai pe Windows x64. Pe alte sisteme se depanează numai codul C#.
- Este pentru programele pe care le porniți cu F5, nu pentru **Atașează la proces**.
- Puteți vedea valorile variabilelor C++, dar nu le puteți modifica. O expresie urmărită poate numi doar variabile, membri și elemente, de exemplu `a.b->c[1]`.
- Un punct de întrerupere în cod C++ nu poate avea o condiție.
- Hot Reload este dezactivat. Ieșirea **Depanare** vă anunță.
- Programul se încheie când opriți depanarea. Nu vă puteți detașa de el.
- Codul C++ fără simboluri nu are o sursă în care programul să se poată opri.

Bibliotecile C++/CLI, compilate cu `/clr`, nu au nevoie de această opțiune: codul lor gestionat se depanează la fel ca C#.

Dezvoltatorii au încercat acest lucru în IDE pe Windows x64, cu o versiune de test 6.0.0 și cu depanatorul inclus în ea. Eu nu l-am încercat.

Pentru a deschide și a compila în OpenDevelop și biblioteca C++, consultați [Proiecte C++](cpp-projects.md).

## Modificați codul în timp ce rulează {#change-code-while-it-runs}

**Depanare > Pornește Hot Reload** pornește programul cu Hot Reload, dacă tipul de proiect îl acceptă. Editați codul, apoi alegeți **Depanare > Aplică modificările Hot Reload**. În **Instrumente > Opțiuni > Depanare > General** puteți seta ca modificările să fie aplicate la fiecare salvare. Hot Reload este dezactivat cât timp [depanați și cod C++](#native-code).

Hot Reload pentru C# funcționează și după **Depanare > Atașează la proces**, dacă programul a fost pornit cu variabila de mediu `DOTNET_MODIFIABLE_ASSEMBLIES=debug` și este versiunea compilată din folderul de ieșire al proiectului dumneavoastră. Am încercat acest lucru pe macOS cu o aplicație de consolă: a fost aplicată o modificare care nu fusese salvată. Pe Linux nu a rulat încă. Când programul nu poate primi modificări, de exemplu pentru că variabila lipsește, ieșirea **Depanare** conține o linie care începe cu „No Hot Reload:” și arată motivul. Pentru containere, consultați [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Alte ferestre și comenzi {#more-debugger-windows}

Am încercat această parte pe o versiune de test 6.0.0 pe macOS cu Apple silicon, cu o mică aplicație de consolă, prin automatizarea IDE-ului. Ce nu am încercat este marcat. Testele proprii ale proiectului pentru aceste funcții rulează pe Windows și macOS. Pe Linux se verifică numai depanarea de bază.

**Mai multe ferestre.** **Variabile automate**, **Stive paralele**, **Memorie**, **Registre** și **Dezasamblare** sunt noi. **Urmărire rapidă** (Shift+F9) evaluează o expresie și o urmărește în timp ce executați pas cu pas. În fereastra **Fire de execuție** puteți îngheța firele, puteți comuta între ele și le puteți marca pe cele pe care doriți să le regăsiți; nu am încercat marcajele.

- **Activități** listează activitățile neterminate ale programului: metodele `async` care așteaptă la un `await` și activitățile pe care le rulează un fir de execuție. Lista din partea de sus a ferestrei **Stive paralele** comută între fire de execuție și activități.
- **Urmărire paralelă** arată valorile expresiilor dumneavoastră în fiecare apel al metodei curente, pe toate firele de execuție.
- **Explorator de urmărire a stivei** primește o urmă a stivei pe care o lipiți, de exemplu dintr-un jurnal. Faceți dublu clic pe o linie pentru a merge la codul ei din soluția deschisă. O cale de pe un alt computer este potrivită după numele fișierului.
- **Arbore vizual live** și **Explorator de proprietăți live** arată elementele unui program WPF care rulează și proprietățile lor. Porniți programul cu Hot Reload. Cu **Selectează un element** puteți face clic pe un element din program pentru a-l găsi în arbore, iar acolo puteți schimba o valoare locală. Cât timp programul este în pauză, ferestrele nu arată nimic nou. Nu le-am încercat pe acestea două.

  Începând cu 6.0.1, când treceți cu indicatorul peste insigna Hot Reload din bara de titlu a programului care rulează, aceasta arată două butoane pentru ele. **Arbore vizual live** aduce IDE-ul în prim-plan cu acea fereastră, iar **Selectează un element** începe sau încheie alegerea unui element.

Fereastra **Registre** conține și registrele vectoriale și registrele de control pentru virgulă mobilă: `V0` până la `V31` pe ARM64 și `XMM0` până la `XMM15` pe x64. Un program x86 pe 32 de biți nu are niciunul. Ele apar numai cât timp este selectat cadrul de sus al stivei de apeluri. Sugestia unui registru vectorial îl interpretează ca valori double, float și întregi. Am văzut `V0` până la `V31` pe macOS cu Apple silicon; x64 nu a fost încercat.

**Programe de consolă în terminal.** Un program de consolă pe care îl depanați rulează în panoul **Terminal**, unde puteți tasta datele lui de intrare. Panoul rămâne în față în timpul depanării și după încheierea programului. Pentru a avea rezultatul în ieșirea **Depanare**, dezactivați **Rulează programele de consolă în fereastra Terminal, care le preia intrarea** în **Instrumente > Opțiuni > Depanare**. Dacă programul nu a putut fi pornit, în față apare ieșirea **Depanare**, cu motivul. Nu am încercat un program care nu poate fi pornit.

Pe macOS și Linux, și un program de consolă pornit fără depanator (Ctrl+F5, pe macOS Alt+F5) rulează în panoul **Terminal**, conform aceleiași opțiuni. Pe Windows își păstrează propria fereastră de consolă. **Oprește procesul** (Shift+F5) nu este disponibil pentru un astfel de program: apăsați Ctrl+C în fila sa sau închideți fila.

**Modificați o valoare.** În fereastra **Variabile locale**, dați unei variabile locale o valoare nouă. Tot acolo puteți modifica și membrii și elementele de tablou ale unei valori extinse. Modificarea lor în **Urmărire**, în **Urmărire rapidă** și în sugestie nu a fost încercată.

**Găsiți o valoare.** **Variabile locale**, **Variabile automate** și **Urmărire** au o bară de căutare care caută un nume, o valoare sau un tip, inclusiv în interiorul valorilor extinse. Ea este ascunsă până când aveți nevoie de ea: apăsați Ctrl+F (Cmd+F pe macOS) în panou sau alegeți **Caută** în meniul care apare la clic dreapta lângă rânduri. Escape o închide și arată din nou toate valorile. **Arată valorile în hexazecimal** din meniul contextual al unei valori schimbă modul în care sunt afișate toate numerele.

**Colecții.** Vizualizatorul unei liste sau al unui tablou arată un rând pentru fiecare element și o coloană pentru fiecare membru al elementelor. Puteți filtra și sorta rândurile și le puteți exporta într-un fișier CSV. Nu am încercat acest lucru.

**Puncte de întrerupere care fac mai mult.** Faceți clic dreapta pe un punct de întrerupere pentru a-l face **Temporar**, astfel încât să fie eliminat după ce oprește programul, pentru a-l limita la un fir de execuție sau la un proces cu **Filtru** ori pentru a-l pune să aștepte alt punct de întrerupere cu **Așteaptă**. Dați punctelor de întrerupere **Etichete** pentru a le grupa în fereastra **Puncte de întrerupere**. Caseta de selectare a unui grup activează sau dezactivează toate punctele lui de întrerupere. **Exportă punctele de întrerupere** și **Importă puncte de întrerupere** le salvează într-un fișier și le citesc înapoi. Nu am încercat **Filtru** și **Așteaptă**.

**Deplasați-vă prin program.** **Forțează rularea până la cursor** merge la linia cursorului și ignoră punctele de întrerupere de pe drum. **Afișează instrucțiunea următoare** revine la instrucțiunea care rulează în continuare, după ce ați privit alt cod. Bara de instrumente **Depanare** listează firele de execuție și cadrele stivei cât timp programul este în pauză. Am încercat numai prima dintre acestea trei.

**O a doua instanță.** **Depanare > Pornește o instanță nouă** din meniul contextual al unui proiect îl pornește încă o dată, alături de programele pe care le depanați deja.

**Generatoare de surse.** Un proiect de generator sau de analizor care are un profil de lansare `DebugRoslynComponent` pornește cu F5, iar punctele de întrerupere din el sunt atinse. Nu am încercat acest lucru.

**Puncte de întrerupere și execuție pas cu pas.** Un punct de întrerupere de funcție oprește programul într-o metodă, după numele ei: **Depanare > Punct de întrerupere de funcție nou**. Un punct de instantaneu înregistrează variabilele fără să oprească programul, în fereastra **Instantanee**. **Depanare > Pas în apelul specificat** listează apelurile de pe linie, iar dumneavoastră alegeți în care să intrați. **Run to Click** arată o săgeată lângă o linie cât timp programul este în pauză, iar un clic rulează programul până la ea. Opțiunea care ține suspendate celelalte fire de execuție în timpul execuției pas cu pas nu a fost încercată.

**În editor.** Cât timp programul este în pauză, valorile variabilelor apar în mici bule colorate după liniile care le folosesc: albastru-cenușiu pentru o valoare, portocaliu pentru una care s-a schimbat de la ultima oprire și verde-deschis pentru timpul necesar unui pas. O valoare care nu încape în lățimea editorului este scurtată sau omisă, așa că un editor mai lat arată mai mult. Pentru a dezactiva valorile, debifați **Afișează valorile variabilelor la sfârșitul liniilor în timpul depanării** în **Instrumente > Opțiuni > Depanare**.

PerfTips arată cât a durat un pas, iar o sugestie cu date poate fi fixată la linia ei. Șirurile JSON au un vizualizator care le arată ca arbore. Vizualizatoarele pentru HTML și imagini nu au fost încercate.

**Excepții.** Când o excepție oprește programul, un card de sub linie arată tipul și mesajul ei, în locul unei casete de dialog.

**Biblioteci.** Depanatorul caută simbolurile originale ale unei biblioteci în folderele dumneavoastră de simboluri și, când activați această opțiune, pe servere de simboluri. El arată sursa originală înainte de a recurge la [decompilare](#decompiled-code). Am încercat acest lucru cu Newtonsoft.Json. Se arată și sursa încorporată într-un PDB; acest lucru nu a fost încercat.

**Imagini de memorie.** **Depanare > Depanează un dump de memorie** deschide un fișier cu o imagine de memorie, ca să îi puteți citi firele de execuție, stivele și variabilele. Imaginea trebuie să provină de pe același sistem de operare și de pe aceeași arhitectură ca IDE-ul. Am deschis o imagine pe care runtime-ul .NET a scris-o la blocarea unui program (`DOTNET_DbgEnableMiniDump=1`) și una pe care am salvat-o la un punct de întrerupere cu **Depanare > Salvează dump-ul ca**.

**Just My Code.** Opțiunea din **Instrumente > Opțiuni > Depanare** este activată la început. Cu opțiunea dezactivată, **Pas în interior** intră [în biblioteci](#decompiled-code).

## Dacă un punct de întrerupere nu este atins {#if-a-breakpoint-is-not-hit}

- Compilați configurația Debug. Codul Release este optimizat, așa că o linie poate să nu mai existe ca atare.
- Compilați din nou dacă s-a schimbat codul de la ultima compilare.
