---
description: Folosiți gratuit IDE-ul OpenDevelop în Chrome sau Edge fără să îl instalați. Ce funcționează, ce nu, unde păstrează browserul fișierele și cum să nu le pierdeți.
---

# OpenDevelop în browser

Versiunea web este IDE-ul într-o pagină web: [ide.opendevelop.net](https://ide.opendevelop.net/). Nu trebuie instalat nimic, nici măcar .NET. Editorul, compilatorul și programele rulează în browser, pe calculatorul dumneavoastră. [Creați un proiect nou](#make-a-project) oricând doriți să încercați o idee. Puteți și [să deschideți un depozit GitHub](#open-a-repository) după adresa lui.

::: warning Aceasta este o previzualizare
Este o compilare de dezvoltare. Poate fi mai nouă decât ultima lansare și nu este la fel de stabilă ca versiunea desktop. Păstrați proiectele importante într-[un folder de pe calculator](#where-your-files-are) sau trimiteți-le prin push la GitHub. Pentru lucrul zilnic, [instalați OpenDevelop](installation.md).
:::

## Când folosiți versiunea desktop {#desktop-version}

Versiunea web este bună pentru a încerca oricând o idee într-un proiect nou, pentru a explora un depozit și pentru programe mici. [Instalați versiunea desktop](installation.md) când doriți să:

- rulați programe ASP.NET Core sau teste unitare
- modificați codul în timp ce programul rulează, cu Hot Reload
- publicați un program
- lucrați cu agenți de programare în panoul **Chat** sau instalați suplimente
- folosiți un server Git diferit de GitHub

[Acest tabel](../features/mobile-and-web.md#at-a-glance) compară toate versiunile, iar [lista de mai jos](#what-does-not-work) are detaliile.

## Open source, fără server ascuns {#open-source}

- **Oricine poate obține codul.** OpenDevelop este open source sub licența MIT, inclusiv versiunea web: iată [codul ei sursă](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) și iată [site-ul finit](https://github.com/lextudio/opendevelop-web). Îl puteți citi, compila, modifica și [pune pe propriul server](web-server.md). Istoricul depozitului site-ului numește commit-ul OpenDevelop din care a fost compilată fiecare actualizare.
- **Toată munca la un program, într-o singură pagină.** Creați sau clonați un proiect, editați-l, proiectați-i ferestrele, compilați-l, rulați-l și depanați-l și trimiteți modificările prin push. [Tabelul de mai jos](#project-types) spune ce funcționează pentru fiecare proiect.
- **Totul rulează în sandbox-ul browserului.** IDE-ul, compilatoarele și programele sunt WebAssembly în Chrome sau Edge. Nu avem niciun cont al nostru.
- **Serverul face două lucruri.** Trimite fișierele site-ului. Iar când folosiți Git cu GitHub, transmite cererile Git, deoarece GitHub nu răspunde paginilor altor site-uri. Ce clonați sau trimiteți prin push trece atunci prin el, dar nu are cod care să stocheze ceva. [Pagina de confidențialitate](../privacy.md#opendevelop-in-the-browser) spune ce poate înregistra Cloudflare. Puteți citi și [programul lui](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Nu trebuie să ne credeți pe cuvânt. Deschideți instrumentele pentru dezvoltatori ale browserului și uitați-vă la fila **Network**. Pe lângă site-ul însuși, IDE-ul contactează nuget.org și sursele de pachete adăugate de dumneavoastră, când căutați sau restaurați pachete. Cererile Git merg la site, la adrese care încep cu `/github/`. Un program pe care îl rulați poate contacta el însuși alte servere. Consultați [pagina de confidențialitate](../privacy.md#opendevelop-in-the-browser).

## Ce vă trebuie {#what-you-need}

- Un Chrome sau Edge actual pe un calculator, cu accelerarea grafică activată. Firefox, Safari și telefoanele nu funcționează.
- Un ecran de 1440 × 900 sau mai mare. Pentru designere, 1920 × 1080 este mai bine. Acestea sunt dimensiunile după scalarea sistemului: un ecran de 2880 × 1800 la 200 % contează ca 1440 × 900. Pagina nu pornește pe un ecran a cărui latură scurtă este sub 500.
- O conexiune bună pentru prima vizită: aproximativ 90 MB înainte să apară fereastra și încă aproximativ 130 MB când deschideți primul proiect, pentru SDK-ul .NET, compilare și serviciul C#. Aceste numere sunt calculate din fișierele site-ului. Browserul păstrează fișierele, așa că vizitele ulterioare pornesc mai repede.

Pe un ecran mai mic, faceți loc designerului: activați [ascunderea automată](windows.md) pentru panouri precum **Ieșire** și **Modificări Git** sau închideți-le.

Dacă browserul sau ecranul nu poate rula OpenDevelop, pagina spune ce lipsește înainte de începerea descărcării mari și oferă un link către versiunea desktop.

## Încercați o idee într-un proiect nou {#make-a-project}

Când doriți să încercați ceva, creați un proiect nou. Nu are nevoie de conectare, de instalare sau de un folder de pe calculator. Alegeți șablonul potrivit:

| De încercat | Șablon |
|---|---|
| O bucată de cod, un algoritm sau un pachet NuGet | **Console App** |
| O fereastră cu XAML | **OpenAvalon WPF Application** |
| Un formular cu controale | **OpenAvalon Windows Forms App** |
| Cod partajat de mai multe programe | **Class Library** |

Fiecare există pentru C#, Visual Basic și F#. [Acest tabel](#project-types) spune ce funcționează pentru care.

Pentru un program de consolă, aceștia sunt pașii. Diferă de [cei ai versiunii desktop](first-project.md).

1. Alegeți **Fișier > Nou > Soluție**, selectați **Console App** și alegeți **Înainte**. Dacă lista este scurtă, conține numai șabloanele folosite anterior: alegeți **Toate tipurile de proiecte**.
2. Introduceți numele `HelloWorld`. Păstrați locația `/home/OpenDevelop Projects`, care este în browser, sau introduceți un folder de pe calculator sub `/folders`: vedeți [mai jos](#open-a-folder-of-your-computer).
3. Lăsați selectat **Creează director pentru soluție** și alegeți **Creează**. Un proiect aflat direct în `/home` sau `/folders` nu se compilează.
4. La primul proiect, pagina descarcă SDK-ul .NET și spune **Loading the .NET SDK…**. Așteptați până când proiectul este în panoul **Proiecte**. Apoi se deschide fișierul lui sursă principal.
5. Apăsați Ctrl+F5. Programul este compilat și rulează în panoul **Terminal**, deoarece nu există fereastră de consolă.
6. Apăsați F5 pentru a-l depana. Depanatorul este unul făcut pentru browser și [poate mai puțin](#what-does-not-work) decât cel al versiunii desktop.

Chrome și Edge păstrează unele comenzi rapide pentru ele, cum ar fi Ctrl+N, Ctrl+T și Ctrl+W. Folosiți meniurile pentru acele comenzi.

Un proiect WPF sau Windows Forms pornește la fel. Fereastra sau formularul lui se deschide în designer, cu excepția unui formular în F#, iar [programul rulează într-o filă proprie](#run-a-wpf-program).

Pentru a încerca un pachet, alegeți **Proiect > Gestionează pachetele**. Pentru a păstra proiectul, [copiați-l pe disc sau trimiteți-l prin push](#where-your-files-are).

### Dacă învățați C# {#learn-csharp}

Puteți scrie și rula primul program fără să pregătiți un calculator pentru el. Nu vă trebuie Visual Studio, Visual Studio Code, SDK-ul .NET sau un cont: deschideți pagina, creați o **Console App** și apăsați Ctrl+F5. Completarea, marcajele de eroare și un depanator cu puncte de întrerupere sunt acolo de la început. Acest lucru ajută și pe un calculator unde nu aveți voie să instalați programe, dacă are Chrome sau Edge.

Și Visual Studio Code are o versiune web, dar este făcută pentru citire și editare. [Documentația](https://code.visualstudio.com/docs/setup/vscode-web) lui spune că terminalul și depanatorul nu sunt disponibile acolo și recomandă aplicația desktop, GitHub Codespaces sau un tunel către alt calculator pentru rularea codului. OpenDevelop compilează, rulează și depanează programul în pagina însăși, fără niciun calculator în spate.

Înainte de a începe, rețineți: prima vizită înseamnă [o descărcare mare](#what-you-need), iar programele sunt numai în acest browser până când [le salvați în altă parte](#where-your-files-are).

## Încercați un exemplu {#try-a-sample}

1. Alegeți **Fișier > Deschide > Proiect/soluție**. Fereastra pornește în folderul `samples`.
2. Deschideți `Menu` și selectați `Menu.csproj`. OpenDevelop întreabă dacă aveți încredere în folder; alegeți **Acordă încredere folderului**.
3. Apăsați Ctrl+F5. Programul este compilat și rulează în panoul **Terminal**, unde vă cere numele.
4. Pentru a-l depana, setați un punct de întrerupere în `Program.cs` și apăsați F5. Consultați [Depanarea](debugging.md).

Celelalte exemple sunt `FSharp`, `VisualBasic` și `Mouse`.

## Deschideți un depozit GitHub {#open-a-repository}

### Din IDE {#from-the-ide}

1. Alegeți **Fișier > Deschide depozit GitHub** sau butonul de pe Pagina de start.
2. [Conectați-vă](#github-sign-in). Fereastra listează apoi depozitele dumneavoastră.
3. Selectați unul sau introduceți `owner/name` ori o adresă de pe github.com în **Depozit**. Puteți alege alt branch.
4. Alegeți **Clonează**. OpenDevelop clonează depozitul cu submodulele lui și îl deschide.

### Printr-o adresă {#by-an-address}

Puneți proprietarul și numele depozitului după `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Deschideți acea adresă în Chrome sau Edge. În timp ce IDE-ul se încarcă, pagina vă cere să vă conectați la GitHub. Alegeți **Conectare** și permiteți aplicația **OpenDevelop Web** în fereastra care se deschide. Consultați [Conectarea la GitHub](#github-sign-in).
2. Depozitul este clonat cu submodulele lui, iar pagina arată progresul. **Anulează** îl oprește.
3. OpenDevelop întreabă dacă aveți încredere în folder. Apoi deschide soluția. Dacă nu există niciuna, deschide un proiect sau README-ul.

Clona este în `/home/repos/<owner>/<repository>`, în browser. Dacă deschideți din nou aceeași adresă, OpenDevelop deschide acea clonă cu modificările dumneavoastră și nu o descarcă din nou. Pentru a obține commit-uri noi, folosiți `git pull`.

### Legați la propriul depozit {#link-to-your-repository}

Cu o astfel de adresă în README, alții pot deschide proiectul fără să instaleze nimic. Copiați această linie și puneți proprietarul și numele depozitului dumneavoastră:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Vizitatorii au nevoie de Chrome sau Edge pe un calculator și trebuie să se conecteze la GitHub, și pentru un depozit public. Spuneți acest lucru lângă link.
- Deschideți mai întâi dumneavoastră linkul și compilați proiectul acolo. [Nu orice proiect funcționează](#project-types).

## Folosiți Git {#git}

[Modificări Git și Git Workbench](git.md) funcționează ca în versiunea desktop: adăugați în stage, faceți commit, comparați fișiere și priviți istoricul acolo. Puteți tasta și comenzi `git` în panoul **Terminal**. Este [Git însuși](https://github.com/lextudio/web-git), versiunea 2.98, în pagină. Înainte de primul commit, spuneți-i lui Git cine sunteți și folosiți numele și adresa pe care să le arate commit-urile:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Apoi, în folderul depozitului:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Funcționează și branch-urile, `merge`, `rebase`, `stash`, `tag`, `submodule` și clonele cu `--depth`. Ce are nevoie de alt program nu funcționează: hook-urile, SSH, Git LFS, un pager și un editor. Așadar, dați mesajul unui commit cu `-m`.

Când atât dumneavoastră, cât și altcineva ați făcut commit-uri, `git pull` întreabă cum să le unească. Folosiți `git pull --rebase` sau `git pull --no-rebase`.

Pentru a folosi Git într-un proiect nou, tastați `git init` în folderul lui. Proiectele noi nu au `.gitignore`, așa că faceți unul cu liniile `bin/`, `obj/` și `.od/` înaintea primului `git add .`.

- Funcționează numai depozitele de pe github.com, prin HTTPS. O adresă SSH de GitHub este folosită ca una pentru HTTPS.
- Nu există Git într-[un folder de pe calculator](#open-a-folder-of-your-computer), deoarece `.git`-ul lui rămâne în afara paginii. Folosiți acolo Git-ul calculatorului.
- Întregul depozit trebuie să încapă în memoria browserului, iar un push poate avea cel mult aproximativ 100 MB.
- Un depozit care se deschide poate totuși să nu se compileze. La un proiect Uno Platform, restaurarea pachetelor a rămas fără memorie.

### Conectarea la GitHub {#github-sign-in}

Tot ce merge la GitHub are nevoie de conectare: clonarea, și a unui depozit public, `git pull` și `git push`. Pagina o cere când este necesară, iar dumneavoastră vă conectați pe pagina proprie a GitHub. Vă puteți conecta și singuri: alegeți **Conectare** la capătul din dreapta al rândului de meniu. Un tabel arată ce funcționează fără conectare și cu ea. După aceea, acolo sunt poza și numele, cu un meniu pentru gestionarea accesului și deconectare.

**OpenDevelop Web** este o GitHub App, iar site-ul nu păstrează niciun cont și nicio parolă. Conectarea există numai în memoria paginii. Se încheie când închideți sau reîncărcați pagina și cel târziu după opt ore.

| Pentru a face asta | Aveți nevoie de |
|---|---|
| Clonarea unui depozit public | Conectare |
| Clonarea unui depozit privat | Conectare și aplicația instalată pentru acel depozit |
| Push | Conectare, aplicația instalată pentru acel depozit și dreptul de scriere în el |

Când aplicația nu este instalată pentru un depozit, alegeți **Gestionează accesul la depozite** în meniul de sub numele dumneavoastră. Și mesajul de eroare al `git` are adresa. GitHub vă lasă să alegeți ce depozite poate folosi aplicația. Pentru a modifica depozitul altcuiva, faceți-i mai întâi fork la GitHub și deschideți fork-ul.

Nu aveți nevoie de conectare pentru proiecte noi, pentru foldere de pe calculator, pentru commit-uri sau pentru a edita, compila, rula și depana.

Dezvoltatorii au testat **Conectare** și **Deschide depozit GitHub** cu un program care ține locul GitHub, nu încă cu GitHub însuși.

## Ce proiecte funcționează {#project-types}

**Fișier > Nou > Soluție** oferă toate tipurile din acest tabel, mai puțin ultimele două. Un program de consolă sau o bibliotecă nouă este pentru .NET 11, iar un program WPF nou pentru .NET 10, dacă nu alegeți alt **Framework**. Ambele tipuri rulează.

| Proiect | Editare | Compilare | Proiectare | Rulare | Depanare |
|---|---|---|---|---|---|
| **Console App** în C#, Visual Basic sau F# | Da | Da | | Da, în panoul **Terminal** | Da |
| **Class Library** în C#, Visual Basic sau F# | Da | Da | | Dintr-un program care o folosește | Dintr-un program de consolă care o folosește |
| **OpenAvalon WPF Application** în C# sau Visual Basic | Da | Da | Da | Da, într-[o filă proprie](#run-a-wpf-program) | [Da](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** în F# | Da | Da | Neîncercat | Da, într-[o filă proprie](#run-a-wpf-program) | [Da](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** în C# sau Visual Basic | Da | Da | [Da](#design-a-form) | Da, într-[o filă proprie](#run-a-wpf-program) | [Da](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** în F# | Da | Da | Nu, scrieți formularul în cod | Da, într-[o filă proprie](#run-a-wpf-program) | [Da](#debug-a-wpf-program) |
| Proiecte de test (xUnit, NUnit, MSTest) | Da | Da | | Nu | Nu |
| ASP.NET Core și Node.js | Ca text | Nu | | Nu | Nu |

Puteți deschide proiecte existente din ultimele două tipuri, dar folosiți [versiunea desktop](installation.md) pentru a le rula.

## Proiectați un formular Windows Forms {#design-a-form}

Un proiect Windows Forms nou își deschide formularul în [designer](designers.md#windows-forms-programs), cu sursa dedesubt. Trageți controale din panoul **Casetă de instrumente** pe formular, modificați-le în panoul **Proprietăți** și faceți dublu clic pe un buton pentru a-i scrie handler-ul de clic.

- **Compilați un proiect nou o dată.** Până atunci, o linie de sub formular poate spune că tipul `System.ComponentModel.Container` nu a fost găsit. Compilarea o elimină.
- Și controalele din propriul proiect apar în formular după o compilare.

## Rulați un program WPF sau Windows Forms {#run-a-wpf-program}

Apăsați Ctrl+F5 sau alegeți **Depanare > Rulează fără depanator**. Programul se deschide într-o filă nouă a browserului.

- Dacă nu se deschide nicio filă, browserul a blocat-o. Faceți clic pe linkul **Show** cu numele programului, care apare atunci în pagina IDE-ului.
- Toate ferestrele programului sunt în acea singură filă. Programul se încheie când închideți ultima fereastră sau fila.
- Fișierele modificate de program se întorc în IDE când se încheie astfel. Dacă îl opriți din IDE, acele modificări se pierd.
- O filă din fundal stă pe loc, așa că un program pe care nu îl depanați așteaptă cât vă uitați la IDE.
- Ferestrele le desenează versiunea de OpenAvalon a paginii, nu versiunea numită de proiect.
- Pentru Windows Forms, fila este ecranul: fiecare formular are în ea o bară de titlu și puteți muta, redimensiona, maximiza și minimiza formularul acolo, dar nu îl puteți scoate afară. Tragerea și plasarea funcționează în program, nu din sau către alte ferestre.

### Depanați un program WPF sau Windows Forms {#debug-a-wpf-program}

Apăsați F5. Programul se deschide într-o fereastră de browser proprie, astfel încât să o puteți așeza lângă IDE. Punctele de întrerupere, variabilele locale și pașii funcționează ca într-un program de consolă, iar fereastra programului nu primește intrări cât programul este oprit. Shift+F5 încheie programul și îi închide fereastra.

**Depanare > Întrerupe** oprește un asemenea program numai când se întâmplă ceva în fereastra lui, de exemplu când faceți clic pe un buton.

Într-un proiect F# pentru WPF, o eroare în XAML apare numai în ieșirea compilării. Panoul **Lista erorilor** spune doar că compilarea a eșuat.

## Deschideți un folder de pe calculator {#open-a-folder-of-your-computer}

1. Alegeți **Fișier > Deschide > Proiect/soluție**, apoi **Open a folder of this computer...**. Puteți și să trageți folderul pe pagină.
2. Browserul întreabă dacă pagina poate vedea și modifica fișierele. Permiteți acest lucru.
3. Folderul este acum în `/folders`, sub propriul nume. Deschideți proiectul acolo.

Ce salvați ajunge pe disc, iar ce modifică alte programe acolo ajunge în pagină. Dacă un fișier s-a schimbat în ambele părți, OpenDevelop întreabă pe care să-l păstreze. Dacă ștergeți mai mult de zece fișiere, întreabă înainte de a le șterge de pe disc.

- `bin`, `obj`, `.git` și `node_modules` nu se schimbă între ele. Deci [nu există Git](#git) într-un asemenea folder.
- Un folder poate avea până la 20.000 de fișiere și 1 GB. Fișierele mai mari de 100 MB sunt omise.
- La următoarea vizită, browserul poate cere din nou permisiunea.

## Unde sunt fișierele {#where-your-files-are}

| Fișiere | Unde | Când dispar |
|---|---|---|
| Un folder de pe calculator pe care l-ați deschis | Pe disc | Ca la orice alt program |
| Tot restul: proiecte noi, clone de depozite, pachete, setări | În acest browser, pe acest calculator, pentru această adresă | Când ștergeți datele browserului pentru `ide.opendevelop.net` sau închideți o fereastră privată |

**Ștergerea datelor site-ului șterge proiectele și clonele, cu toate commit-urile pe care nu le-ați trimis prin push.** Nimic nu este stocat pe un server al nostru, așa că nimeni nu le poate aduce înapoi, iar alt browser sau alt calculator nu le arată. Trimiteți commit-urile cu `git push` sau copiați proiectul pe disc la timp. Pentru a muta un proiect din browser pe disc, deschideți un folder de pe calculator și copiați proiectul în panoul **Terminal**, de exemplu cu `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Folosiți o singură filă. O a doua spune că OpenDevelop este deschis într-o altă filă și nu vă păstrează modificările.

## Ce funcționează {#what-works}

- Editarea C# și Visual Basic cu completare și marcaje de eroare. F# are numai culori.
- Compilarea, rularea și depanarea programelor de consolă în C#, Visual Basic și F#, cu puncte de întrerupere condiționate, pași, stiva de apeluri, variabile și excepții.
- Proiectarea ferestrelor WPF ale proiectelor care folosesc [OpenAvalon](../ui-framework/use-openavalon.md) și [rularea și depanarea acestor programe](#run-a-wpf-program) în C#, Visual Basic și F#. Designerul nu a fost încercat cu proiecte F#.
- [Proiectarea formularelor Windows Forms](#design-a-form) în C# și Visual Basic și [rularea și depanarea programelor](#run-a-wpf-program) în C#, Visual Basic și F#, în proiecte care folosesc OpenAvalon.
- [Clonarea unui depozit GitHub](#open-a-repository) și [folosirea Git](#git) în IDE și în panoul **Terminal**.
- Restaurarea pachetelor NuGet de pe nuget.org. Altă sursă de pachete funcționează numai dacă permite paginilor web să o citească (CORS).
- Explorarea ansamblurilor cu [decompilatorul](assemblies.md). Pentru a obține codul, faceți clic dreapta pe folderul **Sursă** al ansamblului și alegeți **Descarcă codul sursă (.zip)**. Fișierul are toate fișierele C#, dar niciun fișier de proiect și nicio resursă, așa că nu îl puteți compila așa cum este.
- Folosirea panoului **Terminal** cu un set mic de comenzi, printre care `dotnet build` și `dotnet run`. Tastați `help` pentru a le vedea pe celelalte.

## Ce are versiunea desktop și aceasta nu {#what-does-not-work}

- **Programul:** programele ASP.NET Core nu rulează. Un program nu poate porni altele și nu poate deschide socket-uri de rețea. Nu există `dotnet publish`: pentru a publica un program, folosiți versiunea desktop. Fișierele C# fără proiect nu rulează.
- **Depanatorul:** fără Hot Reload, fără atașare, fără dumpuri de memorie, fără **Set Next Statement**, fără lambda în urmăriri și fără intrare în cod fără simboluri, cum ar fi .NET însuși.
- **Teste:** panoul **Teste unitare** nu le rulează.
- **Git:** singurul server este [GitHub](#git), și nu există hook-uri, SSH sau Git LFS.
- **Instrumente:** fără Chat, C# și F# Interactive, instrumente Android și iOS sau servere de limbaj pentru alte limbaje. Nu puteți instala suplimente.
- **SDK:** pagina are un singur SDK .NET 11. Nu puteți alege altul.

## Fișiere de proiect care cer sistemul {#msbuild}

Un proiect poate avea condiții pentru sistemul de operare și pași care pornesc alte programe. În versiunea web, MSBuild vede acestea:

| Expresie | Valoare |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, și cu `'Linux'` sau `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Separatorul de directoare este `/`. Nu vă bazați aici pe `$(NETCoreSdkRuntimeIdentifier)`: valoarea lui nu spune nimic despre browser și se poate schimba.

Așadar, o condiție precum `'$(OS)' != 'Windows_NT'` este adevărată, dar nu există shell și nicio comandă de sistem. O sarcină `Exec` sau altă sarcină care pornește un program precum Git sau npm eșuează cu eroarea MSB6003, care spune că `sh` nu a putut fi rulat. Cu `ContinueOnError="true"` este un avertisment, iar compilarea continuă.

Pentru a omite un astfel de pas numai în versiunea web, întrebați de browser:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Pe desktop, pasul rulează ca înainte. Am verificat valorile de mai sus, această condiție și eroarea pe site-ul public la 26 decembrie 2026, cu SDK-ul .NET 11.0.101, și condiția și pe macOS, unde pasul rulează.

## Rulați numai cod în care aveți încredere {#only-run-code-that-you-trust}

Un program primește numai fișierele soluției deschise. Dar rulează la aceeași adresă ca IDE-ul, iar codul din el care folosește funcțiile proprii ale browserului poate citi și modifica tot ce păstrează browserul pentru acea adresă: celelalte proiecte de acolo și setările. Așadar, uitați-vă la un proiect al altcuiva înainte de a-l rula, cum ați face pe desktop. Consultați [De ce OpenDevelop întreabă dacă aveți încredere într-un folder](workspace-trust.md).

## Dacă se oprește {#if-it-stops}

- Când OpenDevelop se oprește din cauza unei erori, pagina pornește din nou singură. Dacă se întâmplă de două ori în trei minute, oferă **Start again** și **Start with nothing open**.
- Fișierele salvate sunt păstrate. Textul nesalvat revine și el, și după ce ați închis fila. Textul care nu a putut fi adus înapoi este într-un folder `/home/unsaved-` cu ora în nume.
- Când există o versiune nouă a site-ului, pagina o spune. **Load it now** vă păstrează fișierele.

## Folosiți propriul server {#use-your-own-server}

Puteți [pune versiunea web pe propriul server](web-server.md), de exemplu pentru a hotărî singuri când se schimbă.

## Licențe și confidențialitate {#licenses-and-privacy}

Consultați [licențele](https://ide.opendevelop.net/licenses/) a tot ce trimite pagina. Git are o licență proprie, GPL 2, iar [codul lui sursă este public](https://github.com/lextudio/web-git). Consultați și [pagina de confidențialitate](../privacy.md#opendevelop-in-the-browser).

## Ce s-a încercat {#what-was-tried}

La 23 decembrie 2026, am încercat o compilare de dezvoltare în Chrome pe macOS: exemplul, compilarea, rularea și punctele de întrerupere în cele trei limbaje, un folder de pe calculator, decompilatorul, o actualizare de pachet, fișierele salvate după o reîncărcare și a doua filă. La 26 decembrie 2026, am încercat site-ul public pe macOS, într-un browser bazat pe Chromium care face parte din alt program: exemplul C# cu un punct de întrerupere și pași, un proiect de consolă nou, comenzi în panoul **Terminal** și un proiect WPF nou în C#. I-am schimbat fereastra în XAML, am văzut modificarea în designer, am rulat programul și l-am depanat cu un punct de întrerupere în handler-ul de clic al unui buton. Fișierele erau încă acolo după o reîncărcare. Acel browser nu poate deschide foldere de pe calculator și nu a deschis singur fila programului, așa că nu am încercat aceste două lucruri pe site-ul public.

Dezvoltatorii au rulat și au depanat și un program WPF C# pe site-ul public, în Ardia, un alt browser bazat pe Chromium. În F#, au rulat și depanat un astfel de program pe site-ul finit, înainte de publicare. Nu au depanat un program WPF în Visual Basic. Restul acestei pagini provine din codul sursă al versiunii web și de la dezvoltatorii ei, ale căror teste automate acoperă și designerul WPF și rularea unui program WPF. Edge, Windows și Linux nu au fost încercate. La 27 decembrie 2026, am încercat versiunea următoare pe site-ul public în același browser: un depozit public deschis după adresă, `git status`, `git log` și `git pull`, care nu cereau conectare atunci, `dotnet build` și `dotnet run` și un proiect Windows Forms nou în C#, care s-a compilat și și-a arătat formularul. Mai târziu în acea zi, conectarea la GitHub a fost activată și am văzut pagina cerând-o. Nu m-am conectat.

În seara acelei zile, am încercat pe site-ul public versiunea cu designerul Windows Forms și cu Git însuși: un proiect Windows Forms nou în C# și unul în Visual Basic, cu un buton tras din panoul **Casetă de instrumente**, iar în Visual Basic și handler-ul lui de clic. Într-un depozit nou din browser, am încercat commit-uri, un tag, `git stash` și `git rebase` în panoul **Terminal**, un commit în **Modificări Git** și **Git Workbench**. Nu am încercat `git push`, submodulele, imaginile într-un formular, controalele proiectului într-un formular, depanarea unui program Windows Forms, descărcarea codului decompilat sau o conectare completă: aceste părți urmează codul sursă și testele dezvoltatorilor. Ei au încercat conectarea și push-ul numai cu un GitHub simulat.

Dimensiunile ecranului provin dintr-un test al dezvoltatorilor din 28 decembrie 2026: un proiect WPF nou cu toate panourile deschise, pe site-ul public în Ardia. Designerul Windows Forms și un fișier C# singur nu au fost testate la dimensiuni diferite.
