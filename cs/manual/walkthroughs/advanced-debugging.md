<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Pokročilé ladění

Podmínky, protokolovací body, výjimky, vlákna, Hot Reload a další.

Toto je průvodce **Pokročilé ladění** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Připravte si program {#prepare}

Vytvořte konzolový program v C# a nahraďte text souboru Program.cs těmito řádky:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Zastavujte jen tehdy, když na tom záleží {#condition}

Kliknutím na okraj vlevo od řádku s total += Square(i) nastavte zarážku a potom na ni klikněte pravým tlačítkem. Vyberte „Podmíněná“, zadejte i == 50 a stiskněte F5. Program se zastaví jen v 50. kole.

## 3. Zkoumejte a měňte hodnoty {#inspect}

Umístěte kurzor na total a stiskněte Shift+F9. „Rychlé kukátko“ ukáže jeho hodnotu a vyhodnotí i výrazy, jako je total / i. V panelu „Lokální proměnné“ (Zobrazení > Ladění > Lokální proměnné) můžete dát i jinou hodnotu a program s ní bude pokračovat.

## 4. Krokujte, kam chcete {#step}

F11 vstoupí do Square, Shift+F11 se z něj vrátí a F10 volání přeskočí. Kliknutím pravým tlačítkem na řádek a volbou „Spustit po kurzor“ se tam dostanete najednou, volbou „Nastavit aktuální příkaz“ budete pokračovat odtud bez spuštění řádků mezi tím.

## 5. Místo zastavení zapisujte do výstupu {#log}

Klikněte na zarážku pravým tlačítkem, smažte podmínku, vyberte „Protokolovat“ a zadejte tento text:

```text
{i}: {total}
```

Stiskněte F5. Program se nezastaví a panel „Výstup“ ukáže hodnoty z každého kola.

## 6. Zastavujte na výjimkách {#exceptions}

Ladicí program se zastaví na výjimce, kterou nikdo neošetří, a zobrazí kartu s jejím typem a zprávou. Aby se zastavil i na ošetřených, zapněte v Nástroje > Možnosti > Ladění volbu „Pozastavit na ošetřených výjimkách“. Volbou „Vybrat výjimky“ určíte, na kterých.

## 7. Prohlédněte si vlákna a úlohy {#threads}

Když je program pozastavený, v Zobrazení > Ladění jsou k tomu panely: „Paralelní zásobníky“ nakreslí volání všech vláken do jednoho obrázku, „Úlohy“ vypíše nedokončenou asynchronní práci a „Vlákna“ umožní přepnout na vlákno nebo ho zmrazit.

## 8. Měňte kód za běhu {#hot-reload}

Zastavte program a nahraďte řádky nad Square těmito:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Stiskněte F5. Potom změňte n \* n na n + n a vyberte Ladění > Použít změny Hot Reload. Běžící program vypíše nový výsledek.

## 9. Laďte už běžící program {#attach}

Ladění > Připojit k procesu se připojí k běžícímu programu .NET a „Odpojit“ ho nechá běžet dál. Ladění > Uložit výpis jako uloží stav pozastaveného programu do souboru, který později otevře „Ladit výpis paměti“.

## 10. Pokračujte dál {#more}

Manuál popisuje všechna okna a příkazy ladicího programu.

[Otevřít manuál](../debugging.md)
