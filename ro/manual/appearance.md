# Fonturi, culori și teme

## Tema IDE-ului {#theme-of-the-ide}

Alegeți tema ferestrelor și meniurilor în **Instrumente > Opțiuni > General > Temă IDE**: Visual Studio Light, Visual Studio Dark sau Visual Studio Blue.

Barele de titlu ale ferestrei și ale casetelor de dialog urmează tema pe Windows. Pe Windows 10 sunt numai deschise sau închise. Pe Linux o urmează acolo unde desktopul permite programului să aleagă. Nu am încercat acest lucru.

Și bara de titlu a unei casete de dialog de pe macOS este deschisă sau închisă, după temă.

Pe macOS, **Instrumente > Opțiuni > General > macOS Window** decide dacă meniul se află în bara de meniu macOS și dacă fereastra este translucidă.

## Întrebări și avertismente {#message-boxes}

Casetele cu întrebări și avertismente urmează tema. Apăsați Y sau N pentru a răspunde la o întrebare cu da sau nu și Ctrl+C pentru a copia textul, de exemplu pentru un raport de eroare. Escape anulează, dar o întrebare care are numai **Da** și **Nu** rămâne deschisă. Nu am încercat încă acest lucru.

## Fontul editorului {#editor-font}

Alegeți fontul și dimensiunea lui în **Instrumente > Opțiuni > Editor de text > General**. Aceeași pagină activează ligaturile. Fontul editorului nu modifică meniurile și panourile.

Fontul implicit este OpenMono, care vine cu OpenDevelop, așa că nu trebuie instalat. Terminalul are propriul font, în **Instrumente > Opțiuni > General > Terminal**.

Pentru a folosi alt font, instalați-l mai întâi în sistemul de operare:

- Windows: alegeți **Install** în meniul contextual al fișierului de font.
- macOS: deschideți fișierul în Font Book.
- Linux: copiați fișierul în `~/.local/share/fonts` și rulați `fc-cache`.

Reporniți OpenDevelop dacă fontul nu apare în listă. Alegeți un font monospațiat, altfel coloanele codului nu se aliniază. Caracterele pe care fontul nu le are, cum ar fi cele chinezești sau emoji, sunt afișate cu alt font.

Rețineți că

- Pe Windows, OpenDevelop folosește ClearType.
- Pe macOS, OpenDevelop folosește Core Text pentru textul mic din editor, meniuri și panouri.
- Pe Linux, OpenDevelop folosește FreeType. Dacă biblioteca FreeType a sistemului lipsește, OpenDevelop folosește motorul de redare încorporat.

## Culorile codului {#colors-of-the-code}

**Instrumente > Opțiuni > Editor de text > Temă de sintaxă** alege culorile codului în fiecare fișier care are culori, inclusiv C#. Alegeți o temă pentru temele IDE deschise și una pentru cele închise. Editorul trece de la una la alta odată cu IDE-ul, iar o alegere nouă se aplică imediat.

| Pentru | Teme |
|---|---|
| Teme IDE deschise | AtomOneLight, HighContrastLight, Light, LightPlus (implicită), QuietLight, SolarizedLight, VisualStudioLight |
| Tema IDE închisă | Abbys, AtomOneDark, Dark, DarkPlus (implicită), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Tema colorează și numele pe care le cunoaște serviciul de limbaj, cum ar fi clasele, metodele, parametrii și câmpurile.

### Propriile teme de sintaxă {#your-own-syntax-themes}

Temele de sintaxă personalizate sunt noi în 6.0.0. Sunt pe pagina **Instrumente > Opțiuni > Editor de text > Teme de sintaxă personalizate**. Fiecare temă are un nume și este păstrată până o ștergeți. Apare sub **Temă de sintaxă** ca „*name* (custom)”, pe partea deschisă sau pe cea închisă.

Pentru a modifica unele culori ale unei teme care vă place:

1. Alegeți tema sub **Temă de sintaxă**.
2. Pe **Teme de sintaxă personalizate**, alegeți **Copiază curentul** și dați copiei un nume.
3. Alegeți **Editează culorile**. Fiecare element, cum ar fi Comment, Keyword sau nume de clasă, are o culoare (`#RRGGBB`), o casetă **Aldin** și **Resetează**. O culoare goală păstrează culoarea temei.
4. Alegeți copia sub **Temă de sintaxă**.

Pentru a aduce o temă dintr-un alt editor, alegeți **Importă** pe **Teme de sintaxă personalizate** și dați temei un nume. Fiecare import creează o temă nouă. Importul preia:

| Fișier | Observații |
|---|---|
| `.vssettings` din Visual Studio | Culorile codului. Fundalul Plain Text decide dacă este deschisă sau închisă. Culorile setate pe automat provin din tema Visual Studio Light sau Dark. |
| `.vstheme` din Visual Studio | Numai culorile din Text Editor. Formatul nu are aldine, așa că nimic nu este aldin. |
| Temă de culori VS Code `.json` | `type`-ul ei decide dacă este deschisă sau închisă. Un tip de cod pe care tema îl lasă fără culoare primește culoarea din Light+ sau Dark+, nu culoarea textului simplu. |

O extensie VS Code (`.vsix`) nu este citită. Despachetați-o și importați fișierul `.json` din folderul ei `themes`. Nici un fișier `.tmTheme` nu este citit.

**Redenumește** și **Șterge** sunt pe aceeași pagină; Șterge cere mai întâi confirmarea. Dacă ștergeți tema în uz, editorul revine la LightPlus sau DarkPlus.

Acești pași au fost verificați într-o versiune de test 6.0.0 pe macOS prin automatizarea IDE-ului, nu manual. Fereastra **Editează culorile** în sine nu a fost deschisă.

**Instrumente > Opțiuni > Editor de text > Evidențiere** modifică culorile din jurul codului: fundalul și textul normal, selecția, numerele de linie, marcajele și rigla de coloană. Butonul său de import preia aceste culori dintr-un fișier `.vssettings` de Visual Studio și ignoră culorile codului. Importul nu a fost încercat.

Aceste setări schimbă numai culorile. Completarea, erorile și navigarea nu depind de ele.

## Dacă un fișier nu are culori {#if-a-file-has-no-colors}

Limbajul unui fișier este recunoscut după extensie, așa că verificați mai întâi acest lucru. O soluție în Mod restricționat are numai o colorare de bază; consultați [Primul dumneavoastră proiect](first-project.md#open-a-project-you-already-have).
