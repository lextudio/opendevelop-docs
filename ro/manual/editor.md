# Editarea codului

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Citiți și îmbunătățiți codul](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Completarea {#completion}

În fișierele C# și Visual Basic și în alte limbaje cu suport de limbaj, o listă de sugestii se deschide în timp ce tastați. Continuați să tastați pentru a o restrânge, folosiți tastele săgeți pentru a vă deplasa și apăsați Tab sau Enter pentru a insera intrarea selectată.

![Lista de sugestii după tastarea plants. într-un fișier C#](../../manual/images/completion.png)

- Ctrl+Space deschide lista la cerere.
- Ctrl+Shift+Space arată parametrii metodei pe care o apelați.

**Instrumente > Opțiuni > Editor de text > Completarea codului** decide când se deschide lista și ce taste inserează o intrare.

Lista vă spune și mai multe, ca în imagine:

- Lângă un nume vedeți parametrii lui, iar la capătul rândului tipul sau spațiul de nume. Literele pe care le-ați tastat sunt aldine, iar un membru depreciat este tăiat cu o linie.
- Butoanele de sub listă arată numai anumite tipuri de intrări, cum ar fi metode sau tipuri. Indicați un buton pentru a-i vedea tipul.
- **Neimportate** arată sau ascunde intrările al căror spațiu de nume fișierul dumneavoastră nu îl folosește încă. OpenDevelop ține minte această alegere.
- O tastă precum `.` sau `(` inserează intrarea numai acolo unde limbajul permite. Unde tastați un nume nou, cum ar fi parametrul unei expresii lambda, numai Tab și Enter inserează.
- În limbajele cu server de limbaj, Tab poate înlocui întregul cuvânt de la cursor, dacă serverul acceptă acest lucru.

Cât vedeți depinde de limbaj. Imaginea este de pe Windows. Nu am încercat încă butoanele și tastele.

## Indicii în timp ce citiți {#hints-while-you-read}

Editorul arată mai mult din ce știe limbajul. Funcționează în C# și în orice limbaj al cărui server de limbaj oferă acest lucru.

![Cod C# cu indicii inline, un simbol evidențiat și marcaje de pliere în margine](../../manual/images/editor-language.png)

- **Indiciile inline** sunt mici texte gri în linie. Numesc parametrul la care ajunge o valoare (`scale:`, `label:`) și tipul pe care îl reprezintă `var` (`: double`). Sunt în imaginea de mai sus.
- **Aparițiile evidențiate**: puneți cursorul pe un simbol, iar celelalte utilizări ale lui din fișier primesc un fundal.
- **Ajutorul pentru parametri** se deschide când tastați o virgulă într-un apel, iar parametrul la care sunteți este aldin. Notele de lansare spun că se deschide și la `(` și cu Ctrl+Shift+Space și că listează supraîncărcările unei metode.

  ![Ajutor pentru parametrii metodei Square.Area, cu al doilea parametru aldin](../../manual/images/parameter-help.png)

- **Plierea** urmează structura codului, consultați [Pliere](#folding).

Indiciile inline pot fi dezactivate în **Instrumente > Opțiuni > Editor de text > Marcaje și rigle**, cu **Afișează indiciile inline pentru parametri și tipuri**. **Evidențiază simbolurile** de pe aceeași pagină dezactivează aparițiile.

## Becul {#light-bulb}

Când OpenDevelop poate repara sau îmbunătăți codul de la cursor, arată un bec. Faceți clic pe el pentru a vedea sugestiile. Provin de la Roslyn și de la analizoarele proiectului.

## Deplasarea prin cod {#moving-around}

| Mergeți la | Comandă | Tastă rapidă |
|---|---|---|
| O linie, un tip sau un fișier | **Căutare > Mergi la** | Ctrl+G |
| Definiția unui simbol | **Căutare > Mergi la definiție** | F12 sau Ctrl+clic |
| Implementarea unui membru de interfață | **Căutare > Mergi la implementare** | Ctrl+F12 |
| Tipul unei variabile sau al unui membru | **Căutare > Mergi la definiția tipului** | |
| Toate utilizările unui simbol | **Căutare > Găsește referințele** | Shift+F12 |
| Locurile care apelează o metodă | **Căutare > Găsește apelanții** | |
| Metodele pe care le apelează o metodă | **Căutare > Găsește funcțiile apelate** | |
| Tipurile derivate și suprascrierile | **Căutare > Găsește simbolurile derivate** | F6 |
| Tipurile și membrii de bază | **Căutare > Găsește simbolurile de bază** | Alt+Home |
| Acolada pereche | **Căutare > Mergi la paranteza pereche** | Ctrl+] |
| Fila următoare | **Ferestre > Următoarea fereastră** | Ctrl+Tab |

**Căutare > Mergi la** (Ctrl+G) listează și simbolurile soluției, cum ar fi tipurile și metodele, la scurt timp după ce tastați. Apelanții și metodele apelate sunt arătate în panoul **Rezultatele căutării**. Mergi la implementare și Mergi la definiția tipului sar la loc. Ce fac când există mai multe locuri nu a fost încercat.

Într-o soluție mare, **Găsește referințele** poate dura un minut sau mai mult. Bara de stare arată că rulează, iar butonul **Anulează** de acolo o încheie.

### Cât de des este folosit ceva {#openlens}

În C# și Visual Basic, o linie deasupra fiecărui tip și membru spune cât de des este folosit, de exemplu „3 referințe”. Aceasta este OpenLens. Faceți clic pe ea pentru lista locurilor. O numărătoare se oprește la „99+ referințe”, ca în Visual Studio. Lista le are în continuare pe toate, dar într-o soluție mare deschiderea ei poate dura un minut sau mai mult; bara de stare arată că rulează căutarea.

Un marcaj însemnează o linie la care vreți să reveniți. Ctrl+K, Ctrl+K pune sau elimină unul, iar Ctrl+K, Ctrl+N și Ctrl+K, Ctrl+P merg la următorul și la cel anterior. Panoul **Marcaje** le listează pe toate.

## Glisare și fixare {#drag-and-drop}

Puteți folosi mouse-ul între OpenDevelop și alte programe:

- Lăsați un fișier pe editor pentru a-l deschide.
- Trageți text selectat în alt program sau text din alt program în editor. Escape anulează glisarea.

Aceasta a fost încercată pe Windows, la fel ca și copierea textului în Notepad și înapoi. Nu am încercat pe macOS și Linux.

## Inserare și suprascriere {#insert-and-overwrite}

Bara de stare arată **INS** când tastarea inserează text și **OVR** când suprascrie textul de după cursor. Tasta Insert comută între cele două, ca în Visual Studio. Tastaturile Mac nu au tasta Insert. Nu am încercat încă acest lucru.

## Găsire și înlocuire {#find-and-replace}

**Căutare > Caută** (Ctrl+Shift+F) și **Căutare > Înlocuiește** (Ctrl+H) caută în selecție, în documentul curent, în toate documentele deschise, în proiect sau în soluție. Acceptă text simplu, metacaractere și expresii regulate. **Găsește tot** listează fiecare potrivire în panoul **Rezultatele căutării**. F3 merge la potrivirea următoare.

## Redenumire {#rename}

Puneți cursorul pe un simbol și alegeți **Căutare > Redenumește** sau apăsați Ctrl+R, Ctrl+R. Aceasta modifică simbolul peste tot în soluție, spre deosebire de găsire și înlocuire, care compară numai text.

Începând cu OpenDevelop 6.0.2, scrieți noul nume într-o casetă suprapusă peste cel vechi, în editor. Sub casetă sunt opțiunile **Redenumește supraîncărcările** (afișată pentru membri, cum ar fi metodele), **Include comentariile** și **Include șirurile de caractere**; la început sunt dezactivate. Apăsați Enter pentru a redenumi. Apăsați Escape sau faceți clic în altă parte pentru a anula. Dacă un nume nu poate fi folosit, caseta devine roșie, arată motivul și rămâne deschisă. Versiunile anterioare cer noul nume într-o casetă de dialog. Un nume din .NET sau dintr-un pachet, cum ar fi `Console`, nu poate fi redenumit, iar bara de stare anunță acest lucru.

## Formatare {#formatting}

Meniul **Editare > Format** indentează, reformatează și comentează codul, schimbă literele mari și mici, sortează liniile și convertește între tabulatori și spații. Meniul contextual al editorului are și el comenzi pentru comentarea, indentarea și reformatarea codului.

**Reformatează** (Ctrl+K, Ctrl+D) funcționează și în fișierele de proiect și în alte fișiere XML. Formatează selecția sau întregul fișier dacă nu este selectat nimic. Modifică numai spațiile albe dintre marcaje. Un fișier care nu este XML bine format rămâne așa cum este, iar panoul Erori spune de ce. Am încercat cazul întregului fișier din meniul contextual într-un fișier `.xml`, pe macOS cu Apple silicon, dar nu o selecție, un fișier de proiect sau comanda rapidă.

Editorul poate face acest lucru la salvare. În **Instrumente > Opțiuni > Editor de text > Comportament**, la **Salvare**, alegeți **Formatează documentul la „Salvează” și „Salvează tot”**. Opțiunea de alături elimină și sortează directivele `using` la salvare. Ambele sunt dezactivate la început. Am încercat formatarea cu **Fișier > Salvează** pe un fișier C#; nu am încercat opțiunea `using`.

### EditorConfig {#editorconfig}

Dacă folderul unui fișier, sau unul de deasupra lui, are un fișier `.editorconfig`, editorul preia din el aceste setări:

- stilul de indentare, dimensiunea indentării și lățimea tabulatorului;
- `insert_final_newline` și `trim_trailing_whitespace`, la salvare.

O setare din fișier are prioritate față de aceeași setare din **Instrumente > Opțiuni**. După ce modificați un fișier `.editorconfig`, alegeți **Editare > Format > EditorConfig: Reîncarcă**. **Editare > Format > EditorConfig: Afișează setările efective** arată ce se aplică fișierului deschis.

## Fișiere mari {#large-files}

Un fișier de peste 3.000.000 de caractere se deschide cu un aviz **Fișier mare**. Conform avizului, colorarea sintaxei, căutarea, editarea și completarea cu Ctrl+Space funcționează în continuare, în timp ce colorarea semantică, diagnosticele în timp real, OpenLens, indiciile inline, plierea și completarea în timp ce tastați sunt dezactivate pentru acel fișier. Am verificat numai că avizul apare și că fișierul are colorarea sintaxei.

## Soluții mari {#large-solutions}

După ce deschideți o soluție cu multe proiecte, erorile și numărul de referințe apar abia după un timp, mai ales pe un calculator lent. Completarea nu le așteaptă: OpenDevelop oprește numărarea cât timp alcătuiește lista. Dezvoltatorii au încercat acest lucru cu soluția OpenDevelop însuși pe Ubuntu, pe un calculator cu patru procesoare: lista de completare a apărut după una-două secunde, în timp ce numărarea continua, iar erorile au apărut și au dispărut în 20 de secunde.

## Tastarea în chineză, japoneză sau coreeană {#typing-chinese-japanese-or-korean}

Textul pe care îl compuneți cu o metodă de introducere pe macOS sau Linux este subliniat până îl acceptați. O singură comandă **Anulează** elimină apoi întregul text. Nu am încercat acest lucru.

## Fișiere nesalvate {#unsaved-files}

OpenDevelop întreabă despre fiecare fișier modificat când îl închideți, și despre unul care nu aparține niciunei soluții deschise. Am încercat acest lucru cu două fișiere text, prin automatizarea IDE-ului pe macOS: anularea a păstrat IDE-ul deschis, iar salvarea a scris ambele fișiere.

OpenDevelop copiază, de asemenea, textul nesalvat la fiecare câteva secunde. După o cădere a programului sau o pană de curent, la următoarea pornire se oferă restaurarea lui. Începând cu OpenDevelop 6.0.2, **Restaurează** redeschide și soluția sau folderul, apoi pune textul în fișierele acestuia.

## Pliere {#folding}

Faceți clic pe marcajul din stânga unui bloc pentru a-l restrânge. Ctrl+M, Ctrl+M face același lucru pentru blocul de la cursor, iar Ctrl+M, Ctrl+L pentru toate blocurile. **Editare > Pliere > Arată doar definițiile** restrânge corpurile metodelor.

## Șabloane de cod {#code-templates}

Un șablon de cod este un cuvânt scurt care ține locul unei bucăți de cod. Tastați cuvântul și apăsați Tab pentru a insera codul. Puteți modifica șabloanele și adăuga altele proprii în **Instrumente > Opțiuni > Programare > Șabloane de cod**.

## Opțiuni de afișare {#display-options}

**Instrumente > Opțiuni > Editor de text** are paginile pentru editor:

- **General**: numerele de linie, minimap, încadrarea cuvintelor, plierea și numărul de referințe de deasupra tipurilor și membrilor. Minimap-ul arată întregul fișier în marginea din dreapta, între text și bara de derulare verticală. Este dezactivat implicit.
- **Marcaje și rigle**: spații, tabulatori, linia curentă, o riglă de coloană, simboluri evidențiate și indicii inline.
- **Comportament**: tabulatori, indentare și rotița mouse-ului.

Pentru fonturi și culori, consultați [Fonturi, culori și teme](appearance.md).

## Ce s-a încercat {#what-was-tried}

Într-o versiune de test 6.0.0 pe macOS cu Apple silicon, prin automatizarea IDE-ului. Verificările sunt în `tests/check-features.py`.

Într-un proiect de consolă C#:

- cele trei indicii inline din imaginea de mai sus, utilizările evidențiate ale lui `area` și plierea celor două clase și a lui `Main`;
- ajutorul pentru parametri după tastarea unei virgule (`double Square.Area(int scale, string label)`, cu `string label` ca parametru activ) și după tastarea lui `(` într-un apel al unei metode cu două supraîncărcări, care le-a listat pe amândouă;
- simbolul `Square` în **Mergi la**;
- **Mergi la implementare** de la `IShape.Area` la `Square.Area`, **Mergi la definiția tipului** de la o variabilă la clasa ei și **Găsește apelanții** (un loc găsit);
- **Găsește funcțiile apelate** pe `Main`: două locuri găsite, `Calc.Add` și constructorul `Calc`; `Console.WriteLine` nu a fost listată;
- minimap-ul era dezactivat la început și a apărut după ce l-am activat.

Într-un proiect de consolă Visual Basic: completarea după `name.` a listat 122 de intrări, inclusiv `Chars`; informația la trecerea cu mouse-ul peste `name` a spus `(local variable) name As String`; becul a oferit 7 acțiuni pe o linie, cum ar fi **Extract method**; iar eroarea de compilare `'Len' is not a member of 'String'` era marcată și în editor. În Visual Basic nu au apărut indicii inline și nici utilizări evidențiate.

Cu serverul de limbaj HTML (`vscode-langservers-extracted`, consultați [HTML IntelliSense](html-intellisense.md)): linkurile `other.html` și `x.png` au fost găsite, plierea a funcționat, ambele etichete ale unui element au fost evidențiate, informația la trecerea cu mouse-ul peste `div` a descris elementul, **Format Document** a indentat cu tabulatori, iar lista de completare s-a deschis după tastarea lui `<`. Serverul nu a oferit remedieri rapide: IDE-ul a răspuns că nu gestionează acțiunile de cod.

Neîncercate: Ctrl+Shift+Space, dezactivarea indiciilor inline și a evidențierilor, alte servere de limbaj, Windows și Linux. Automatizarea nu are cum să apese acea comandă rapidă sau să schimbe acele opțiuni, iar eu nu am parcurs ferestrele manual. Becul nu are chenar.
