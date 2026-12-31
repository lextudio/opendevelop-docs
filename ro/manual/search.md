# Căutare

**Căutare > Caută** (Ctrl+Shift+F) deschide fereastra **Caută în fișiere**. Caută text în fișierele soluției și arată potrivirile în panoul **Rezultatele căutării**. Pentru redenumirea unui simbol, consultați [Editarea codului](editor.md).

Acești pași au fost încercați pe macOS cu exemplul TipCalculator din [Primul dumneavoastră program OpenAvalon](../ui-framework/first-program.md). Fereastra și opțiunile au fost încercate din nou într-o versiune de test 6.0.0, după cum se notează mai jos; testele anterioare s-au făcut în 5.9.8.

## Fereastra Caută în fișiere {#the-find-in-files-window}

![Fereastra Caută în fișiere](../../manual/images/find-in-files.png)

| Câmp | Ce face |
|---|---|
| **Caută** | Textul de căutat. Lista își amintește căutările anterioare. |
| **Caută în** | Unde să caute: **documentul curent**, **selecția curentă**, **toate documentele deschise**, **întregul proiect** sau **întreaga soluție**. |
| **Tipuri de fișiere** | Un model de nume de fișier, `*.*` la început. |
| **Respectă majuscule/minuscule** | Deosebește `Percent` de `percent`. Fără ea, ambele se potrivesc. |
| **Potrivește cuvântul întreg** | Găsește textul numai ca cuvânt întreg. |
| **Folosește expresii regulate** | Citește textul ca expresie regulată. |

**Găsește tot** rulează căutarea și listează fiecare potrivire. **Găsește următorul** nu este disponibil până nu ați tastat text. În 6.0 am tastat `Percent` și am apăsat **Găsește următorul** de trei ori. De fiecare dată editorul a selectat următoarea potrivire, fără Respectă majuscule/minuscule: `percent` la linia 8, `Percent` la linia 18 și `percent` la linia 20 din `Tip.cs`. Fereastra a rămas deschisă în timpul acesta. Am trimis F3 o dată dintr-un instrument de test după închiderea ferestrei; selecția nu s-a mutat, dar este posibil ca instrumentul să nu trimită tasta așa cum o face o tastatură, deci F3 și **Căutare > Găsește următorul** nu sunt confirmate.

Numele din **Caută în** provin din codul sursă OpenDevelop; fereastra a arătat cinci intrări, iar căutarea în întreaga soluție a fost încercată. Opțiunile au fost încercate cu o comandă de test care rulează aceeași căutare în fișierele deschise, cu o copie a exemplului care avea un fișier `Words.cs` a cărui primă linie este `// Percent percent PERCENT PercentX xPercent`:

- Fără **Respectă majuscule/minuscule**, o căutare după `Percent` a găsit toate grafiile, inclusiv `PercentX` și `xPercent`. Cu ea, numai grafia exactă.
- **Potrivește cuvântul întreg** a omis `PercentX` și `xPercent`. Cu **Respectă majuscule/minuscule** activată și ea, s-a găsit numai cuvântul întreg exact.
- Cu **Folosește expresii regulate**, `a.b` a găsit `a.b`, `a1b` și `a+b`. Fără ea, numai `a.b`. Un model cu o paranteză lipsă, `(`, a dat eroarea „Invalid pattern '(' at offset 1. Not enough )'s.” și niciun rezultat.
- **Tipuri de fișiere**: în 5.9.8 acest câmp nu a avut efect în test. În 6.0, aceeași comandă de test, rulată pentru întreaga soluție și pentru fișierele deschise, a găsit potriviri în fișiere `.cs` și `.xaml` cu `*.*` și cu `*.cs;*.xaml`, numai în fișiere `.cs` cu `*.cs`, numai în fișiere `.xaml` cu `*.xaml` și nimic cu `*.txt`. Apoi am pus aceleași modele în câmpul **Tipuri de fișiere** al ferestrei înseși și am apăsat **Găsește tot**. Panoul Rezultatele căutării a arătat 6 potriviri pentru `*.cs`, 2 pentru `*.xaml`, 8 pentru `*.cs;*.xaml` și niciuna pentru `*.txt`.


## Panoul Rezultatele căutării {#the-search-results-pad}

Apăsați **Găsește tot**, iar panoul **Rezultatele căutării** se deschide în partea de jos a ferestrei.

![Panoul Rezultatele căutării cu potrivirile pentru Percent](../../manual/images/search-results.png)

Prima linie spune ce s-a căutat și câte potriviri există în câte fișiere, de exemplu „Occurrences of 'Percent' (8 occurrences in 2 files)”. Fiecare potrivire este o linie cu numărul liniei și al coloanei în paranteze, textul liniei cu potrivirea îngroșată și fișierul. Fără **Respectă majuscule/minuscule**, căutarea după `Percent` a găsit și `percent`.

Elementul **Instrumente** din meniul Ferestre listează panoul Rezultatele căutării (neîncercat în această versiune). Cele două butoane cu săgeată de la capătul barei de instrumente a panoului extind și restrâng toate grupurile. Cele două butoane cu pictogramă de căutare de la început nu au fost încercate.

## Înlocuire {#replace}

**Căutare > Înlocuiește** (Ctrl+H) este aceeași fereastră pentru modificarea textului. Am încercat înlocuirea cu o comandă de test, care face aceeași muncă în textul deschis în editor și nu salvează fișierul:

- O expresie regulată cu un grup, `foo\((\d+)\)` înlocuită cu `bar[$1]`, a schimbat `foo(1)` în `bar[1]` și `foo(22)` în `bar[22]`.
- Cu **Respectă majuscule/minuscule** și **Potrivește cuvântul întreg**, înlocuirea lui `Percent` cu `Q` a schimbat numai singurul `Percent` de sine stătător, nu `percent`, `PERCENT`, `PercentX` sau `xPercent`.

Fereastra însăși, cu butoanele **Înlocuiește** și **Înlocuiește tot**, nu a fost deschisă pentru această pagină.
