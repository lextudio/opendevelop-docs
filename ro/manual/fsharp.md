---
description: F# în OpenDevelop. Completarea, ordinea fișierelor, referințele C#, F# Interactive, scripturile, testele și depanarea, plus ce nu funcționează.
---

# Proiecte F#

OpenDevelop deschide, editează, compilează, rulează și depanează proiecte F#. Suportul F# vine cu el și are nevoie numai de SDK-ul .NET. Această pagină spune ce funcționează și ce nu.

| Parte | Suport |
|---|---|
| Proiecte și [șabloane](#create-a-project) | Da |
| [Ordinea fișierelor](#file-order) | Da, afișată și modificată în panoul **Proiecte** |
| [Completare, erori, navigare, redenumire](#edit-code) | Da |
| [Referințe la proiecte C#](#use-a-csharp-project) | Da. Editorul vede modificările din codul C# după o compilare |
| [Formatare](#format-code) | Cu Fantomas, pe care îl instalați |
| [F# Interactive](#interactive) | Da |
| [Scripturi (`.fsx`)](#scripts) | Parțial: sunt editate ca alte fișiere F# și trimise la F# Interactive. F5 nu le rulează |
| [Teste unitare](#test) | Da, cu Microsoft.Testing.Platform |
| [Depanare](#debug) | Da. Expresiile se scriu în C#, cu [trei operatori din F#](#expressions) |
| [Ferestre WPF](vb-fsharp-desktop.md#events-in-an-f-window) | Da, cu designerul |
| Designer Windows Forms | Nu. Scrieți formularul în cod |
| [Analizoare](#analyzers) din alte pachete | Nu în editor |
| [Furnizori de tipuri](#type-providers) | Neîncercat cu unul real |
| Hot Reload pentru cod F# | Nu |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Învățați F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Creați un proiect {#create-a-project}

Alegeți **Fișier > Nou > Soluție** și setați caseta de limbaj la F#. Lista provine din SDK-ul .NET. SDK 11 are aceste șabloane pentru F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** și proiectele de test xUnit, NUnit și MSTest. OpenAvalon adaugă [o aplicație WPF și una Windows Forms](vb-fsharp-desktop.md#templates).

Pagina **Compilare** din opțiunile proiectului are setările compilatorului F#, consultați [Compilarea](building.md#project-options).

## Ordinea fișierelor {#file-order}

F# compilează fișierele unui proiect în ordinea din fișierul de proiect. Un fișier poate folosi numai ce se află în fișierele de deasupra lui.

- Panoul **Proiecte** listează fișierele în această ordine.
- Pentru a o schimba, faceți clic dreapta pe un fișier și alegeți **Mută în sus** sau **Mută în jos**. Un fișier trece peste vecinul lui și peste un folder întreg, dacă vecinul este unul. Un fișier dintr-un folder rămâne în el.
- Pentru a crea un fișier, faceți clic dreapta pe proiect și alegeți **Adaugă > Element nou**, apoi **F# Source File (.fs)** sau **F# Script (.fsx)**.
- Un fișier nou ajunge deasupra celorlalte fișiere din folderul lui. Mutați-l mai jos dacă are nevoie de unul dintre ele.

Dacă un nume din alt fișier este „not defined” (nedefinit), verificați mai întâi ordinea. Editorul urmează noua ordine fără repornire.

## Editați cod {#edit-code}

| Funcționează | Observații |
|---|---|
| Completarea și ajutorul pentru parametri | Și pentru tipurile din proiectele și pachetele C#. Într-o listă deschisă singură, Space și Enter nu iau nimic până nu tastați o literă; Tab ia |
| Erori și avertismente în timp ce tastați | |
| Informații la trecerea cu mouse-ul | Tipul, documentația și ansamblul unui nume |
| Mergi la definiție, la tip sau la implementare | Și în FSharp.Core |
| Găsirea referințelor, evidențiere, redenumire | În toate fișierele proiectului F# |
| Apelanții unei funcții | |
| Tipuri în linie, cum ar fi `: float` după un nume | [Indicii inline](editor.md#hints-while-you-read) |
| Pliere și cod estompat pe care `#if` îl exclude | |
| Liniile `open` nefolosite și numele nefolosite, în gri | |
| Becul | Adaugă linia `open` pentru un nume necunoscut, cum ar fi `open System.Text` pentru `StringBuilder`, sau înlocuiește numele cu unul asemănător. Adaugă cazurile lipsă ale unui `match`, câmpurile lipsă ale unei înregistrări (record) și membrii unei interfețe. Elimină parantezele inutile |
| Enter | După o linie care se termină cu `=`, `->`, `then`, `do` sau o paranteză deschisă, linia următoare începe cu un pas mai la dreapta |

**Găsește simbolurile de bază** și **Găsește simbolurile derivate** nu funcționează.

Cunoștințele editorului despre F# provin de la un server de limbaj, FsAutoComplete, pe care OpenDevelop îl include. El nu pornește cât timp folderul este în [Mod restricționat](workspace-trust.md).

## Folosiți un proiect C# {#use-a-csharp-project}

Un proiect F# poate face referire la un proiect C#. Într-un fișier F#, completarea, informațiile la trecerea cu mouse-ul, ajutorul pentru parametri și erorile cunosc tipurile C#. **Mergi la definiție** pe un astfel de tip sau membru deschide fișierul C# din soluție, iar același lucru funcționează și pentru un proiect Visual Basic. **Intră în funcție** trece și din F# în fișierul C#.

**Compilați după ce modificați codul C#.** Editorul citește biblioteca compilată a proiectului C#. O metodă C# nouă este „not defined” în fișierul F# până când compilați.

## Formatați codul {#format-code}

**Editare > Format > Reformatează** (Ctrl+K, Ctrl+D) are nevoie de [Fantomas](https://fsprojects.github.io/fantomas/), formatatorul pentru F#. Fără el, nimic nu se schimbă, iar un mesaj se oferă să îl instaleze. Îl puteți instala și singur pentru o soluție, în folderul soluției:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Pentru a-l avea în fiecare soluție, folosiți în schimb `dotnet tool install --global fantomas`. Am încercat prima cale, dar nu și a doua și nici butoanele mesajului.

## F# Interactive {#interactive}

**Vizualizare > F# Interactive** deschide `dotnet fsi` în panoul **Terminal**. Selectați cod într-un fișier F# și apăsați Alt+Enter pentru a-l rula acolo. [C# Interactive și F# Interactive](interactive.md) conține detaliile.

F# Interactive nu cunoaște proiectul dumneavoastră. Încărcați mai întâi ce vă trebuie:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Scripturi {#scripts}

Un fișier `.fsx` are completare, informații la trecerea cu mouse-ul și marcaje de eroare, și în afara unui proiect, iar Alt+Enter îi trimite liniile la F# Interactive. F5 nu îl pornește: panoul **Lista erorilor** spune că fișierele individuale nu sunt acceptate. Pentru a rula întregul script, folosiți panoul **Terminal**:

```bash
dotnet fsi script.fsx
```

Nu vă puteți opri la un punct de întrerupere într-un script. Pentru aceasta, puneți codul într-un proiect de consolă. C# oferă aici mai mult: consultați [aplicații C# bazate pe fișier](projects.md#file-based-apps).

## Testare {#test}

Panoul **Teste unitare** funcționează cu F# ca și cu C#, dacă proiectul de test folosește [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). Pentru un proiect nou, alegeți **xUnit Test Project**, iar în opțiunile lui xUnit **v3**. Testele sunt funcții ale unui modul sau membri ai unei clase, iar panoul arată numele așa cum le-ați scris, de exemplu:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Dați modulului alt nume decât proiectului. Cu xUnit v3, un modul `Tests` într-un proiect `Tests` oprește compilarea cu eroarea FS0247.

## Depanare {#debug}

[Depanarea](debugging.md) funcționează ca în C#: puncte de întrerupere, puncte de întrerupere de funcție, mesaje în jurnal, pași, stiva de apeluri, modificarea unei variabile și excepții. Variabilele locale arată valorile F# așa cum le scrie F#, de exemplu:

| Valoare | Afișată ca |
|---|---|
| O înregistrare (record) | `{ Name = "Ada" Age = 36 }`, cu câmpurile dedesubt |
| Un caz al unei uniuni | `Circle 1.0` |
| O opțiune | `Some(Circle 1.0)` |
| O listă | `Length = 2` |

După ieșirea dintr-o funcție, vedeți și valoarea pe care a returnat-o.

### Scrieți expresiile în C# {#expressions}

**Urmărire**, **Urmărire rapidă**, **Consolă** și condițiile punctelor de întrerupere citesc C#, nu F#. Trei operatori sunt cei din F# cât timp programul este oprit în cod F#:

| Operator | Semnificație |
|---|---|
| `n = 2` | Compară, ca în F#. Funcționează și `n == 2` |
| `n <> 2` | Diferit. Funcționează și `n != 2` |
| `n <- 2` | Îi dă lui `n` valoarea 2 |

Scrieți tot restul în C#:

| În loc de F# | Scrieți |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` sau <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Alte limite {#debug-limits}

- Într-un bloc `async`, vedeți numai valorile pe care le mai folosește restul blocului. Într-un bloc `task`, căutați sub `this` în **Variabile locale** sau introduceți numele în **Urmărire**.
- Valorile de la sfârșitul fiecărei linii, pe care C# le are cât timp programul este oprit, lipsesc în F#.

## Analizoare {#analyzers}

Editorul marchează parantezele inutile și codul pe care `#if` îl exclude. Nu încarcă analizoare F# din pachete, cum ar fi cele făcute cu FSharp.Analyzers SDK, și nu are opțiune pentru a activa mai multe verificări proprii. Puteți rula totuși instrumentul `fsharp-analyzers` în panoul **Terminal** sau în compilare; nu am încercat.

## Furnizori de tipuri {#type-providers}

Atât compilatorul, cât și serverul de limbaj încarcă un furnizor de tipuri la care face referire un proiect. Nu am încercat unul real, cum ar fi FSharp.Data, așa că nu pot spune cât de bine funcționează completarea cu el. Un furnizor de tipuri rulează cod al pachetului în timp ce editați. Deschideți un astfel de proiect numai dacă [aveți încredere în el](workspace-trust.md).

## Ce s-a încercat {#what-was-tried}

Pe macOS cu Apple silicon și SDK .NET 11, cu serverul de limbaj și depanatorul unei versiuni de test 6.0.0, dar în afara ferestrei IDE-ului: toate părțile despre editare, proiect C#, formatare, depanare și expresii de pe această pagină, cu o aplicație de consolă din trei fișiere și o bibliotecă C#, și o rulare a unui proiect de test xUnit v3. Testele proprii ale proiectului acoperă ordinea fișierelor, numele testelor, calea de la F# la fișierele C# și Visual Basic, tastele care iau o intrare din lista de completare și trimiterea codului la F# Interactive cu .NET 10 și 11.

În fereastra IDE-ului pe Ubuntu, cu tastatura și mouse-ul: completarea, informațiile la trecerea cu mouse-ul, indiciile și marcajele de eroare într-un proiect și într-un script, linia `open` din bec, **Mergi la definiție** în F# și într-un fișier C#, găsirea referințelor, redenumirea, mutarea unui fișier, mesajul despre Fantomas, trimiterea unei linii la F# Interactive, un punct de întrerupere, variabilele locale, comparațiile în **Urmărire**, intrarea în C# și o rulare a testelor xUnit v3, și cu depanatorul. Celelalte intrări ale becului, fișierele din **Adaugă > Element nou**, numele gri, pasul suplimentar după Enter și `<-` sunt mai noi decât rularea pe macOS și nu au fost încercate în fereastră. Testele le acoperă pe ultimele două.
