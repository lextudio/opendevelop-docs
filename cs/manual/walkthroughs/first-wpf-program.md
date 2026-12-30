<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Váš první program WPF

Navrhněte okno, nechte tlačítko něco udělat a odlaďte ho.

Toto je průvodce **Váš první program WPF** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali.

## 1. Vytvořte projekt WPF {#create}

Vyberte aplikaci WPF, zadejte název a vytvořte řešení. „OpenAvalon WPF Application“ běží ve Windows, macOS i Linuxu.

Tlačítko v IDE: **Nové řešení**

## 2. Navrhněte okno {#design}

Otevřete MainWindow.xaml. Přetáhněte Button z panelu „Panel nástrojů“ do okna a změňte jeho Content v panelu „Vlastnosti“.

## 3. Nechte tlačítko něco udělat {#code}

Dvakrát klikněte na tlačítko v návrháři. Editor otevře jeho obsluhu Click. Napište do ní tento řádek:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Spusťte program {#run}

Stiskněte F5 a v okně, které se otevře, klikněte na své tlačítko.

Tlačítko v IDE: **Spustit ladění**

## 5. Zastavte se na zarážce {#breakpoint}

Kliknutím na okraj vlevo od řádku s MessageBox.Show nastavte zarážku. Stiskněte F5 a znovu klikněte na tlačítko: program se na tomto řádku zastaví. F5 pokračuje, F10 přejde na další řádek.

## Další informace {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
