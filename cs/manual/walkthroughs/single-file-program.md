<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# C# v jednom souboru

Napište, spusťte a laďte program bez projektu.

Toto je průvodce **C# v jednom souboru** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte soubor {#create}

Vyberte „C# File-Based App“ a uložte soubor jako hello.cs do prázdné složky.

Tlačítko v IDE: **Nový soubor**

## 2. Napište program {#write}

Nahraďte text souboru těmito řádky a uložte ho:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Spusťte ho {#run}

Klikněte v editoru pravým tlačítkem a vyberte „Spustit aplikaci založenou na souboru“, nebo použijte toto tlačítko. Výstup najdete v panelu „Terminál“.

Tlačítko v IDE: **Spustit aplikaci založenou na souboru**

## 4. Zastavte se na zarážce {#breakpoint}

Kliknutím na okraj vlevo od řádku s Console.WriteLine nastavte zarážku a potom tímto tlačítkem spusťte ladicí program. Až se program zastaví, podívejte se na i a name v panelu „Lokální proměnné“ (Zobrazení > Ladění > Lokální proměnné). F10 přejde na další řádek, F5 pokračuje.

Tlačítko v IDE: **Ladit aplikaci založenou na souboru**

## 5. Předejte mu argument {#arguments}

Vyberte Ladění > Nastavení spuštění aplikace založené na souboru. V souboru, který se otevře, nastavte argumenty, uložte ho a spusťte program znovu:

```json
"commandLineArgs": "Ada"
```

## 6. Použijte balíček NuGet {#package}

Na začátek souboru hello.cs vložte tyto dva řádky:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Na konec přidejte tento řádek a spusťte program znovu:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Převeďte ho na projekt {#convert}

Až program přeroste jeden soubor, toto tlačítko zapíše projekt do složky vedle něj. Váš soubor zůstane, jak je.

Tlačítko v IDE: **Převést aplikaci založenou na souboru na projekt**

## Další informace {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projekty a řešení](../projects.md#file-based-apps)
