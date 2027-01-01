<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Spusťte program WPF nebo Windows Forms v každém systému

Převeďte program z WPF nebo Windows Forms od Microsoftu na OpenAvalon. U mnoha programů stačí jeden řádek.

Toto je průvodce **Spusťte program WPF nebo Windows Forms v každém systému** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Připravte program {#prepare}

Uložte svou práci jako commit, abyste se mohli vrátit. Projekt musí být ve stylu SDK a cílit na .NET 10 nebo .NET 11. Starší program nejdřív převeďte na novější verzi ve Windows a ověřte, že stále funguje. Potom tento krok označte jako hotový.

## 2. Změňte jeden řádek {#line}

Otevřete řešení. V panelu „Projekty“ klikněte pravým tlačítkem na projekt a vyberte „Upravit soubor projektu“. První řádek nahraďte tímto, nic jiného neměňte a soubor uložte:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.245">
```

## 3. Sestavte program {#build}

Stiskněte Ctrl+Shift+B. První sestavení stáhne OpenAvalon. Vaše XAML i kód zůstanou, jak jsou. Pokud sestavení ohlásí chybu, vyhledejte ji v příručce z posledního kroku. Potom tento krok označte jako hotový.

## 4. Podívejte se na návrh {#design}

Otevřete okno nebo formulář. Návrhové zobrazení ho ukáže, a to i v macOS a Linuxu. Potom tento krok označte jako hotový.

## 5. Spusťte program {#run}

Stiskněte F5 a vyzkoušejte každé okno. Pokud můžete, vyzkoušejte program i v druhém systému.

Tlačítko v IDE: **Spustit ladění**

## 6. Pokračujte dál {#more}

Příručka uvádí, co vyžaduje víc práce, například přímá volání Windows a ovládací prvky jiných firem.

[Otevřít příručku](../../ui-framework/migrating.md)

## Další informace {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
