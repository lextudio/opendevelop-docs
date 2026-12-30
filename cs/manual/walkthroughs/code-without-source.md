<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Nahlédněte do kódu bez zdrojového textu

Přečtěte si, jak knihovna funguje, a vstupte do ní ladicím programem.

Toto je průvodce **Nahlédněte do kódu bez zdrojového textu** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte program {#create}

Vytvořte konzolový program a nahraďte text souboru Program.cs (Program.vb) těmito řádky:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Otevřete kód knihovny {#open}

Podržte Ctrl a klikněte na Join. OpenDevelop převede zkompilovanou knihovnu .NET zpět do C# a otevře metodu. Karta má zámek: tento kód můžete číst, ale ne měnit. Knihovna je velká, takže poprvé to chvíli trvá.

Potom tento krok označte jako hotový.

## 3. Rozhlédněte se v ní {#browse}

Panel „Projekty“ ukazuje knihovnu jako projekt jen pro čtení s jejími obory názvů a typy. „Přejít k definici“ a „Najít odkazy“ v ní fungují jako ve vašem vlastním kódu. Klikněte pravým tlačítkem na metodu a vyberte „Zobrazit IL“, abyste viděli, co počítač spouští.

Potom tento krok označte jako hotový.

## 4. Povolte krokování do knihoven {#justmycode}

Otevřete Nástroje > Možnosti > Ladění a vypněte „Při krokování používat funkci Pouze můj kód“. Tato možnost drží ladicí program ve vašem vlastním kódu, proto ji potom zase zapněte.

Potom tento krok označte jako hotový.

## 5. Vstupte do knihovny {#step}

Kliknutím na okraj vlevo od řádku s Join nastavte zarážku a stiskněte F5. Až se program zastaví, F11 vstoupí do knihovny a Shift+F11 se vrátí zpět. První krok do knihovny může trvat minutu i déle.

## 6. Otevřete libovolný soubor .NET {#assembly}

Vyberte soubor .dll, .exe nebo balíček NuGet. Řešení není potřeba. „Uložit jako projekt C#“ v místní nabídce zapíše celý kód do složky.

Tlačítko v IDE: **Otevřít sestavení**

## Další informace {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Ladění](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
