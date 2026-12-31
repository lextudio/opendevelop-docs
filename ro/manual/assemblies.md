# Citirea unui ansamblu fără codul sursă {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop arată un program sau o bibliotecă .NET compilată sub formă de cod C#. Folosiți-l pentru a vedea cum funcționează o bibliotecă pe care o folosiți sau pentru a vă uita într-un program pe care l-ați compilat. Decompilatorul este motorul [ILSpy](https://github.com/icsharpcode/ILSpy).

Un ansamblu se deschide ca proiect doar în citire în panoul **Proiecte**. Panoul **Ansambluri** din versiunile anterioare a dispărut. Pentru mai multe funcții ale decompilatorului, cum ar fi **Analizează**, tabelele de metadate și compararea, consultați [OpenDevelop ca înlocuitor pentru ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Priviți codul fără a avea sursa](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Deschideți un ansamblu {#open-an-assembly}

1. Alegeți **Fișier > Deschide > Ansamblu**.
2. Selectați unul sau mai multe fișiere `.dll` sau `.exe`, un pachet NuGet (`.nupkg`) sau un program publicat ca un singur fișier.

Nu aveți nevoie de o soluție pentru aceasta. Dacă una este deschisă, ansamblul apare lângă proiectele ei.

Un pachet poate conține aceeași bibliotecă pentru mai multe versiuni de .NET. OpenDevelop întreabă atunci ce **Assemblies to open**, iar cea pentru cel mai nou .NET este deja selectată. Dacă deschideți două dintre ele, ambele au același nume în panoul **Proiecte**; primele linii ale fiecărui fișier spun din care provine.

### Alte căi de intrare {#other-ways-in}

- **Fișier > Deschide > Deschide din proces în execuție** listează programele .NET care rulează sub contul dumneavoastră. Selectați unul pentru a-i vedea ansamblurile, apoi adăugați-le pe cele dorite sau alegeți **Adaugă ansamblul de intrare**.
- **Fișier > Deschide > Deschide ansamblu din GAC** există numai pe Windows.
- **Mergi la definiție** pe un tip sau membru al unei biblioteci îi deschide codul când nu există sursă.
- În timp ce depanați, deschideți un cadru care nu are sursă. Consultați [Depanați cod care nu are sursă](debugging.md#decompiled-code).

Ansamblurile pe care le-ați deschis dumneavoastră se deschid din nou la următoarea pornire. Cele pe care OpenDevelop le-a deschis pentru o definiție nu. Pentru a închide unul, faceți clic dreapta pe el în panoul **Proiecte** și alegeți **Închide**.

## Găsiți un tip sau un membru {#find-a-type}

Extindeți ansamblul în panoul **Proiecte** pentru a-i vedea spațiile de nume. Extindeți un spațiu de nume pentru a-i vedea tipurile și un tip pentru a-i vedea membrii. Un tip are și **Base Types** și, dacă alte tipuri pot deriva din el, **Derived Types**.

- Faceți un clic pe un tip sau membru pentru a vedea ce fișier îi conține codul. Folderul **Sursă** se deschide, iar un chenar marchează fișierul. Ceea ce ați apăsat rămâne selectat și nu se deschide niciun fișier.
- Faceți dublu clic pe un tip sau membru pentru a-i deschide codul la linia potrivită.
- Faceți clic dreapta pe el și alegeți **Afișează în codul sursă** pentru a merge la fișier în panou. Același meniu are **Analizează**, **Decompile to new tab** și **Save Code...**.

Folderul **Sursă** are toate fișierele C# ale ansamblului, câte unul pentru fiecare tip, și este închis la început. Și fișierul pe care îl aveți în editor este marcat acolo.

<a id="the-toolbar"></a>

## Citiți codul {#read-the-code}

Deschideți un tip sau un fișier din **Sursă**. Fila lui are un lacăt și **[decompilat]** după nume. Puteți citi și copia codul, dar nu îl puteți modifica.

Primele linii spun de unde provine codul: ansamblul și versiunea lui, fișierul sau pachetul și versiunile motorului decompilatorului și ale OpenDevelop. Când ansamblul are un PDB, variabilele locale păstrează numele din sursa lui.

- **Mergi la definiție** și **Găsește referințele** funcționează ca în propriul cod. **Găsește referințele** trece și între codul dumneavoastră și un ansamblu deschis, în ambele direcții.
- **Găsește simbolurile de bază** și **Găsește simbolurile derivate** listează tipurile de deasupra și de dedesubtul unui tip.
- **Caută în documentația Microsoft** deschide în browserul web documentația unui tip sau membru .NET.
- **Afișează IL** deschide [IL-ul](ilspy.md#read-il) unui tip sau al unei metode.

Aceste elemente se află în meniul pe care îl deschide un clic dreapta pe un nume. Prima dată, meniului îi pot lipsi **Mergi la definiție**, **Găsește referințele** și cele două de după ele, deoarece OpenDevelop încă caută numele. Deschideți meniul din nou.

## Salvați-l ca proiect {#save-as-a-project}

Faceți clic dreapta pe ansamblu în panoul **Proiecte** și alegeți **Salvează ca proiect C#**, apoi selectați un folder. OpenDevelop creează în el un folder cu numele ansamblului. Dacă acel folder există și nu este gol, nu se salvează nimic. Pentru a salva mai multe ansambluri împreună, selectați-le și alegeți **Salvează ca soluție**.

Un mesaj spune câte părți nu au putut fi decompilate. Se salvează și resursele, iar XAML-ul compilat redevine fișiere `.xaml`.

Codul salvat este un punct de plecare și poate să nu se compileze fără modificări. Proiectul unei biblioteci .NET Standard poate face referire la fișiere ale runtime-ului .NET de pe calculator. Dacă nu se compilează, înlocuiți aceste referințe cu pachetele NuGet pe care le folosește biblioteca.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Opțiuni {#options}

**Instrumente > Opțiuni > Decompilator** setează versiunea C# și stilul codului. După **OK**, ansamblurile deschise sunt decompilate din nou. Consultați [opțiunile decompilatorului](ilspy.md#options).

Debifați **Decompilează codul fără simboluri la depanare** dacă nu doriți cod decompilat în timpul unei sesiuni de depanare.

## Încercate și neîncercate {#tried-and-not-tried}

Am încercat acești pași pe macOS și Linux cu Newtonsoft.Json, Serilog, bibliotecile .NET și programe proprii, în mare parte prin automatizarea IDE-ului. Pe Windows, dezvoltatorii au încercat deschiderea din GAC și dintr-un proces în execuție.

Am încercat tipurile și membrii în panoul **Proiecte** cu Newtonsoft.Json într-o versiune de test 6.0.0 pe macOS, prin automatizare, nu cu un mouse real.
