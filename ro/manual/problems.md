# Erori și activități

Două panouri listează problemele și lucrul rămas în cod: **Lista erorilor** pentru ce a găsit compilatorul și **Listă de activități** pentru comentarii precum `TODO`. Pentru compilarea propriu-zisă, consultați [Compilarea](building.md).

Acești pași au fost încercați pe macOS în OpenDevelop 5.9.8 cu exemplul TipCalculator din [Primul dumneavoastră program OpenAvalon](../ui-framework/first-program.md). Unde textul spune 6.0, am încercat din nou într-o versiune de test 6.0.0.

## Lista erorilor {#error-list}

![Panoul Lista erorilor cu cele trei butoane](../../manual/images/error-list-pad.png)

Panoul are trei butoane sus. Fiecare arată câte intrări există: **Erori**, **Avertismente** și **Mesaje**. Tabelul de dedesubt are coloanele `!` (tipul intrării), **Linie**, **Descriere**, **Fișier** și **Cale**.

Două liste derulante restrâng lista:

| Listă derulantă | Opțiuni |
|---|---|
| **Domeniu** | Întreaga soluție, Documente deschise, Proiectul curent, Documentul curent |
| **Sursă** | Compilare + analiză live, Doar compilare, Doar analiză live |

Intrările de compilare provin de la ultima compilare. Intrările de analiză live provin de la serviciul de limbaj în timp ce tastați. O eroare pe care o raportează ambele este listată o singură dată. În 6.0 am verificat filtrul prin automatizarea IDE-ului cu o singură eroare de compilare, nu alegând din listele derulante.

Am pus o linie greșită în `Tip.cs`:

```csharp
int broken = "text";
```

Editorul o subliniază cu roșu în timp ce tastați. După o compilare, panoul a arătat în 6.0 „1 Errors, 0 Warnings, 0 Messages” și un rând: „Cannot implicitly convert type 'string' to 'int' (CS0029)”, cu linia și coloana. În 5.9.8, aceeași greșeală era listată de două ori, deoarece `dotnet build` afișează din nou fiecare diagnostic în rezumatul final, iar IDE-ul citea ambele linii; 6.0 o listează o singură dată. Prima încercare a folosit un proiect care vizează Windows pe macOS; acolo compilarea s-a oprit devreme cu un avertisment NETSDK1100, iar eu am adăugat `<EnableWindowsTargeting>true</EnableWindowsTargeting>` la proiect pentru a ajunge la compilator.

Deschideți panoul cu **Vizualizare > Lista erorilor**. Dublul clic pe o intrare merge la cod, ca în [Compilarea](building.md#errors-and-output). În 6.0, un dublu clic pe eroarea de mai sus a deschis `Tip.cs` cu cursorul la linia 7, coloana 18; primul clic doar a selectat rândul. A funcționat și în Lista de activități, cum se arată mai jos.

## Listă de activități {#task-list}

![Panoul Listă de activități cu un TODO și un HACK](../../manual/images/task-list.png)

Panoul **Listă de activități** adună comentariile care încep cu o etichetă. Am pus aceste două linii în `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Panoul le-a listat pe amândouă cu linia (7 și 8), textul și fișierul. Coloanele sunt `!`, **Linie**, **Descriere**, **Fișier** și **Cale**. Un dublu clic pe rândul `TODO` a pus cursorul la linia 7, coloana 5, în editor.

### Etichete {#tags}

Există câte un buton pentru fiecare etichetă în partea de sus a panoului: `TODO`, `HACK`, `FIXME`, `UNDONE` și `NOTE`. Un buton apăsat arată comentariile cu acea etichetă. Cu `TODO` dezactivat, lista a păstrat numai intrarea `HACK`. **Instrumente > Opțiuni** are o pagină **Listă de activități** pentru etichetele în sine; consultați [Opțiuni](options.md). Acea pagină listează cele cinci etichete în **Lista de tokenuri**, cu caseta **Nume** și butoanele **Adaugă**, **Schimbă** și **Elimină**. Pentru a adăuga o etichetă proprie, tastați-o în casetă și apăsați **Adaugă**. În 6.0 am adăugat `MYTAG`, iar un comentariu `// MYTAG: three` a apărut în panou. Am adăugat-o prin automatizarea IDE-ului și nu am repornit IDE-ul ca să văd dacă rămâne.

### Ce comentarii sunt găsite {#which-comments-are-found}

În 6.0 am încercat aceste comentarii într-un fișier C#, într-un fișier cu extensia `.vb`, într-un fișier cu extensia `.txt` și într-un fișier XAML. Panoul era setat pe fișierul curent:

| Comentariu | Listat |
|---|---|
| `// TODO: text` și `//TODO no space` | Da |
| `int a; // TODO: text` după cod | Da |
| `//   TODO: text` cu mai multe spații | Da |
| `// TODO` fără text | Da, cu textul `TODO` |
| `var u = "http://x"; // TODO: y` | Da |
| `// todo: text` cu litere mici | Nu |
| `/* TODO: text */` | Nu |
| `/// <summary>TODO: text</summary>` | Nu |
| `// not a TODO: text`, cu eticheta la mijloc | Nu |
| `"TODO: text"` într-un șir | Nu |
| `<!-- TODO: text -->` în XAML | Nu |
| `' TODO: text` și `REM TODO: text` în Visual Basic | Da |
| `' HACK: text` în Visual Basic | Da |
| `// TODO: text` într-un fișier `.txt` | Da |

Așadar, eticheta trebuie să înceapă comentariul, cu litere mari. În 5.9.8, comentariile Visual Basic nu erau găsite, iar o linie cu `//` într-un șir înaintea comentariului nu era listată; ambele funcționează în 6.0. Un tabulator înaintea etichetei nu a fost încercat din nou.

### Lista nu urmează fiecare editare {#the-list-does-not-follow-every-edit}

Când am tastat `// TODO: live` și un Enter final într-un fișier, intrarea a apărut imediat. Când am anulat apoi tastarea, intrarea a rămas în listă, iar textul ei era greșit: arăta `TODO: liveusing System.ComponentModel;`, care unește vechiul comentariu cu linia care îl urma. A dispărut când fișierele au fost scanate din nou, ceea ce am făcut cu o comandă de test. În 5.9.8, un fișier era scanat din nou când îl deschideați, apăsați Enter în el și în alte câteva cazuri; nu am verificat ce alte cazuri mai contează în 6.0. Salvarea fișierului nu a fost încercată de data aceasta. Dacă o intrare este învechită, deschideți din nou fișierul. În 5.9.8, funcționa și apăsarea lui Enter în fișier.

### Domeniu {#scope}

Caseta din stânga butoanelor spune unde caută panoul. Arăta **Soluție**. Panoul cunoaște aceste domenii: soluție, proiect, toate fișierele deschise, fișierul curent, spațiul de nume și clasa curentă. Setarea domeniului pe fișierul curent a păstrat ambele intrări, deoarece ambele comentarii sunt în fișierul deschis. L-am setat printr-o comandă de test. Deschiderea listei cu un clic și alegerea unei intrări nu au schimbat domeniul în testul meu, așa că nu pot spune cum se comportă cu mouse-ul.
