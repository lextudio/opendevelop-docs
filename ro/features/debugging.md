---
title: 'Depanator C# și .NET gratuit și open source într-un IDE'
description: Depanați programe .NET pe Windows, macOS și Linux cu puncte de întrerupere condiționale, mesaje în jurnal, atașare la proces, cod decompilat și mai multe programe deodată.
---

# Depanați programe .NET

OpenDevelop depanează programe .NET pe Windows, macOS și Linux. Depanatorul său este [SharpDbg](https://github.com/MattParkerDev/sharpdbg), un proiect open source al lui Matt Parker, scris în C#. OpenDevelop folosește [o ramură proprie (fork)](https://github.com/lextudio/sharpdbg), cu modificări ale sale.

![Un program oprit la un punct de întrerupere, cu variabilele sale](../../manual/images/debugging.png)

## Ce puteți face {#what-you-can-do}

- Vă puteți opri la o linie, numai sub o condiție sau după un număr de atingeri. Un punct de întrerupere poate și să scrie un mesaj fără să oprească.
- Rulați pas cu pas, rulați până la cursor și setați următoarea linie de rulat.
- Examinați variabilele, expresiile urmărite, stiva de apeluri și firele de execuție și evaluați o expresie.
- Atașați-vă la un program .NET care rulează deja.
- Deschideți cod decompilat când o bibliotecă nu are simboluri.
- Porniți cu profilurile din `launchSettings.json`.

## Găsiți instrumentul potrivit {#jobs}

| Ce doriți | Folosiți |
|---|---|
| Să vedeți valorile în timp ce citiți codul | Programul este oprit: ele apar după liniile care le folosesc, iar o valoare modificată are altă culoare |
| Să vă opriți numai când contează | Un punct de întrerupere cu o condiție, cu un număr de atingeri sau unul care așteaptă un alt punct de întrerupere |
| Să vă uitați într-o bibliotecă fără codul ei sursă | [Cod decompilat](decompiler.md), cu puncte de întrerupere |
| Să urmăriți un program care rulează deja | **Depanare > Atașează la proces** |
| Să depanați un client și serverul lui | [Mai multe proiecte de pornire](../manual/several-projects.md) |
| Să aflați de ce s-a blocat un program | **Depanare > Depanează un dump de memorie** |
| Să depanați un singur fișier | [Fișiere C# fără proiect](csharp-scripts.md) |
| Să depanați pe un telefon | [Aplicații Android și iOS](mobile.md) |

Primele două, dump-ul de memorie și codul decompilat au nevoie de 6.0.0 sau mai nou.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Noutăți în 6.0.0 {#new-in-6-0-0}

Am încercat majoritatea acestora pe versiuni de test 6.0.0 pe macOS. [Depanarea](../manual/debugging.md#more-debugger-windows) spune ce a funcționat și ce nu. Pe Linux este verificată numai depanarea de bază.

- Depanați mai multe programe deodată, cum ar fi [mai multe proiecte de pornire](../manual/several-projects.md).
- Opriți-vă în codul unei pagini Blazor WebAssembly, într-un browser Chromium.
- Depanați serviciile unei aplicații [Aspire](../manual/aspire.md), cu suplimentul Aspire.

- Mai multe ferestre ale depanatorului: Variabile automate, Activități, Stive paralele, Urmărire paralelă, Memorie, Registre, Dezasamblare, Urmărire rapidă și Explorator de urmărire a stivei.
- Arborele vizual live al unui program WPF care rulează.
- Modificați o valoare în timp ce depanați, în ferestrele de variabile și în sfatul ecran.
- Puncte de întrerupere pe funcții, temporare și dependente, grupuri de puncte de întrerupere, puncte de instantaneu, Intră într-o anumită funcție, Rulează până la clic și Forțează rularea până la cursor.
- Atașați-vă din nou la ultimul program cu Reatașează la proces.
- Un card de excepție sub linie, PerfTips, sfaturi de date fixate și vizualizatoare pentru JSON și imagini.
- Simbolurile și sursele originale ale unei biblioteci, înaintea decompilatorului.
- Deschideți un dump de memorie din **Depanare > Depanează un dump de memorie**.
- [Depanați cod care nu are sursă](../manual/debugging.md#decompiled-code): puneți puncte de întrerupere și rulați pas cu pas într-o bibliotecă decompilată.

[Depanarea](../manual/debugging.md) din manual conține comenzile și comenzile rapide.

## Neacceptate {#not-supported}

Programe pentru .NET Framework.
