# Nabídky a panely nástrojů

Panely nástrojů můžete zobrazovat a skrývat, vytvářet vlastní a měnit, co je v nabídkách, na panelech nástrojů a v místních nabídkách. To je novinka OpenDevelopu 6.0.1. Týká se desktopové verze; webová verze, verze pro Android a verze pro iPad to nemají.

## Otevření okna Přizpůsobit {#open}

Jsou tři způsoby:

- Zvolte **Nástroje > Přizpůsobit...**.
- Klikněte pravým tlačítkem na panel nástrojů nebo řádek nabídek a zvolte **Přizpůsobit...**.
- Klikněte na šipku na konci panelu nástrojů hlavního okna, zvolte **Přidat nebo odebrat tlačítka** a potom **Přizpůsobit...**.

Pomocí klávesnice přejdete klávesou Alt na řádek nabídek a potom stisknete Shift+F10 nebo klávesu místní nabídky. Otevře se seznam panelů nástrojů.

Změna se provede okamžitě, takže žádné **Zrušit** není. Okno zavřete tlačítkem **Zavřít**.

## Zobrazení, skrytí a přidání panelů nástrojů {#toolbars}

Karta **Panely nástrojů** uvádí panely nástrojů. Zaškrtávací políčko panelu ho zobrazí nebo skryje.

- **Nový...** vytvoří váš vlastní panel nástrojů.
- **Přejmenovat...** a **Odstranit** jsou pro vaše vlastní panely nástrojů.
- **Obnovit** vrátí panel nástrojů IDE, který jste změnili. Nejdřív se zeptá.

Panely nástrojů v panelech v tomto seznamu nejsou a nemůžete je měnit.

## Změna nabídek a panelů nástrojů {#commands}

Na kartě **Příkazy** zvolte, co chcete měnit: **Řádek nabídek** s řádkem nabídek nebo některou z jeho podnabídek, **Panel nástrojů** s panelem nástrojů, nebo **Místní nabídka** s místní nabídkou. Seznam ukazuje, co v něm je.

| Tlačítko | Co dělá |
|---|---|
| **Přidat příkaz...** | Vloží příkaz před vybranou položku. Vyberte ho z kategorie nebo ho vyhledejte. |
| **Odstranit** | Vyjme vybranou položku. |
| **Posunout nahoru**, **Posunout dolů** | Přesune vybranou položku. |
| **Začátek skupiny** | Vloží před vybranou položku oddělovací čáru nebo ji odstraní. |
| **Změnit výběr** | Změní název nebo vzhled vybrané položky. Viz [níže](#modify). |
| **Obnovit vše** | Vrátí všechny nabídky a panely nástrojů a odstraní vaše vlastní panely. Nejdřív se zeptá. |

Vybranou položku vyjme také klávesa Delete a Alt se šipkou nahoru nebo dolů ji přesune.

Můžete přidávat příkazy hlavní nabídky, panelů nástrojů hlavního okna a oken nástrojů. Příkaz, který existuje jen v místní nabídce, lze přidat jen do této nabídky.

Podnabídka nebo seznam, které vyjmete, se vrátí jen pomocí **Obnovit vše**.

Příkaz, který vyjmete z nabídky nebo panelu nástrojů, si ponechá klávesovou zkratku. Zkratky změníte volbou **Klávesnice...**, která otevře **Nástroje > Možnosti > Klávesnice**. Viz [Klávesové zkratky](shortcuts.md).

### Místní nabídky {#context-menus}

Seznam místních nabídek obsahuje nabídky textového editoru, karet dokumentů, jednotlivých druhů položek na panelu **Projekty**, panelu **Výstup**, panelu **Seznam chyb** a dalších panelů včetně jejich podnabídek. Položky můžete přidávat, odebírat, přesouvat a seskupovat stejně jako v řádku nabídek. Místní nabídky panelu **Vlákna**, popisků ladicího programu a návrháře Windows Forms v seznamu nejsou.

Jiné otevřené okno IDE ukáže změnu po restartu nebo poté, co v něm příště něco změníte.

### Názvy a vzhled {#modify}

Vyberte položku a stiskněte **Změnit výběr**:

- **Název...** dá položce jiný název. Znak `&` v názvu označuje písmeno, které je jejím přístupovým klíčem.
- **Výchozí styl**, **Pouze text (vždy)**, **Pouze text (v nabídkách)** a **Obrázek a text** určují, co se zobrazí. Nabídka má pouze název.
- **Obnovit** vrátí název a vzhled.

Obrázek položky změnit nelze.

## Tlačítka jednoho panelu nástrojů {#add-or-remove-buttons}

Chcete-li rychle změnit jeden panel nástrojů, klikněte na šipku na jeho konci a zvolte **Přidat nebo odebrat tlačítka**. Zaškrtnutí ukazuje, co na panelu je. Seznam zůstane otevřený, takže můžete změnit několik tlačítek.

## Přesunutí panelu nástrojů {#move}

Panel nástrojů přetáhněte za úchyt na jeho levém konci. Můžete ho umístit kamkoli v řádku, i na první místo, nebo do vlastního řádku.

## Když je všechno skryté {#get-back}

Klikněte pravým tlačítkem na řádek nabídek a zvolte **Přizpůsobit...**. Funguje to i tehdy, když jsou skryté všechny panely nástrojů a všechny nabídky jsou prázdné.

## Kde se změny ukládají {#where}

Vaše změny jsou v souboru `CommandBars.xml` ve [složce nastavení](windows.md#where-layouts-are-stored). Obsahuje jen to, co se liší od IDE v původní podobě, takže pozdější verze může přidat vlastní příkazy.
