<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Napište jednoduchý doplněk

Přidejte do nabídky Nástroje v OpenDevelopu vlastní příkaz.

Toto je průvodce **Napište jednoduchý doplněk** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte projekt doplňku {#create}

Vyberte „OpenDevelop Extension“, zadejte název a vytvořte řešení.

Tlačítko v IDE: **Nové řešení**

## 2. Prohlédněte si příkaz {#look}

Otevřete HelloCommand.cs z panelu „Projekty“. \[Contribution\] říká sestavení, že třída do IDE něco přidává. CommandConfiguration obsahuje název příkazu a jeho nabídku. ExecuteCommandAsync se spustí, když ho uživatel vybere.

## 3. Změňte zprávu {#change}

V ExecuteCommandAsync nahraďte "Hello from" vlastním textem.

## 4. Vyzkoušejte doplněk {#run}

Stiskněte F5. Spustí se druhý OpenDevelop s vaším doplňkem a s vlastním nastavením. Vyberte svůj příkaz v jeho nabídce Nástroje.

Tlačítko v IDE: **Spustit ladění**

## 5. Laďte doplněk {#breakpoint}

Kliknutím na okraj vlevo od řádku, který začíná na "string document", nastavte zarážku a ve druhém OpenDevelopu znovu vyberte svůj příkaz. První ukáže, kde se zastavil.

## 6. Pokračujte dál {#more}

Příručka ukazuje, jak přidat okna nástrojů, možnosti, funkce editoru a texty v několika jazycích a jak doplněk publikovat.

[Otevřít příručku](../../../extensibility/getting-started.md)
