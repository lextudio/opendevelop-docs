---
title: 'OpenDevelop în browser, pe tablete Android și pe iPad'
description: Încercați IDE-ul gratuit OpenDevelop în Chrome sau Edge, fără să instalați nimic. Versiunile pentru tablete Android și iPad vor apărea în curând. Ce poate face fiecare și ce îi lipsește.
---

# În browser, pe tablete Android și pe iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop rulează și **într-o pagină web**: la [ide.opendevelop.net](https://ide.opendevelop.net/) găsiți o previzualizare a versiunii următoare. Versiunile pentru **tablete Android** și pentru **iPad** vor apărea în curând. Toate sunt IDE-ul adevărat, nu o copie redusă: același spațiu de lucru, același editor și același serviciu C# ca pe desktop, desenate de [OpenAvalon](/openavalon/).

::: info Versiunile pentru Android și iPad nu sunt încă disponibile
Ele nu pot fi descărcate astăzi și nu există încă o dată de apariție. Această pagină descrie ce fac versiunile de dezvoltare. Conținutul se poate schimba până la prima lansare.
:::

## Pe scurt {#at-a-glance}

| | Desktop | Browser | Tabletă Android | iPad |
|---|---|---|---|---|
| Stare | Lansat: [instalați-l](../manual/installation.md) | Previzualizare: [deschideți-o](https://ide.opendevelop.net/) | În curând | În curând |
| Necesită | Windows, macOS pe Apple silicon sau Ubuntu, cu .NET 11 | Chrome sau Edge pe un computer | O tabletă ARM64 cu Android 11 sau mai nou | iPadOS 17 sau mai nou |
| Editare C# cu completare și marcarea erorilor | Da, și Visual Basic | Da, și Visual Basic | Da | Da |
| Compilare și restaurarea pachetelor NuGet | Da | Da | Da | Da |
| Designer WPF | Da | Da | Da | Nu |
| Designer Windows Forms | Da | Da | Nu | Nu |
| Rularea și depanarea programelor de consolă, WPF și Windows Forms | Da | Da | Da | Da |
| Rularea și depanarea programelor ASP.NET Core | [Da](../../manual/web-projects.md) | Nu | Da | Da |
| Hot Reload | [Da](../manual/debugging.md#change-code-while-it-runs) | Nu | Nu | Nu |
| Teste unitare | [Da](../../manual/unit-testing.md) | Nu | xUnit.net v3 și MSTest | Nu |
| Publicarea unui program | [Da](../../manual/publishing.md) | Nu | Neîncercat | Neîncercat |
| Git | Da, cu Git-ul de pe computerul dumneavoastră și cu orice server | Da, chiar Git, cu depozite de pe GitHub | Da, chiar Git | Da, un Git care face parte din aplicație |
| Chat cu agenți de programare | [Da](../../manual/chat.md) | Nu | Nu | Nu |
| Terminal | Da, cu shell-ul sistemului dumneavoastră | Da, cu un set mic de comenzi | Da, cu shell-ul din Android | Da, cu un set mic de comenzi |

## În browser {#in-the-browser}

Deschideți [ide.opendevelop.net](https://ide.opendevelop.net/), iar IDE-ul apare. Nu trebuie să instalați nimic, nici măcar .NET: pagina vine cu un SDK .NET.

- **Încercați oricând o idee** într-un proiect nou: un program de consolă, o fereastră WPF, un formular Windows Forms sau o bibliotecă, în C#, Visual Basic sau F#. Nu este nevoie [nici de conectare, nici de pregătiri](../../manual/web.md#make-a-project).
- **Învățați C# fără să configurați un computer.** Începătorii pot [scrie, rula și depana un prim program](../../manual/web.md#learn-csharp) fără Visual Studio, fără Visual Studio Code și fără un SDK .NET.
- **Este open source,** ca întregul OpenDevelop, sub licența MIT. Oricine poate obține [codul](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), îl poate modifica și poate rula o copie.
- **Lucrează în pagină, nu pe un server.** IDE-ul, compilatoarele și programul dumneavoastră sunt WebAssembly în sandboxul din Chrome sau Edge. Serverul trimite fișiere și transmite mai departe către GitHub cererile Git, atunci când folosiți Git. El [nu stochează nimic](../../manual/web.md#open-source). Pachetele NuGet vin direct de la nuget.org.
- **Este făcut pentru toate etapele lucrului la un program:** creare, editare, design, compilare, rulare și depanare.
- **Deschideți un depozit GitHub după adresa lui:** `https://ide.opendevelop.net/open/<owner>/<repository>` îl clonează și îi deschide soluția. Faceți commit și push cu Git pentru modificările dumneavoastră. Git are nevoie de [conectare la GitHub](../../manual/web.md#github-sign-in); toate celelalte funcționează fără conectare.
- **Compilați, rulați și depanați programe de consolă** în C#, Visual Basic și F#. Funcționează punctele de întrerupere cu condiții, execuția pas cu pas, stiva de apeluri, variabilele și excepțiile.
- **Deschideți un folder de pe computerul dumneavoastră.** Modificările circulă în ambele sensuri. Fișierele pe care nu le țineți într-un astfel de folder rămân în browser, chiar și după ce închideți pagina, până când ștergeți datele site-ului.
- **Proiectați ferestre WPF și formulare Windows Forms** în proiectele care folosesc [OpenAvalon](/openavalon/), apoi rulați și depanați programul într-o filă sau într-o fereastră proprie.

Ce lipsește: Chat, Hot Reload, `dotnet publish` și rularea programelor ASP.NET Core. Fișierele F# sunt colorate, dar nu au completare. Firefox și Safari nu sunt acceptate. Prima vizită înseamnă o descărcare mare, iar SDK-ul urmează când deschideți un proiect; browserul le păstrează pe amândouă pentru vizita următoare.

Pagina [OpenDevelop în browser](../../manual/web.md) din manual arată cum începeți, ce proiecte pot rula și unde se află fișierele dumneavoastră. Pentru a decide dumneavoastră când se schimbă versiunea web, [puneți-o pe propriul server](../../manual/web-server.md).

## Pe o tabletă Android {#on-an-android-tablet}

- **Editați și compilați** proiecte C# chiar pe tabletă, cu pachete NuGet. Compilarea nu are nevoie nici de un computer, nici de un server.
- **Proiectați ferestre WPF** prin atingere: trageți un control din caseta de instrumente, mutați-l și schimbați-i proprietățile.
- **Rulați și depanați** programe de consolă, WPF, Windows Forms și ASP.NET Core, precum și teste unitare xUnit.net v3 și MSTest. Un program cu ferestre acoperă IDE-ul cât timp rulează.
- **Folosiți chiar Git**, în IDE și în terminal.
- **Folosiți terminalul**, cu un rând de taste precum Esc, Tab și Ctrl, care lipsesc de pe tastatura de pe ecran.

Lipsesc designerul Windows Forms, proiectele F#, Hot Reload, Chat, precum și C# Interactive și F# Interactive.

Aici este vorba despre IDE-ul de pe o tabletă. Pentru a crea aplicații **pentru** Android cu IDE-ul de pe desktop, consultați [Aplicații Android și iOS](../../features/mobile.md).

## Pe iPad {#on-the-ipad}

- **Editați, compilați și rulați** programe de consolă, WPF, Windows Forms și ASP.NET Core chiar pe iPad. Pachetele NuGet funcționează, iar compilarea nu are nevoie nici de un computer, nici de un server.
- **Depanați-le** cu puncte de întrerupere, execuție pas cu pas, stiva de apeluri și variabile. Un program cu ferestre se deschide într-o fereastră proprie, lângă IDE.
- **Folosiți Git** în IDE și în terminal. El face parte din aplicație.
- **Deschideți foldere din aplicația Fișiere** și modificați fișierele de acolo.
- **Editați XAML** cu completare.

Pe un iPad, totul trebuie să ruleze într-o singură aplicație. De aceea nu există designere, proiecte F#, teste unitare, Hot Reload și Chat, iar suplimentele nu pot fi instalate.

## Ce a fost încercat {#what-was-tried}

Versiunile de dezvoltare pentru Android au rulat pe un emulator, încă nu pe o tabletă reală, iar cele pentru iPad pe un singur iPad cu iPadOS 17. Acestea sunt rezultatele dezvoltatorilor; eu nu am folosit cele două versiuni pentru această pagină. Am încercat site-ul public al versiunii web pe un Mac cu Apple silicon, într-un browser bazat pe Chromium: am compilat, rulat și depanat programe de consolă și WPF în C# și am proiectat un formular în C# și unul în Visual Basic.
