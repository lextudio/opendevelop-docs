# Ferestre, panouri și aranjamente

Fereastra IDE-ului este formată din **panouri** în jurul editorului. Panoul Proiecte, panoul Proprietăți și panoul Ieșire sunt panouri. Un **aranjament** este o dispunere a lor.

Părți ale acestei pagini provin din citirea codului sursă OpenDevelop și nu au fost încercate în IDE. Acele părți o spun.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Faceți cunoștință cu OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Afișați și ascundeți un panou {#show-and-hide-a-pad}

Meniul **Vizualizare** listează panourile: Instrumente, Schiță, Erori, Listă de activități, Ieșire, Proprietăți (F4), Proiecte, Consola de gestionare a pachetelor și Vizualizare miniaturi designer WPF. Elementul **Instrumente** de sub ele are mai multe: Rezultatele căutării, Marcaje, Vizualizare definiție, Teste unitare și Interogare XPath. Elementul **Depanare** are panourile de depanare: Puncte de întrerupere, Stivă de apeluri, Consolă, Module încărcate, Variabile locale, Fire de execuție și Urmărire. **Terminal**, [C# Interactive și F# Interactive](interactive.md) sunt și ele în meniul Vizualizare.

Un panou care nu este deschis nu apare în fereastră. Alegeți elementul lui din meniul Vizualizare pentru a-l afișa. Butonul de închidere din bara de titlu a unui panou îl ascunde din nou. Un panou pe care l-ați ascuns se deschide din nou în partea lui, cum ar fi Terminalul în partea de jos. Într-o fereastră nouă, panoul Schiță este ascuns în partea stângă, iar panourile Rezultatele căutării, Marcaje și Vizualizare definiție sunt ascunse în partea de jos.

Citind codul sursă, bara de titlu a unui panou are trei butoane:

- Săgeata deschide un meniu cu comenzile Float, Detach to window, Dock, Auto hide și Hide. Verificați numele exacte pe ecran.
- Pioneza activează și dezactivează ascunderea automată. Un panou care se ascunde automat se restrânge la marginea ferestrei.
- Crucea închide panoul.

Trageți un panou în altă parte a ferestrei sau lăsați-l să plutească. Biblioteca de andocare permite acest lucru și nimic din OpenDevelop nu îl dezactivează; nu a fost încercat. Nu există o comandă care să reseteze un singur panou.

Pe macOS și Linux, puteți și să trageți un panou sau un document afară într-o fereastră flotantă, să mutați acea fereastră de singura ei filă și să o andocați din nou, inclusiv într-o altă fereastră flotantă. Cu Wayland pe Linux, un program nu poate alege unde sunt ferestrele sale. De aceea un panou flotant se deschide din nou într-un loc ales de sistem; dimensiunea, andocarea și ascunderea automată se păstrează.

Când închideți ultima filă a unui grup sau a unei ferestre, documentul folosit înainte devine activ, astfel încât comenzile din meniul **Ferestre** rămân disponibile.

## Aranjamente {#layouts}

Un aranjament este dispunerea panourilor, salvată sub un nume. Aranjamentele sunt în meniul **Ferestre** din OpenDevelop 6.0:

| Element de meniu | Ce face |
|---|---|
| **Salvează aranjamentul ferestrelor** | Salvează dispunerea actuală sub un nume pe care îl tastați. |
| **Aplică aranjamentul ferestrelor** | Un submeniu. Listează **Aranjament implicit**, **Aranjament decompilator** și **Doar documente**, apoi aranjamentele salvate de dumneavoastră. |
| **Gestionează aranjamentele ferestrelor** | Deschide o fereastră pentru aranjamentele salvate. |
| **Resetează aranjamentul ferestrelor** | Revine la dispunerea standard. |

Începând cu 6.0.1, pentru a recăpăta propriul aranjament după **Doar documente** sau după un aspect salvat, alegeți din nou aspectul bifat. Modificările făcute între timp în panouri se pierd.

Lista mai veche din bara de instrumente care spunea **Default layout** și intrarea **&lt;Edit&gt;** cu fereastra ei **Edit layouts** nu sunt în această versiune.

Acești pași au fost încercați cu o versiune de test 6.0.0 pe macOS prin automatizarea IDE-ului, care face ce fac elementele de meniu, fără ferestrele lor. Nu am deschis cu mouse-ul **Salvează aranjamentul ferestrelor**, **Gestionează aranjamentele ferestrelor** sau submeniul **Aplică aranjamentul ferestrelor**; numele din submeniu provin din lista de meniuri a automatizării:

- Cu panourile Proiecte, Proprietăți și Listă de activități deschise, am salvat aranjamentul ca `Mine`. Apoi am ascuns toate panourile. Fereastra arăta numai barele de instrumente și zona editorului. Aplicarea lui `Mine` a readus cele trei panouri acolo unde erau.
- **Doar documente** a ascuns toate panourile la fel.
- Redenumirea unui aranjament și ștergerea lui au funcționat, iar lista salvată a urmat. Aplicarea unui nume care nu există a raportat un eșec și nu a schimbat nimic.
- **Resetează aranjamentul ferestrelor** a pus filele Proiecte, Teste unitare și Instrumente înapoi în stânga, panoul Proprietăți în dreapta și a păstrat Lista de activități în partea de jos, ca în Aranjamentul implicit. Panoul deschis Listă de activități a rămas deschis.

Mai multe din aceeași versiune:

- Un aranjament salvat de mine era încă listat după ce am închis IDE-ul și l-am pornit din nou cu același folder de setări, iar aplicarea lui a raportat succes.
- Trecerea la **Aranjament decompilator** a pus filele Proiecte, Casetă de instrumente și Teste unitare în stânga, panoul Căutare deasupra editorului, filele Proprietăți și Chat în dreapta și panourile Analizează, Lista erorilor, Ieșire și Listă de activități în partea de jos.
- Am depanat un mic program de consolă până la un punct de întrerupere. În timpul sesiunii, aranjamentul activ se numea Debug, iar după ce am oprit sesiunea era din nou Default.

Ce nu am încercat: deschiderea cu mouse-ul a **Salvează aranjamentul ferestrelor** și **Gestionează aranjamentele ferestrelor**. Când am rulat acele comenzi din automatizarea IDE-ului, nu a apărut nicio fereastră, așa că nu am putut vedea cum arată. Meniurile însele sunt ferestre pop-up pe care instrumentul meu de test nu poate face clic.

## Ecran complet {#full-screen}

**Vizualizare > Ecran complet** face ca fereastra să acopere tot ecranul principal, fără chenar. Alegeți-l din nou pentru a ieși. Nu are comandă rapidă. Aceasta provine din codul sursă; cum arată pe macOS nu a fost verificat.

## Unde sunt stocate aranjamentele {#where-layouts-are-stored}

Aranjamentele salvate sunt fișiere în folderul `layouts/saved` din folderul de setări. Un fișier, `Index.xml`, le listează, iar fiecare aranjament este un fișier cu un nume generat, cum ar fi `27bb7569974c484eadfeae97ace0019a.xml`. Dispunerea integrată este `layouts/Default.xml`.

| Sistem | Folder de setări |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

M-am uitat la fișiere numai în folderul de setări al unei rulări de test pe macOS; folderele Windows și Linux provin din codul sursă. Opțiunea de pornire `-configdir:<folder>` mută întregul folder de setări.
