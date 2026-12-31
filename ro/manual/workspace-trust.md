# De ce OpenDevelop întreabă dacă aveți încredere într-un folder

Când deschideți o soluție dintr-un folder nou pentru el, OpenDevelop întreabă dacă aveți încredere în acel folder. Această pagină explică de ce. Cum să răspundeți se află în [Primul dumneavoastră proiect](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Deschideți un proiect pe care îl aveți deja](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Deschiderea unui proiect poate rula codul lui {#opening-a-project-can-run-its-code}

O soluție înseamnă mai mult decât text. Mai multe lucruri pe care le face un IDE cu ea execută cod care a venit cu soluția:

| Lucrare | Rulează cod din folder deoarece |
|---|---|
| Restaurare și compilare | MSBuild rulează țintele și sarcinile numite de fișierele de proiect |
| Analiza codului | Analizatoarele Roslyn și generatoarele de cod sursă sunt încărcate în IDE |
| Rulare, depanare și testare | Programul și testele lui sunt pornite |
| Designere | Vizualizarea de design încarcă ansamblurile proiectului și rulează constructorii controalelor lui |
| Servicii de limbaj | Completarea și erorile au nevoie de referințe, ceea ce pornește gazdele de limbaj |
| Terminal | Un shell pornește în folder |

Un folder dintr-o sursă necunoscută poate deci face orice pe calculatorul dumneavoastră de îndată ce pornește una dintre acestea.

## Mod restricționat {#restricted-mode}

Dacă nu aveți încredere în folder, OpenDevelop deschide soluția în Mod restricționat. Niciuna dintre lucrările de mai sus nu rulează: puteți citi și edita fișierele, numai cu culorile gramaticii, și nimic nu este compilat sau pornit. Terminalul o spune în bara de stare. **Restaurează pachetele** și **Rulează fără depanator** verifică și ele încrederea.

O decizie de încredere acoperă folderul și tot ce este sub el. OpenDevelop nu vă lasă să acordați încredere unei întregi unități de disc sau folderului de utilizator, deoarece ar acoperi mult prea mult.
