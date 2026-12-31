# OpenProbe {#openprobe}

OpenProbe face profilarea programelor .NET. Este suplimentul Profiler al OpenDevelop de sine stătător, fără IDE. Citiți mai întâi [Instrumente independente](README.md) pentru a afla în ce stare este: a fost compilat și încercat numai pe macOS cu Apple silicon și încă nu se poate descărca nimic.

## Ce puteți face {#what-you-can-do}

- **Profilează programul:** porniți un program, cu argumentele și directorul de lucru, și înregistrați-l de la prima instrucțiune. Programul este un executabil, un app host sau un `.dll` .NET. Alegeți profilarea **CPU** sau de **alocări**. IDE-ul are acum și această comandă, sub **Analiză > Profiler**.
- **Atașați-vă la un proces în execuție,** pentru profilare CPU sau de alocări.
- Folosiți un **port de diagnostic** pentru a aștepta un program pe care îl porniți dumneavoastră.
- Luați un **instantaneu al heap-ului** sau un **dump de memorie** al unui proces.
- Deschideți fișiere `.nettrace`, `.gcdump` și de dump și citiți-le cu Insights.

## Ce nu are {#what-it-does-not-have}

Comenzile care au nevoie de un proiect sau de depanator sunt ascunse în OpenProbe. În IDE, **Profile Selected Tests** este un exemplu.

## Neîncercate {#not-tried}

- Windows și Linux.
- Această pagină nu spune ce programe și runtime-uri poate profila. Nu am testat acest lucru pentru această pagină.

## Vedeți și {#see-also}

- [Suplimente adiționale](../manual/extra-addins.md): Profiler în IDE și ce funcționează acolo.
