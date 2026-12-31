# Nabídky a panely nástrojů

Panely nástrojů můžete zobrazovat a skrývat, vytvářet vlastní a měnit, co je v nabídkách a na panelech nástrojů. To je novinka OpenDevelopu 6.0.1. Týká se desktopové verze; webová verze, verze pro Android a verze pro iPad to nemají.

## Otevření okna Přizpůsobit {#open}

Jsou tři způsoby:

- Zvolte **Nástroje > Přizpůsobit...**.
- Klikněte pravým tlačítkem na panel nástrojů nebo řádek nabídek a zvolte **Přizpůsobit...**.
- Klikněte na šipku na konci panelu nástrojů hlavního okna, zvolte **Přidat nebo odebrat tlačítka** a potom **Přizpůsobit...**.

Změna se provede okamžitě, takže žádné **Zrušit** není. Okno zavřete tlačítkem **Zavřít**.

## Zobrazení, skrytí a přidání panelů nástrojů {#toolbars}

Karta **Panely nástrojů** uvádí panely nástrojů. Zaškrtávací políčko panelu ho zobrazí nebo skryje.

- **Nový...** vytvoří váš vlastní panel nástrojů.
- **Přejmenovat...** a **Odstranit** jsou pro vaše vlastní panely nástrojů.
- **Obnovit** vrátí panel nástrojů IDE, který jste změnili. Nejdřív se zeptá.

Panely nástrojů v panelech v tomto seznamu nejsou a nemůžete je měnit.

## Změna nabídek a panelů nástrojů {#commands}

Na kartě **Příkazy** zvolte, co chcete měnit: **Řádek nabídek** s řádkem nabídek nebo některou z jeho podnabídek, nebo **Panel nástrojů** s panelem nástrojů. Seznam ukazuje, co v něm je.

| Tlačítko | Co dělá |
|---|---|
| **Přidat příkaz...** | Vloží příkaz před vybranou položku. Vyberte ho z kategorie nebo ho vyhledejte. |
| **Odstranit** | Vyjme vybranou položku. |
| **Posunout nahoru**, **Posunout dolů** | Přesune vybranou položku. |
| **Začátek skupiny** | Vloží před vybranou položku oddělovací čáru nebo ji odstraní. |
| **Obnovit vše** | Vrátí všechny nabídky a panely nástrojů a odstraní vaše vlastní panely. Nejdřív se zeptá. |

Vybranou položku vyjme také klávesa Delete a Alt se šipkou nahoru nebo dolů ji přesune.

Můžete přidávat příkazy hlavní nabídky, panelů nástrojů hlavního okna a oken nástrojů. Příkazy kontextových nabídek se nenabízejí.

Příkaz, který vyjmete z nabídky nebo panelu nástrojů, si ponechá klávesovou zkratku. Zkratky změníte volbou **Klávesnice...**, která otevře **Nástroje > Možnosti > Klávesnice**. Viz [Klávesové zkratky](shortcuts.md).

## Tlačítka jednoho panelu nástrojů {#add-or-remove-buttons}

Chcete-li rychle změnit jeden panel nástrojů, klikněte na šipku na jeho konci a zvolte **Přidat nebo odebrat tlačítka**. Zaškrtnutí ukazuje, co na panelu je. Seznam zůstane otevřený, takže můžete změnit několik tlačítek.

## Přesunutí panelu nástrojů {#move}

Panel nástrojů přetáhněte za úchyt na jeho levém konci. Můžete ho umístit kamkoli v řádku, i na první místo, nebo do vlastního řádku.

## Když je všechno skryté {#get-back}

Klikněte pravým tlačítkem na řádek nabídek a zvolte **Přizpůsobit...**. Funguje to i tehdy, když jsou skryté všechny panely nástrojů a všechny nabídky jsou prázdné.

## Kde se změny ukládají {#where}

Vaše změny jsou v souboru `CommandBars.xml` ve [složce nastavení](windows.md#where-layouts-are-stored). Obsahuje jen to, co se liší od IDE v původní podobě, takže pozdější verze může přidat vlastní příkazy.
