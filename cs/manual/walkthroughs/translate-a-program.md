<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Přeložte program

Uložte texty programu do vlastního souboru a přeložte je na kartě „Překlady“.

Toto je průvodce **Přeložte program** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte program {#create}

Vyberte Soubor > Nový > Řešení. V okně vyberte „Konzolová aplikace“ (Console App), zadejte název a vytvořte řešení.

## 2. Dejte texty do souboru {#texts}

Klikněte pravým tlačítkem na projekt, vyberte Přidat > Nová položka a vytvořte prázdný soubor prostředků s názvem Text.resx. Otevřete ho jako text a přidejte tyto řádky nad \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Potom tento krok označte jako hotový.

## 3. Přidejte jazyk {#language}

Vytvořte druhý prázdný soubor prostředků s názvem Text.fr.resx. Písmena před .resx určují jazyk; fr je francouzština.

Potom tento krok označte jako hotový.

## 4. Přeložit {#translate}

Otevřete Text.fr.resx a zvolte jeho kartu „Překlady“. Greeting je uvedeno jako „Nepřeloženo“. Vyberte ho, napište překlad a soubor uložte:

```text
Bonjour, {0} !
```

Pokud vynecháte část ve složených závorkách, karta „Překlady“ ohlásí problém.

Potom tento krok označte jako hotový.

## 5. Použijte překlad {#run}

Nahraďte text souboru Program.cs (Program.vb) těmito řádky a stiskněte F5. Program pozdraví francouzsky:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Bez řádku s CurrentUICulture se program řídí jazykem systému.

## 6. Učte se dál {#more}

Překladový projekt ukazuje texty mnoha souborů v jednom seznamu, udržuje jednotné termíny a zaznamenává, kdo text zkontroloval.

[Otevřít manuál](../../../manual/translation-projects.md)

## Další informace {#read-more}

- [Translate .resx files](../../../manual/translator.md)
