---
title: 'Rulați și depanați un singur fișier C# fără proiect'
description: Deschideți un fișier .cs, apăsați F5 și rulează, cu puncte de întrerupere. Fără proiect. Cu ferestrele C# Interactive și F# Interactive, pe Windows, macOS și Linux.
---

# Fișiere C# fără proiect

Pentru un mic instrument sau un test rapid nu aveți nevoie de soluție și nici de proiect. Deschideți un fișier `.cs` în OpenDevelop și apăsați F5. Programul pornește și se oprește la punctele de întrerupere.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Această pagină se referă la 6.0.0 și versiunile ulterioare.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [C# într-un singur fișier](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Rulați și depanați un fișier {#run}

Deschideți folderul fișierului, apoi fișierul.

| Ce doriți să faceți | Apăsați |
|---|---|
| Depanați fișierul, cu puncte de întrerupere și variabile | F5 |
| Rulați-l în panoul **Terminal** | Ctrl+F5 (Alt+F5 pe macOS) |

Fișierul are nevoie de instrucțiuni de nivel superior sau de o metodă statică `Main` și de niciun proiect C# în folderul lui sau într-un folder de deasupra. Rulează așa cum rulează `dotnet run` un fișier, deci aveți nevoie de SDK-ul .NET 10 sau mai nou.

### Dați-i argumente {#arguments}

Alegeți **Depanare > Setări de lansare ale aplicației bazate pe fișier**. OpenDevelop scrie un fișier lângă program, de exemplu `hello.run.json` pentru `hello.cs`, și îl deschide. Puneți argumentele în `commandLineArgs`. Atât F5, cât și Ctrl+F5 le folosesc, la fel și `dotnet run`.

### Fără folder {#no-folder}

Fără un folder deschis sau când este deschisă o soluție, faceți clic dreapta în editor și alegeți **Depanează aplicația bazată pe fișier** sau **Rulează aplicația bazată pe fișier**.

## Încercați câteva linii {#interactive}

**Vizualizare > C# Interactive** și **Vizualizare > F# Interactive** deschid o fereastră care rulează codul pe măsură ce îl introduceți. Puteți rămâne și în fișier: apăsați **Alt+Enter**, iar linia cursorului rulează în fereastră. Apăsați din nou pentru linia următoare.

```text
> var a = 20;
> a + 1
21
```

[C# Interactive și F# Interactive](../manual/interactive.md) conține comenzile.

## Pe care să o folosiți {#choose}

| Ce doriți | Folosiți |
|---|---|
| Să încercați o expresie sau câteva linii | C# Interactive sau F# Interactive |
| Să scrieți un program mic și să vă opriți la puncte de întrerupere | Un fișier `.cs` și F5 |
| Să lucrați cu mai multe fișiere, teste sau o interfață | [Un proiect](../manual/first-project.md) |

Când un fișier devine prea mare, alegeți **Compilare > Convertește aplicația bazată pe fișier în proiect**. OpenDevelop scrie un proiect într-un folder de lângă fișier și păstrează fișierul.

## Bine de știut {#good-to-know}

- C# Interactive nu cunoaște proiectul dumneavoastră și nici pachetele lui.
- F# are fereastra interactivă, dar un singur fișier F# nu pornește cu F5.
- Am încercat programul de mai sus cu un punct de întrerupere și un argument, precum și ambele ferestre interactive, pe macOS cu Apple silicon, prin automatizarea IDE-ului. Nu am încercat Windows și Linux.

[Aplicații C# bazate pe fișier](../manual/projects.md#file-based-apps) din manual conține detaliile. În continuare: [instalați OpenDevelop](../manual/installation.md).
