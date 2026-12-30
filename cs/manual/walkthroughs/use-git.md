<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Uchovávejte verze pomocí Gitu

Podívejte se, co jste změnili, uložte to jako commit a znovu to najděte v historii.

Toto je průvodce **Uchovávejte verze pomocí Gitu** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali.

## 1. Otevřete repozitář {#open}

Otevřete řešení, jehož složka je repozitář Git. U nového řešení nejdřív spusťte v panelu „Terminál“ tyto příkazy:

```bash
git init
dotnet new gitignore
```

## 2. Změňte soubor {#change}

Změňte v editoru několik řádků a soubor uložte. Okraj ukazuje, které řádky jsou nové nebo změněné.

## 3. Prohlédněte si změny {#changes}

Panel „Změny Git“ uvádí změněné soubory. Dvojitým kliknutím soubor porovnáte s posledním commitem.

Tlačítko v IDE: **Zobrazit změny Git**

## 4. Vytvořte commit {#commit}

V panelu „Změny Git“ připravte tlačítkem plus soubory, které patří k sobě. Stručně napište, co jste udělali, a zvolte „Commit“. Potom tento krok označte jako hotový.

## 5. Prohlédněte si historii {#history}

Git Workbench zobrazuje všechny commity a větve. Vyberte commit a uvidíte, co změnil.

Tlačítko v IDE: **Otevřít Git Workbench**

## 6. Pracujte ve větvi {#branch}

Ve větvi můžete něco vyzkoušet, aniž byste zasáhli do hlavní verze. V Git Workbench klikněte pravým tlačítkem na nejnovější commit a vytvořte větev. Do jiné větve se vrátíte dvojitým kliknutím na její název. Potom tento krok označte jako hotový.

## Další informace {#read-more}

- [Git](../../../manual/git.md)
