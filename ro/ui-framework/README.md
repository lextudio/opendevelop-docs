# Framework de interfață

OpenAvalon aduce un model de programare WPF cunoscut pe ținte desktop, mobil și browser. OpenDevelop însuși folosește OpenAvalon pentru a rula IDE-ul bazat pe WPF pe Windows, macOS și Linux. Pachetele OpenAvalon sunt versiuni preliminare; testați aplicația pe fiecare țintă înainte de a planifica o lansare.

[Explorați OpenAvalon](/ro/openavalon/) pentru ce oferă pe fiecare platformă.

## Începeți aici {#start-here}

1. [Primul dumneavoastră program OpenAvalon](first-program.md): creați un program mic și rulați-l pe sistemul dumneavoastră.
2. [Migrarea unui program WPF sau Windows Forms](migrating.md): schimbați un proiect existent pas cu pas.
3. [OpenAvalon](openavalon.md): ce oferă, inclusiv compilarea XAML, gazdele pentru mobil și browser, accesibilitatea și imprimarea.
4. [Folosiți pachetele OpenAvalon](use-openavalon.md): adăugați sursa de pachete și activați generatorul de cod sursă XAML.

## Din ce este alcătuit {#what-it-is-made-of}

OpenAvalon rulează programe WPF și programe Windows Forms pe Windows, macOS și Linux și programe WPF pe iOS, Android și în browser, în WebAssembly. Un program poate folosi WPF, Windows Forms sau ambele. Motorul grafic de sub ele desenează cu Metal, Vulkan sau Direct3D 12, iar în browser cu WebGPU. În mod normal nu alegeți singuri părțile: `OpenAvalon.Sdk` le aduce.

OpenAvalon este întreținut de LeXtudio, ca și OpenDevelop. Codul propriu folosește [licența MIT](https://github.com/lextudio/openavalon/blob/main/LICENSE); [notele despre terți](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) listează proiectele incluse și licențele lor.

## De unde provine {#where-it-comes-from}

OpenAvalon reunește codul a trei proiecte open source de Wiesław Šoltés: LibreWPF, LibreWinForms și ProGPU. Sunt licențiate MIT și suntem recunoscători pentru ele. LeXtudio adaugă propria muncă de proiectare și patch-uri, preia munca nouă din aceste proiecte, le oferă înapoi modificările sale și publică pachete care se potrivesc între ele.

## Comparație cu WPF și Windows Forms de la Microsoft {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Sisteme | Windows | Windows, macOS și Linux |
| Stare | Produs cu suport | Previzualizare |
| Parte din SDK-ul .NET | Da | Nu, fișierul de proiect numește pachetul `OpenAvalon.Sdk` |
| Imprimare și accesibilitate | Da | Variază în funcție de distribuție și platformă; consultați [OpenAvalon](openavalon.md) |

OpenDevelop funcționează cu ambele. Pentru un proiect nou, luați în considerare să începeți cu `OpenAvalon.Sdk`, și când programul este mai întâi pentru Windows: funcționează cel mai bine cu OpenDevelop. Șabloanele de proiect sunt incluse, vizualizarea de design funcționează pe Windows, macOS și Linux, iar programul poate rula mai târziu pe celelalte sisteme. [Primul dumneavoastră program OpenAvalon](first-program.md) arată cum să începeți.

Alegeți versiunea Microsoft dacă aveți nevoie de un produs cu suport, nu de o previzualizare. Vizualizarea de design a unui proiect care o folosește este disponibilă numai pe Windows.

## Obținerea de ajutor {#getting-help}

Întrebările, ideile și rapoartele de erori sunt toate binevenite ca [probleme (issues) GitHub în OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), fie că sunt despre IDE, fie despre OpenAvalon. Includeți versiunea pachetului, sistemul de operare și arhitectura și un mic program care reproduce problema.
