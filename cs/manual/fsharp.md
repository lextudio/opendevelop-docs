---
description: F# v OpenDevelopu. Doplňování, pořadí souborů, odkazy na C#, F# Interactive, skripty, testy a ladění a to, co nefunguje.
---

# Projekty F#

OpenDevelop otevírá, upravuje, sestavuje, spouští a ladí projekty F#. Podpora F# je jeho součástí a potřebuje jen sadu .NET SDK. Tato stránka uvádí, co funguje a co ne.

| Část | Podpora |
|---|---|
| Projekty a [šablony](#create-a-project) | Ano |
| [Pořadí souborů](#file-order) | Ano, zobrazuje a mění se v panelu **Projekty** |
| [Doplňování, chyby, navigace, přejmenování](#edit-code) | Ano |
| [Odkazy na projekty C#](#use-a-csharp-project) | Ano. Editor vidí změny v kódu C# po sestavení |
| [Formátování](#format-code) | Pomocí nástroje Fantomas, který si nainstalujete |
| [F# Interactive](#interactive) | Ano |
| [Skripty (`.fsx`)](#scripts) | Částečně: upravují se jako ostatní soubory F# a posílají se do F# Interactive. F5 je nespouští |
| [Testy jednotek](#test) | Ano, s Microsoft.Testing.Platform |
| [Ladění](#debug) | Ano. Výrazy se píší v C#, se [třemi operátory z F#](#expressions) |
| [Okna WPF](vb-fsharp-desktop.md#events-in-an-f-window) | Ano, s návrhářem |
| Návrhář Windows Forms | Ne. Formulář napište v kódu |
| [Analyzátory](#analyzers) z jiných balíčků | Ne v editoru |
| [Zprostředkovatele typů](#type-providers) | Se skutečným nevyzkoušeno |
| Hot Reload kódu F# | Ne |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Naučte se F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Vytvoření projektu {#create-a-project}

Zvolte **Soubor > Nový > Řešení** a v poli jazyka nastavte F#. Seznam pochází ze sady .NET SDK. SDK 11 má pro F# tyto šablony: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** a testovací projekty xUnit, NUnit a MSTest. OpenAvalon přidává [aplikaci WPF a Windows Forms](vb-fsharp-desktop.md#templates).

Stránka **Kompilace** v možnostech projektu obsahuje nastavení kompilátoru F#, viz [Sestavování](building.md#project-options).

## Pořadí souborů {#file-order}

F# kompiluje soubory projektu v pořadí ze souboru projektu. Soubor může používat jen to, co je v souborech nad ním.

- Panel **Projekty** uvádí soubory v tomto pořadí.
- Chcete-li ho změnit, klikněte na soubor pravým tlačítkem a zvolte **Posunout nahoru** nebo **Posunout dolů**. Soubor se přesune přes sousední položku, a pokud je sousedem složka, přes celou složku. Soubor ve složce v ní zůstane.
- Chcete-li vytvořit soubor, klikněte pravým tlačítkem na projekt a zvolte **Přidat > Nová položka** a potom **F# Source File (.fs)** nebo **F# Script (.fsx)**.
- Nový soubor se umístí nad ostatní soubory své složky. Pokud některý z nich potřebuje, posuňte ho dolů.

Pokud je název z jiného souboru „not defined“, podívejte se nejdřív na pořadí. Editor se novému pořadí přizpůsobí bez restartu.

## Úpravy kódu {#edit-code}

| Funguje | Poznámky |
|---|---|
| Doplňování a nápověda k parametrům | I pro typy z projektů a balíčků C#. V seznamu, který se otevřel sám, mezerník a Enter nevezmou nic, dokud nenapíšete písmeno; Tab ano |
| Chyby a upozornění během psaní | |
| Informace po najetí myší | Typ, dokumentace a sestavení názvu |
| Přechod k definici, typu nebo implementaci | I do FSharp.Core |
| Hledání odkazů, zvýraznění, přejmenování | Ve všech souborech projektu F# |
| Volající funkce | |
| Typy v řádku, například `: float` za názvem | [Vložené nápovědy](editor.md#hints-while-you-read) |
| Sbalování a ztlumený kód, který `#if` vynechává | |
| Nepoužité řádky `open` a nepoužité názvy šedě | |
| Žárovka | Přidá řádek `open` pro neznámý název, například `open System.Text` pro `StringBuilder`, nebo nahradí název podobným. Přidá chybějící případy `match`, chybějící pole záznamu a členy rozhraní. Odstraní nepotřebné závorky |
| Enter | Po řádku končícím na `=`, `->`, `then`, `do` nebo otevírací závorkou začne další řádek o krok dál vpravo |

**Najít základní symboly** a **Najít odvozené symboly** nefungují.

Znalosti editoru o F# pocházejí z jazykového serveru FsAutoComplete, který je součástí OpenDevelopu. Nespustí se, dokud je složka v [Omezeném režimu](workspace-trust.md).

## Použití projektu C# {#use-a-csharp-project}

Projekt F# může odkazovat na projekt C#. V souboru F# znají doplňování, informace po najetí myší, nápověda k parametrům a chyby typy C#. **Přejít k definici** na takovém typu nebo členu otevře soubor C# z vašeho řešení a totéž funguje u projektu Visual Basic. **Krokování s vnořením** z F# také přejde do souboru C#.

**Po změně kódu C# sestavte.** Editor čte sestavenou knihovnu projektu C#. Nová metoda C# je v souboru F# „not defined“, dokud nesestavíte.

## Formátování kódu {#format-code}

**Úpravy > Formát > Přeformátovat** (Ctrl+K, Ctrl+D) potřebuje [Fantomas](https://fsprojects.github.io/fantomas/), formátovací nástroj F#. Bez něj se nic nezmění a zpráva nabídne jeho instalaci. Můžete ho také nainstalovat sami pro řešení, ve složce řešení:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Chcete-li ho mít v každém řešení, použijte místo toho `dotnet tool install --global fantomas`. Vyzkoušel jsem první způsob, ale ne druhý, ani tlačítka zprávy.

## F# Interactive {#interactive}

**Zobrazení > F# Interactive** otevře `dotnet fsi` v panelu **Terminál**. Vyberte kód v souboru F# a stisknutím Alt+Enter ho tam spusťte. Podrobnosti popisuje stránka [C# Interactive a F# Interactive](interactive.md).

F# Interactive nezná váš projekt. Nejdřív načtěte, co potřebujete:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Skripty {#scripts}

Soubor `.fsx` má doplňování, informace po najetí myší a značky chyb, i mimo projekt, a Alt+Enter posílá jeho řádky do F# Interactive. F5 ho nespustí: panel **Seznam chyb** uvede, že jednotlivé soubory nejsou podporovány. Celý skript spustíte v panelu **Terminál**:

```bash
dotnet fsi script.fsx
```

Ve skriptu se nemůžete zastavit na zarážce. K tomu vložte kód do konzolového projektu. C# tu umí víc: viz [aplikace C# založené na souboru](projects.md#file-based-apps).

## Testování {#test}

Panel **Testy jednotek** funguje s F# stejně jako s C#, pokud testovací projekt používá [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). Pro nový projekt zvolte **xUnit Test Project** a v jeho možnostech xUnit **v3**. Testy jsou funkce modulu nebo členy třídy a panel zobrazuje názvy, například tento, tak, jak jste je napsali:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Dejte modulu jiný název než projektu. S xUnit v3 zastaví modul `Tests` v projektu `Tests` sestavení s chybou FS0247.

## Ladění {#debug}

[Ladění](debugging.md) funguje stejně jako v C#: zarážky, zarážky na funkci, protokolované zprávy, krokování, zásobník volání, změna proměnné a výjimky. Lokální proměnné zobrazují hodnoty F# tak, jak je zapisuje F#, například:

| Hodnota | Zobrazí se jako |
|---|---|
| Záznam | `{ Name = "Ada" Age = 36 }` s poli pod ním |
| Případ sjednocení | `Circle 1.0` |
| Volitelná hodnota (option) | `Some(Circle 1.0)` |
| Seznam | `Length = 2` |

Po vystoupení z funkce také vidíte hodnotu, kterou vrátila.

### Pište výrazy v C# {#expressions}

**Sledování**, **Rychlé kukátko**, **Konzola** a podmínky zarážek čtou C#, ne F#. Tři operátory jsou z F#, dokud je program pozastaven v kódu F#:

| Operátor | Význam |
|---|---|
| `n = 2` | Porovnává, stejně jako v F#. Funguje i `n == 2` |
| `n <> 2` | Nerovná se. Funguje i `n != 2` |
| `n <- 2` | Dá `n` hodnotu 2 |

Všechno ostatní pište v C#:

| Místo F# | Napište |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` nebo <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Další omezení {#debug-limits}

- V bloku `async` vidíte jen hodnoty, které zbytek bloku ještě používá. V bloku `task` se v **Lokálních proměnných** podívejte pod `this`, nebo zadejte název do **Sledování**.
- Hodnoty na konci každého řádku, které má C# při pozastaveném programu, v F# chybí.

## Analyzátory {#analyzers}

Editor označuje nepotřebné závorky a kód, který `#if` vynechává. Nenačítá analyzátory F# z balíčků, například vytvořené pomocí FSharp.Analyzers SDK, a nemá volbu pro zapnutí dalších vlastních kontrol. Nástroj `fsharp-analyzers` můžete stále spustit v panelu **Terminál** nebo při sestavení; nezkoušel jsem to.

## Zprostředkovatele typů {#type-providers}

Kompilátor i jazykový server načítají zprostředkovatele typů, na který projekt odkazuje. Skutečný, například FSharp.Data, jsem nezkoušel, takže nemohu říct, jak dobře s ním funguje doplňování. Zprostředkovatel typů během úprav spouští kód z balíčku. Takový projekt otevírejte jen tehdy, když [mu důvěřujete](workspace-trust.md).

## Co bylo vyzkoušeno {#what-was-tried}

V macOS s čipem Apple a .NET SDK 11 s jazykovým serverem a ladicím programem testovací verze 6.0.0, ale mimo okno IDE: všechny části této stránky týkající se úprav, projektu C#, formátování, ladění a výrazů s konzolovou aplikací o třech souborech a knihovnou C# a běh testovacího projektu xUnit v3. Vlastní testy projektu pokrývají pořadí souborů, názvy testů, cestu z F# do souborů C# a Visual Basic, klávesy, které přijímají položku seznamu doplňování, a posílání kódu do F# Interactive s .NET 10 a 11.

V okně IDE v Ubuntu s klávesnicí a myší: doplňování, informace po najetí myší, nápovědy a značky chyb v projektu i ve skriptu, řádek `open` ze žárovky, **Přejít k definici** v F# i do souboru C#, hledání odkazů, přejmenování, přesunutí souboru, zpráva o Fantomas, odeslání řádku do F# Interactive, zarážka, lokální proměnné, porovnání ve **Sledování**, krokování do C# a běh testů xUnit v3, i s ladicím programem. Ostatní položky žárovky, soubory z **Přidat > Nová položka**, šedé názvy, odsazení navíc po Enter a `<-` jsou novější než běh v macOS a v okně vyzkoušeny nebyly. Poslední dvě pokrývají testy.
