<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Naučte se Visual Basic

Napište malý program, sledujte ho při práci a dalšímu dejte okno.

Toto je průvodce **Naučte se Visual Basic** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali.

## 1. Vytvořte konzolový program {#create}

Vyberte „Konzolová aplikace“ (Console App), nastavte jazyk na VB, zadejte název a vytvořte řešení.

Tlačítko v IDE: **Nové řešení**

## 2. Napište první řádky {#write}

Otevřete Program.vb z panelu „Projekty“ a nahraďte jeho text těmito řádky:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Spusťte program {#run}

Stiskněte F5. Program se v panelu „Terminál“ zeptá na vaše jméno. Klikněte tam, napište jméno a stiskněte Enter.

Tlačítko v IDE: **Spustit ladění**

## 4. Něco zopakujte {#loop}

Nad End Sub přidejte cyklus a znovu stiskněte F5:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Změňte 3 na jiné číslo a podívejte se, co se stane. Potom tento krok označte jako hotový.

## 5. Sledujte program při práci {#breakpoint}

Kliknutím na okraj vlevo od řádku v cyklu nastavte zarážku a stiskněte F5. Program se tam zastaví. Ukažte na i nebo name, abyste viděli hodnotu, a stisknutím F5 pokračujte.

## 6. Vytvořte program s oknem {#window}

Zastavte program klávesami Shift+F5. Potom vytvořte další řešení: vyberte „OpenAvalon Windows Forms App“ a jazyk VB. Běží ve Windows, macOS i Linuxu.

Tlačítko v IDE: **Nové řešení**

## 7. Nechte tlačítko něco udělat {#button}

Otevřete Form1.vb a přetáhněte Button z panelu „Panel nástrojů“ na formulář. Dvakrát na něj klikněte: editor otevře metodu pro jeho kliknutí. Napište tento řádek nad End Sub, stiskněte F5 a klikněte na své tlačítko:

```vb
        MessageBox.Show("Hello!")
```

## 8. Učte se dál {#more}

Manuál říká víc o Visual Basicu s WPF a Windows Forms.

[Otevřít manuál](../../../manual/vb-fsharp-desktop.md)

## Další informace {#read-more}

- [Váš první projekt](../first-project.md)
