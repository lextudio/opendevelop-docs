# OpenDecompile {#opendecompile}

OpenDecompile deschide ansambluri .NET și le arată ca C#. Este suplimentul de decompilare al OpenDevelop de sine stătător, fără IDE. Citiți mai întâi [Instrumente independente](README.md) pentru a afla în ce stare este: a fost compilat și încercat numai pe macOS cu Apple silicon și încă nu se poate descărca nimic. Pictograma provine din [Project Roma](https://github.com/lextudio/project-roma), licențiat MIT.

## Ce puteți face {#what-you-can-do}

- Deschideți un ansamblu și parcurgeți-l în panoul **Ansambluri**.
- Căutați în el în panoul **Căutare** și aflați unde este folosit ceva în panoul **Analizează**.
- Citiți codul decompilat în editor.
- Folosiți meniurile **Fișier**, **Vizualizare** și **Ferestre** ale decompilatorului.
- Alegeți limba interfeței. Ea urmează sistemul, ca în IDE, și are aceleași limbi.

Funcționează ca ILSpy: ansamblurile sunt un arbore într-un panou propriu. În IDE sunt în schimb proiecte, dar funcțiile sunt aceleași. [OpenDevelop ca înlocuitor pentru ILSpy](../manual/ilspy.md) le descrie.

## Ce nu are {#what-it-does-not-have}

Nu există proiecte, compilări sau depanator. Editorul de text este acolo numai pentru a arăta cod.

## Neîncercate {#not-tried}

- Windows și Linux.
- Tot ce [pagina aceea](../manual/ilspy.md#not-tried) listează ca neîncercat.
