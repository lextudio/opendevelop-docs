<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Pracujte s několika projekty

Dejte kód do vlastní knihovny a použijte ho ve svém programu.

Toto je průvodce **Pracujte s několika projekty** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte program {#create}

Vyberte „Konzolová aplikace“ (Console App), zadejte název a vytvořte řešení.

Tlačítko v IDE: **Nové řešení**

## 2. Přidejte knihovnu tříd {#library}

V panelu „Projekty“ klikněte pravým tlačítkem na řešení a vyberte Přidat > Nový projekt. Vyberte „Knihovna tříd“ (Class Library) a pojmenujte projekt Greetings. Jeho verze .NET nesmí být novější než verze programu.

Potom tento krok označte jako hotový.

## 3. Napište v ní třídu {#class}

Otevřete soubor Class1.cs (Class1.vb) projektu Greetings a nahraďte jeho text těmito řádky:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

Díky public ji vidí i ostatní projekty.

Potom tento krok označte jako hotový.

## 4. Přidejte odkaz {#reference}

Klikněte pravým tlačítkem na projekt svého programu a vyberte „Přidat odkaz“. Na kartě „Projekty“ zaškrtněte políčko u Greetings a zvolte „Přidat“.

Potom tento krok označte jako hotový.

## 5. Použijte knihovnu {#use}

Nahraďte text souboru Program.cs (Program.vb) těmito řádky:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Potom tento krok označte jako hotový.

## 6. Spusťte program {#run}

Stiskněte F5. OpenDevelop nejdřív sestaví Greetings, protože na něj program odkazuje, a potom program spustí. Chcete-li spustit jiný projekt, klikněte na něj pravým tlačítkem a vyberte „Nastavit jako Spouštěný projekt“.

Tlačítko v IDE: **Spustit ladění**

## Další informace {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projekty a řešení](../projects.md)
