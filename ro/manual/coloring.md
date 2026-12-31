# Cum își primește codul culorile

Această pagină explică de unde provin culorile din editor. Pentru a le schimba, consultați [Fonturi, culori și teme](appearance.md#colors-of-the-code).

## Două straturi {#two-layers}

Culorile unui fișier provin din două straturi, unul peste altul.

**Gramatica.** Fiecare limbaj care are culori, inclusiv C#, este colorat de o gramatică TextMate: același tip de gramatică pe care îl folosește VS Code. Gramatica citește textul și atribuie cuvintelor cheie, șirurilor, comentariilor și altor părți tipurile lor. Tema de sintaxă selectată transformă fiecare tip într-o culoare. Editorul alege gramatica după extensia fișierului, așa că un fișier cu o extensie necunoscută nu are culori.

**Serviciul de limbaj.** Pentru C# și alte câteva limbaje, serviciul de limbaj știe mai mult decât gramatica: știe ce nume este o clasă, o structură, o metodă sau un câmp. El colorează aceste nume peste culorile gramaticii.

Serviciul de limbaj are nevoie de proiect și de referințele lui. Într-o soluție în Mod restricționat nu rulează, așa că rămân numai culorile gramaticii; consultați [De ce întreabă OpenDevelop dacă aveți încredere într-un folder](workspace-trust.md).

## Ce schimbă fiecare setare {#what-each-setting-changes}

| Setare | Schimbă |
|---|---|
| **Editor de text > Temă de sintaxă** | Culorile ambelor straturi |
| **Editor de text > Evidențiere** | Culorile din jurul codului: fundal, text normal, selecție, numere de linie, marcaje |
| **Editor de text > Teme de sintaxă personalizate** | Propriile teme pentru ambele straturi, create dintr-o copie sau un import |

Ambele straturi își iau culorile din tema de sintaxă. Pentru un nume precum o clasă sau un parametru, editorul folosește prima culoare găsită: culoarea setată într-o temă personalizată pentru acel tip de nume, apoi culoarea temei pentru tipul de cod corespunzător, apoi o culoare fixă.

## Dacă veniți de la SharpDevelop {#coming-from-sharpdevelop}

SharpDevelop colora codul cu propriile definiții `.xshd`. OpenDevelop nu le mai folosește și nu citește fișiere `.xshd`. Un limbaj fără gramatică TextMate nu are culori.
