# Tipuri de proiecte și limbaje

**Fișier > Nou > Soluție** deschide fereastra Proiect Nou. Șabloanele ei provin din SDK-ul .NET selectat în **Instrumente > Opțiuni > General > .NET SDK**, așa că lista este cea pe care o arată `dotnet new list` pentru acel SDK. Apar și șabloanele pe care le adăugați cu `dotnet new install`.

Fereastra are doi pași: mai întâi alegeți un șablon, apoi denumiți și configurați proiectul. Această pagină descrie fereastra din OpenDevelop 6.0 pe macOS. Versiunile mai vechi aveau o singură pagină.

## Pasul 1: alegeți un șablon {#step-1-choose-a-template}

![Primul pas al ferestrei Proiect Nou, cu căutarea restrânsă la Console App](../../manual/images/new-project.png)

Fiecare șablon este listat cu pictograma, descrierea și o linie cu limbajele și etichetele lui, cum ar fi `C# · F# · VB · Common · Console`. Linia de sub listă spune câte șabloane sunt afișate.

- **Caseta de căutare.** Tastați o parte dintr-un nume, un nume scurt, o descriere sau o etichetă, cum ar fi `console` sau `blazor`. Caseta arată comanda rapidă Ctrl+E, pe care nu am încercat-o. Cu `console`, linia a afișat „1 of 238 template(s) match.” Când IDE-ul rulează în altă limbă, șabloanele SDK-ului au numele în acea limbă, dacă SDK-ul le are. Caseta nu mai găsește atunci numele englezesc, dar găsește în continuare numele scurt, cum ar fi `console`, `classlib`, `xunit` sau `webapi`.
- **Partea stângă.** **Tip de proiect** restrânge lista la un grup: **Consolă**, **Desktop**, **Web**, **Mobil**, **Bibliotecă**, **Test**, **Cloud și servicii**, **AI** sau **Altele**. **Platformă** o restrânge la șabloanele pentru **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** sau **Tizen**. **Toate tipurile de proiecte** arată tot; în compilarea folosită pentru această pagină erau 55 de intrări. După ce ați creat un proiect, o intrare **Recente** în partea de sus listează șabloanele folosite. Fereastra își amintește și grupul ales ultima dată.
- **Caseta de limbaj.** Caseta de lângă câmpul de căutare filtrează după limbaj. Începe cu **Toate limbajele**. Nu am putut verifica ce opțiuni oferă, deoarece instrumentul de test nu poate citi lista deschisă.

Selectați un șablon și alegeți **Înainte**.

## Pasul 2: configurați proiectul {#step-2-set-up-the-project}

![Al doilea pas al ferestrei Proiect Nou pentru Console App](../../manual/images/new-project-configure.png)

Titlul numește șablonul și limbajul lui, de exemplu „Configure your new project: Console App (C#)”.

1. Introduceți **Nume proiect** și verificați **Locație**, mai ales prima dată. **Nume soluție** urmează numele proiectului, dacă nu îl schimbați. Linia din partea de jos, **Creează în**, arată folderul care va fi creat.
2. Lăsați selectat **Creează director pentru soluție** pentru a pune fișierul soluției într-un folder propriu.
3. **Limbaj** arată limbajul șablonului, cu versiunea .NET, cum ar fi `C# (.NET 10)`.
4. Setați **Opțiuni șablon** dacă este nevoie. Sunt opțiunile șablonului însuși. Console App, de exemplu, oferă **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** și **Enable native AOT publish**. **Opțiuni suplimentare de șablon (avansat)** acceptă orice alte opțiuni, așa cum le-ați tasta după `dotnet new`.
5. Alegeți **Creează**. Cu un nume de proiect gol, butonul este dezactivat. **Înapoi** revine la primul pas.

Când am ales **Creează**, OpenDevelop a scris `HelloWorld.slnx` și folderul proiectului. Înainte de a deschide soluția, a întrebat dacă am încredere în folder; consultați [Primul dumneavoastră proiect](first-project.md#open-a-project-you-already-have).

## Proiecte care nu sunt .NET {#folder-projects}

Începând cu 6.0.1, Proiect nou poate crea și un proiect pe care o soluție nu îl poate conține, de exemplu unul Lazarus. OpenDevelop nu are el însuși un asemenea șablon; acesta provine dintr-o extensie sau este unul pe care l-ați adăugat cu `dotnet new install`.

Pentru un asemenea șablon, OpenDevelop nu scrie nicio soluție și ascunde câmpurile soluției. Proiectul nou se deschide ca dosar, ca la [Deschiderea unui dosar](projects.md#open-a-folder). Lăsați bifat **Creează director pentru proiect** pentru a pune proiectul într-un dosar cu numele său; altfel fișierele ajung direct în locația aleasă. Aceste șabloane nu sunt afișate când adăugați un proiect la o soluție deschisă.

Dacă scrieți un asemenea șablon, dați-i eticheta `"opens": "folder"` în fișierul său `template.json`.

## Ce șablon pentru ce sarcină {#which-template-for-which-job}

| Doriți | Căutați |
|---|---|
| Un program de linie de comandă | **Console App** |
| O bibliotecă pentru a partaja cod | **Class Library** |
| O aplicație desktop Windows | **WPF Application** sau **Windows Forms App**; consultați [framework-uri de interfață](../ui-framework/README.md) |
| O aplicație WPF pentru Windows, macOS și Linux | **WPF Application (OpenAvalon)**. Încercată pe macOS: se compilează, pornește cu F5 și se deschide în designer |
| Un site sau un serviciu web | Șabloanele **ASP.NET Core**, **Blazor Web App**, **Web API**, **Worker Service** |
| Teste | Proiecte de test **xUnit**, **MSTest** sau **NUnit**; consultați [Testarea unitară](unit-testing.md) |
| O aplicație pentru telefon sau multiplatformă | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Începând cu 6.0.1, pe macOS și Linux șabloanele WPF și Windows Forms de la Microsoft stau ultimele în listă, sunt marcate **Doar Windows** și numesc șablonul OpenAvalon care rulează peste tot. Când creați acolo un astfel de proiect, OpenDevelop întreabă dacă să adauge `EnableWindowsTargeting`, de care proiectul are nevoie pentru a se compila în afara Windows. **Anulează** revine la fereastră.

Designerele pentru WPF și Windows Forms sunt descrise în [Designere vizuale](designers.md).
