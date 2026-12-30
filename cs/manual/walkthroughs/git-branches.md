<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Slučujte větve v Gitu

Pracujte na dvou větvích, slučte je a vyřešte konflikt.

Toto je průvodce **Slučujte větve v Gitu** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Otevřete repozitář na zkoušku {#open}

Otevřete řešení v repozitáři Git, ve kterém můžete zkoušet a kde je všechno uložené v commitech. Průvodce „Uchovávejte verze pomocí Gitu“ ukazuje, jak ho vytvořit.

## 2. Vytvořte větev {#branch}

Klikněte pravým tlačítkem na nejnovější commit, vyberte „Vytvořit větev“ a pojmenujte větev idea. OpenDevelop v grafu ukazuje, na které větvi jste.

Tlačítko v IDE: **Otevřít Git Workbench**

## 3. Vytvořte commit ve větvi {#first}

Ujistěte se, že je idea aktuální větev: pokud není, dvakrát klikněte v grafu na její název. Změňte jeden řádek souboru, uložte ho a v panelu „Změny Git“ vytvořte commit.

Potom tento krok označte jako hotový.

## 4. Změňte stejný řádek v hlavní větvi {#second}

V grafu dvakrát klikněte na název hlavní větve. Soubor má zase svůj starý text. Změňte stejný řádek jinak, uložte ho a vytvořte commit.

Potom tento krok označte jako hotový.

## 5. Sloučení {#merge}

V grafu klikněte pravým tlačítkem na idea a vyberte „Sloučit do aktuální větve“. Obě větve změnily stejný řádek, takže Git nemůže rozhodnout a panel „Změny Git“ ukáže konflikt. „Přerušit“ by vás vrátilo tam, kde jste byli.

Potom tento krok označte jako hotový.

## 6. Vyřešte konflikt {#resolve}

V panelu „Změny Git“ dvakrát klikněte na soubor. Nahoře jsou obě verze a dole je výsledek. Zvolte „Levá“, „Pravá“ nebo „Obě“, nebo řádek napište sami. Potom zvolte „Označit jako vyřešené“ a v panelu „Změny Git“ „Pokračovat“.

Potom tento krok označte jako hotový.

## 7. Podívejte se na výsledek {#look}

Graf ukazuje, jak se obě větve spojují. Větev idea už nepotřebujete: klikněte pravým tlačítkem na její název a smažte ji. Vaše commity zůstanou.

Tlačítko v IDE: **Otevřít Git Workbench**

## Další informace {#read-more}

- [Git](../../../manual/git.md)
