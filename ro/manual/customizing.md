# Meniuri și bare de instrumente

Puteți afișa și ascunde barele de instrumente, vă puteți crea propriile bare și puteți modifica ce se află în meniuri, pe barele de instrumente și în meniurile contextuale. Aceasta este o noutate în OpenDevelop 6.0.1. Este pentru versiunea desktop; versiunile web, Android și iPad nu o au.

## Deschideți fereastra Personalizează {#open}

Există trei moduri:

- Alegeți **Instrumente > Personalizează**.
- Faceți clic dreapta pe o bară de instrumente sau pe rândul meniurilor și alegeți **Personalizează**.
- Faceți clic pe săgeata de la capătul unei bare de instrumente a ferestrei principale, alegeți **Adaugă sau elimină butoane**, apoi **Personalizează**.

Cu tastatura, apăsați Alt pentru a merge la bara de meniuri, apoi Shift+F10 sau tasta meniului contextual. Se deschide lista barelor de instrumente.

O modificare se face imediat, așa că nu există **Anulează**. Închideți fereastra cu **Închide**.

## Afișați, ascundeți și adăugați bare de instrumente {#toolbars}

Fila **Bare de instrumente** listează barele de instrumente. Caseta de selectare a unei bare o afișează sau o ascunde.

- **Nou** creează o bară de instrumente proprie.
- **Redenumește** și **Șterge** sunt pentru barele de instrumente proprii.
- **Resetează** readuce o bară de instrumente a IDE-ului pe care ați modificat-o. Cere mai întâi confirmarea.

Barele de instrumente din panouri nu sunt în această listă și nu le puteți modifica.

## Modificați meniurile și barele de instrumente {#commands}

În fila **Comenzi**, alegeți ce modificați: **Bară de meniuri**, cu bara de meniuri sau unul dintre submeniurile ei, **Bară de instrumente**, cu o bară de instrumente, sau **Meniu contextual**, cu un meniu contextual. Lista arată ce se află în ea.

| Buton | Ce face |
|---|---|
| **Adaugă o comandă** | Pune o comandă în fața intrării selectate. Alegeți-o dintr-o categorie sau căutați-o. |
| **Șterge** | Scoate intrarea selectată. |
| **Mută în sus**, **Mută în jos** | Mută intrarea selectată. |
| **Începe un grup** | Pune o linie de separare în fața intrării selectate sau o elimină. |
| **Modificare selecție** | Schimbă numele sau aspectul intrării selectate. Consultați [mai jos](#modify). |
| **Resetează tot** | Readuce toate meniurile și barele de instrumente și șterge barele proprii. Cere mai întâi confirmarea. |

Și tasta Delete scoate intrarea selectată, iar Alt împreună cu săgeata sus sau jos o mută.

Puteți adăuga comenzile meniului principal, ale barelor de instrumente ale ferestrei principale și ale ferestrelor de instrumente. O comandă care există numai într-un meniu contextual poate fi adăugată numai în acel meniu.

Un submeniu sau o listă pe care o scoateți revine numai cu **Resetează tot**.

O comandă pe care o scoateți dintr-un meniu sau dintr-o bară de instrumente își păstrează comanda rapidă de la tastatură. Pentru a modifica comenzile rapide, alegeți **Tastatură**, care deschide **Instrumente > Opțiuni > Tastatură**. Consultați [Comenzi rapide de la tastatură](shortcuts.md).

### Meniuri contextuale {#context-menus}

Lista meniurilor contextuale le conține pe cele ale editorului de text, ale filelor documentelor, ale tipurilor de intrări din panoul **Proiecte**, ale panoului **Ieșire**, ale panoului **Lista erorilor** și ale altor panouri, cu submeniurile lor. Puteți adăuga, elimina, muta și grupa intrări ca în bara de meniuri. Meniurile contextuale ale panoului **Fire de execuție**, ale sfaturilor de instrumente ale depanatorului și ale proiectantului Windows Forms nu sunt în listă.

O altă fereastră deschisă a IDE-ului arată o modificare după o repornire sau după ce modificați din nou ceva acolo.

### Nume și aspect {#modify}

Selectați o intrare și apăsați **Modificare selecție**:

- **Nume...** dă intrării alt nume. Un `&` în nume marchează litera care este tasta ei de acces.
- **Stil implicit**, **Doar text (întotdeauna)**, **Doar text (în meniuri)** și **Imagine și text** stabilesc ce se afișează. Un meniu are numai un nume.
- **Resetează** readuce numele și aspectul.

Nu puteți schimba imaginea unei intrări.

## Butoanele unei bare de instrumente {#add-or-remove-buttons}

Pentru a modifica rapid o bară de instrumente, faceți clic pe săgeata de la capătul ei și alegeți **Adaugă sau elimină butoane**. O bifă arată ce se află pe bară. Lista rămâne deschisă, așa că puteți modifica mai multe butoane.

## Mutați o bară de instrumente {#move}

Trageți o bară de instrumente de mânerul din capătul ei stâng. O puteți pune oriunde într-un rând, și prima, sau într-un rând propriu.

## Dacă totul este ascuns {#get-back}

Faceți clic dreapta pe rândul barei de meniuri și alegeți **Personalizează**. Funcționează și când toate barele de instrumente sunt ascunse și toate meniurile sunt goale.

## Unde sunt păstrate modificările {#where}

Modificările sunt în fișierul `CommandBars.xml` din [folderul de setări](windows.md#where-layouts-are-stored). El conține numai ce diferă față de IDE-ul așa cum este, astfel încât o versiune ulterioară să poată adăuga comenzi proprii.
