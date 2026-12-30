<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Váš první konzolový program

Napište hru, ve které se hádá číslo, zahrajte si ji a podívejte se dovnitř.

Toto je průvodce **Váš první konzolový program** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali.

## 1. Vytvořte konzolový program {#create}

Vyberte „Konzolová aplikace“ (Console App), zadejte název a vytvořte řešení.

Tlačítko v IDE: **Nové řešení**

## 2. Napište hru {#write}

Otevřete Program.cs z panelu „Projekty“ a nahraďte jeho text těmito řádky:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Číslo od 1 do 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Příliš malé" : guess > secret ? "Příliš velké" : "Správně!");
}
```

## 3. Spusťte program {#run}

Stiskněte F5. Program se v panelu „Terminál“ zeptá na číslo. Klikněte tam, napište číslo a stiskněte Enter, dokud nebude správné.

Tlačítko v IDE: **Spustit ladění**

## 4. Zastavte se na zarážce {#breakpoint}

Kliknutím na okraj vlevo od řádku s int.TryParse nastavte zarážku a stiskněte F5. Program se na tomto řádku zastaví. Ukažte na secret a budete znát číslo dřív, než začnete hádat. F5 pokračuje, F10 přejde na další řádek.

## Další informace {#read-more}

- [Váš první projekt](../first-project.md)
- [Ladění](../debugging.md)
