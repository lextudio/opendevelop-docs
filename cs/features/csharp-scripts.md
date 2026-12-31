---
title: 'Spuštění a ladění jednoho souboru C# bez projektu'
description: Otevřete jeden soubor .cs, stiskněte F5 a spustí se se zarážkami. Projekt není potřeba. S okny C# a F# Interactive, ve Windows, macOS a Linuxu.
---

# Soubory C# bez projektu

Pro malý nástroj nebo rychlý test nepotřebujete řešení ani projekt. Otevřete v OpenDevelopu jeden soubor `.cs` a stiskněte F5. Program se spustí a zastaví se na vašich zarážkách.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Tato stránka se týká verze 6.0.0 a novější.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [C# v jednom souboru](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Spuštění a ladění souboru {#run}

Otevřete složku souboru a potom soubor.

| Chcete-li | Stiskněte |
|---|---|
| Ladit soubor se zarážkami a proměnnými | F5 |
| Spustit ho v panelu **Terminál** | Ctrl+F5 (v macOS Alt+F5) |

Soubor potřebuje příkazy nejvyšší úrovně nebo statickou metodu `Main` a ve své složce ani v nadřazené složce nesmí být projekt C#. Spouští se stejně, jako `dotnet run` spouští soubor, takže potřebujete sadu .NET SDK 10 nebo novější.

### Předání argumentů {#arguments}

Zvolte **Ladění > Nastavení spuštění aplikace založené na souboru**. OpenDevelop zapíše vedle vašeho programu soubor, například `hello.run.json` pro `hello.cs`, a otevře ho. Argumenty vložte do `commandLineArgs`. Použije je F5 i Ctrl+F5 a také `dotnet run`.

### Bez složky {#no-folder}

Když není otevřená žádná složka nebo je otevřené řešení, klikněte pravým tlačítkem v editoru a zvolte **Ladit aplikaci založenou na souboru** nebo **Spustit aplikaci založenou na souboru**.

## Vyzkoušení několika řádků {#interactive}

**Zobrazení > C# Interactive** a **Zobrazení > F# Interactive** otevřou okno, které spouští kód, jak ho zadáváte. Můžete také zůstat ve svém souboru: stiskněte **Alt+Enter** a řádek s kurzorem se spustí v okně. Dalším stisknutím spustíte následující řádek.

```text
> var a = 20;
> a + 1
21
```

Příkazy popisuje stránka [C# Interactive a F# Interactive](../manual/interactive.md).

## Co použít {#choose}

| Chcete | Použijte |
|---|---|
| Vyzkoušet výraz nebo několik řádků | C# nebo F# Interactive |
| Napsat malý program a zastavit se na zarážkách | Jeden soubor `.cs` a F5 |
| Pracovat s několika soubory, testy nebo uživatelským rozhraním | [Projekt](../manual/first-project.md) |

Když soubor přeroste sám sebe, zvolte **Sestavení > Převést aplikaci založenou na souboru na projekt**. OpenDevelop zapíše projekt do složky vedle souboru a soubor ponechá.

## Dobré vědět {#good-to-know}

- C# Interactive nezná váš projekt ani jeho balíčky.
- F# má interaktivní okno, ale jeden soubor F# se klávesou F5 nespustí.
- Výše uvedený program jsem vyzkoušel se zarážkou a argumentem a obě interaktivní okna v macOS s čipem Apple prostřednictvím automatizace IDE. Windows a Linux jsem nezkoušel.

Podrobnosti najdete v příručce v části [Aplikace C# založené na souboru](../manual/projects.md#file-based-apps). Další krok: [nainstalujte OpenDevelop](../manual/installation.md).
