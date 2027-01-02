# Designerul .NET MAUI

Designerul .NET MAUI arată o pagină MAUI ca o imagine pe care o puteți modifica, pe macOS, Windows și Linux.

> **Nou și în previzualizare.** Suplimentul face parte din lansarea `v6.0.2` a [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) și funcționează cu OpenDevelop 6.0.0 și mai nou. Instalați-l din **Managerul de suplimente**, după cum descrie [Suplimente adiționale](extra-addins.md). Programele care desenează paginile sunt programe separate, sub licența GPL 3.0; pachetul indică sursa lor.

## De ce aveți nevoie {#what-you-need}

- **macOS:** nimic în plus.
- **Windows:** [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 sau mai nou.

Fără Windows App Runtime sau GTK puteți edita XAML-ul unei pagini, dar aceasta nu este desenată.

## Proiectați o pagină {#design-a-page}

Deschideți fișierul `.xaml` al unei pagini MAUI și alegeți vizualizarea **Proiectare**.

- Faceți clic pe un element pentru a-l selecta. Panoul **Proprietăți** și schița documentului (**Document Outline**) urmăresc selecția.
- Trageți un element din **Caseta de instrumente** în pagină.
- Trageți un element pentru a-l muta. Trageți un ghidaj de redimensionare pentru a-i schimba dimensiunea. Într-o dispunere de tip stivă, mutarea schimbă ordinea.
- Ștergerea, decuparea, copierea, lipirea și anularea funcționează din taste și din meniul de clic dreapta.
- Faceți dublu clic pe un text pentru a-l modifica pe loc.
- Lista de deasupra imaginii are dimensiunile unui telefon, ale unei tablete și ale unui desktop, precum și tema luminoasă și cea întunecată.

Fiecare modificare este scrisă în XAML-ul paginii.

## Probleme cunoscute {#known-issues}

- Când imaginea și XAML-ul sunt unul lângă altul, XAML-ul arată o modificare doar după ce faceți clic în el. Modificarea nu se pierde.
- XAML-ul MAUI nu are completare.
- Previzualizările în emulatorul Android și în iOS Simulator nu sunt incluse.
- Pe două ecrane cu scalare diferită, imaginea poate părea neclară pe unul dintre ele.

## Ce s-a încercat {#what-was-tried}

Dezvoltatorii au instalat suplimentul cu Managerul de suplimente în OpenDevelop 6.0.2 pe Ubuntu (ARM64). Pagina a fost desenată cu GTK, a fost selectat un buton, i s-a schimbat textul, iar fișierul a fost salvat. Pe Windows au folosit mouse-ul pentru a selecta, muta și redimensiona un buton și pentru a anula, cu o compilare de dinaintea lansării. Pe macOS au încercat o compilare anterioară în OpenDevelop 6.0.1. Eu nu am încercat acest supliment.
