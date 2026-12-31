# OpenDevelop ca înlocuitor pentru ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) este decompilatorul .NET open source. OpenDevelop are motorul lui și majoritatea funcțiilor lui în IDE, așa că puteți studia o bibliotecă compilată fără alt program.

Începeți cu [Citirea unui ansamblu fără codul sursă](assemblies.md): spune cum se deschide un ansamblu, cum se citește codul lui și cum se salvează. Această pagină este despre funcțiile pe care le cunoașteți din ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Priviți codul fără a avea sursa](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Ce s-a mutat în 6.0 {#moved}

Înainte de 6.0, decompilatorul din OpenDevelop avea propriul panou **Ansambluri**. Acum:

| În ILSpy și înainte de 6.0 | Începând cu 6.0.0 |
|---|---|
| Arborele ansamblurilor | Panoul **Proiecte**. Fiecare ansamblu este un proiect doar în citire |
| Spații de nume, tipuri și membri în arbore | [Sub ansamblu](assemblies.md#find-a-type) în panoul **Proiecte** |
| Tipuri de bază și tipuri derivate în arbore | Sub fiecare tip. Și **Găsește simbolurile de bază** și **Găsește simbolurile derivate** din meniul editorului |
| **Metadata**, **Referințe** și **Resurse** | Sub ansamblu în panoul **Proiecte** |
| Meniul unui ansamblu | Meniul ansamblului în panoul **Proiecte** |
| Panourile **Căutare** și **Analizează** | Aceleași panouri |

Bara de instrumente a decompilatorului are căutarea, listele de ansambluri, limbajul, versiunea C# și **Opțiuni**. **Ferestre > Aplică aranjamentul ferestrelor > Aranjament decompilator** pune panoul **Căutare** deasupra codului și panoul **Analizează** dedesubt.

## Căutare {#search}

Alegeți butonul de căutare din bara de instrumente a decompilatorului și tastați un nume. Un prefix restrânge căutarea:

| Prefix | Găsește |
|---|---|
| `t:` | tipuri, de exemplu `t:JsonConvert` |
| `m:` | membri |
| `n:` | spații de nume |
| `a:` | ansambluri |
| `c:` | constante |
| `/.../` | nume care se potrivesc cu o expresie regulată |
| `inassembly:` și `innamespace:` | numai în acel ansamblu sau spațiu de nume |

Pentru ultimul rând nu trebuie să tastați: faceți clic dreapta în cod și alegeți **Limitează căutarea la acest ansamblu** sau **Limitează căutarea la acest spațiu de nume**. Un dublu clic pe un rezultat deschide fișierul proiectului la locul potrivit.

Căutarea acoperă ansamblurile deschise. Pentru a include bibliotecile pe care le folosește un ansamblu, faceți clic dreapta pe ansamblu și alegeți **Încarcă dependențele**.

## Citiți IL {#read-il}

Faceți clic dreapta pe un tip sau o metodă în cod și alegeți **Afișează IL**. Pentru o metodă, **Afișează IL cu C#** pune și instrucțiunile C# între instrucțiunile IL.

Și lista de limbaje din bara de instrumente a decompilatorului are **C#**, **IL** și **IL cu C#**. Ea contează pentru ce arată decompilatorul însuși; fișierele unui proiect rămân C#.

## Găsiți unde este folosit ceva {#find-where-something-is-used}

Faceți clic dreapta pe un tip sau membru în cod și alegeți **Analizează**. Panoul **Analizează** arată grupuri precum **Used By**, **Uses**, **Implements** și **Implemented By**; care dintre ele depinde de ce ați ales. Deschideți un grup pentru a-i rula căutarea. Grupul arată apoi numărul de rezultate și timpul, de exemplu **Used By (3 in 57ms)**. Un grup care nu găsește nimic rămâne gol și nu arată niciun număr.

Un dublu clic pe un rezultat deschide codul. Pentru a scoate un simbol din panou, faceți clic dreapta pe el și alegeți **Elimină**.

## Metadate și resurse {#metadata}

Deschideți ansamblul în panoul **Proiecte**. **Metadata** are antetele și tabelele fișierului, iar fiecare se deschide ca o grilă. **Referințe** spune din ce fișier a fost încărcată fiecare bibliotecă. **Resurse** are fișierele încorporate.

O resursă XAML compilată (`.baml`) se deschide ca XAML, și pe macOS și Linux. Acolo SDK-ul .NET furnizează ansamblurile de referință Microsoft pentru WPF și le poate descărca de pe NuGet prima dată. Aveți nevoie de SDK-ul .NET, dar nu de rețea: fără ansamblurile de referință, XAML-ul se deschide totuși, doar cu mai multe cuvinte decât originalul.

Pentru a salva ce arată un element, faceți clic dreapta pe el și alegeți **Save Code...**. Pentru mai multe referințe selectate, **Decompile to new tab** le arată într-un singur document.

**Save Code...** din meniul unei resurse `.baml` salvează fișierul compilat, nu XAML-ul. Salvați ansamblul ca proiect pentru a obține fișiere `.xaml`.

## Mai multe în meniul unui ansamblu {#assembly-menu}

| Element de meniu | Ce face |
|---|---|
| **Compară cu** | Compară ansamblul cu alt fișier. Pentru două ansambluri deschise, selectați-le pe amândouă și alegeți **Compară** |
| **Creează diagrama** | Scrie o diagramă a tipurilor sub formă de pagină web |
| **Generează PDB portabil** | Scrie simboluri pentru un ansamblu care nu are |
| **Selectează PDB** | Folosește PDB-ul pe care îl alegeți, iar variabilele locale primesc numele din el |
| **Setează framework-ul țintă** și **Resetează framework-ul țintă** | Spune pentru ce framework se caută referințele ansamblului |
| **Extrage toate intrările pachetului** | Scrie într-un folder fișierele dintr-un program într-un singur fișier. **Extract package entry** scrie unul |
| **Deschide în Explorer folderul care conține fișierul** și **Deschide în terminal** | Merg la folderul fișierului |
| **Reîncarcă** | Citește din nou fișierul, de exemplu după o compilare |

## Liste de ansambluri și opțiuni {#toolbar}

O listă de ansambluri este un set numit de ansambluri deschise. Alegeți una în bara de instrumente a decompilatorului, iar OpenDevelop închide ansamblurile care nu sunt în ea. **Gestionează listele de ansambluri** adaugă și elimină liste.

**Opțiuni** deschide **Instrumente > Opțiuni** la pagina **Decompilator**.

## Opțiunile decompilatorului {#options}

**Instrumente > Opțiuni > Decompilator** are versiunea C# și fiecare comutator al decompilatorului, în grupuri după versiunea C# care a adus funcția, urmate de alte grupuri. Tastați în caseta **Filtru** pentru a găsi un comutator. **Restabilește valorile implicite** pune în pagină valorile implicite ale decompilatorului, iar **OK** le stochează. După **OK**, ansamblurile deschise sunt decompilate din nou.

**Instrumente > Opțiuni > Decompilator > Afișare** are:

- **Indentare**: tabulatori sau spații, dimensiunea tabulatorului și dimensiunea indentării;
- **Opțiuni de vizualizare a decompilării**: informații din simbolurile de depanare, decalajele și octeții bruți înaintea fiecărei instrucțiuni și blob-urile decodate ale atributelor personalizate;
- **Opțiuni pentru vizualizarea arbore**: token-uri de metadate, tabele de metadate goale și spații de nume imbricate;
- **Alte opțiuni**: sortarea rezultatelor căutării după potrivire.

Numerele de linie, încadrarea cuvintelor și setările similare din ILSpy nu sunt acolo. Codul decompilat se deschide în editorul IDE-ului, care are propriile opțiuni.

## Alegeți limba interfeței {#language}

OpenDevelop își ia limba din sistem; o puteți alege și în **Instrumente > Opțiuni**. Funcțiile decompilatorului o urmează. Traducerile sunt făcute de mașină și niciun vorbitor nativ nu le-a verificat.

## Neîncercate {#not-tried}

Am încercat funcțiile pe macOS și Linux, în mare parte prin automatizarea IDE-ului. Neîncercate: butoanele pentru listele de ansambluri și tabelele de metadate pe Windows.

## Vedeți și {#see-also}

- [Citirea unui ansamblu fără codul sursă](assemblies.md)
- [Depanați cod care nu are sursă](debugging.md#decompiled-code)
