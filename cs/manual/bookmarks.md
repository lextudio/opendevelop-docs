# Záložky

Záložka označuje řádek, ke kterému se chcete vrátit. Panel **Záložky** je uvádí všechny a jeho tlačítka přecházejí od jedné k další.

Tyto kroky byly vyzkoušeny v macOS v OpenDevelopu 5.9.8 s ukázkou TipCalculator ze stránky [Váš první program s OpenAvalon](../ui-framework/first-program.md). Kde se v textu píše 6.0, vyzkoušel jsem to znovu v testovací verzi 6.0.0.

## Nastavení záložky {#set-a-bookmark}

Umístěte kurzor na řádek a stiskněte Ctrl+M, nebo zvolte **Hledat > Přepnout záložku**. V okraji vlevo od čísla řádku se objeví ikona záložky. Dalším stisknutím Ctrl+M na stejném řádku ji odstraníte.

![Dvě záložky v Tip.cs a panel Záložky](../../manual/images/bookmarks.png)

V testu byly záložky nastaveny pomocí Ctrl+M na řádcích 10 a 21 souboru `Tip.cs`. Ikona se zobrazila na řádku 10 a panel **Záložky** uváděl `Tip.cs @line 10` a `Tip.cs @line 21`.

## Panel Záložky {#the-bookmarks-pad}

Panel se otevírá z položky **Nástroje** nabídky Okno. Jeho panel nástrojů má pět tlačítek, zleva doprava:

| Tlačítko | Co dělá |
|---|---|
| Nastaví nebo odstraní záložku na aktuálním řádku | Totéž co Ctrl+M. |
| Vrátí se na předchozí záložku | Přesune kurzor na předchozí záložku. |
| Přejde na další záložku | Přesune kurzor na další záložku. |
| Odstranit záložku | Odstraní vybranou záložku. |
| Odstranit všechny záložky ve všech souborech | Odstraní všechny záložky ve všech otevřených souborech. |

S kurzorem na řádku 1 ho **Přejde na další záložku** přesunulo na řádek 10 a potom na řádek 21 a **Vrátí se na předchozí záložku** ho přesunulo zpět na řádek 10. Stavový řádek ukazoval řádek. **Odstranit záložku** odstranilo vybranou záložku a druhou ponechalo. **Odstranit všechny záložky ve všech souborech** seznam vyprázdnilo. Ctrl+M na řádku, který už záložku má, ji odstranilo.

Když jsem ve verzi 6.0 přidal na začátek souboru tři řádky, ikona v okraji se posunula dolů spolu se svým řádkem. Panel **Záložky** se přizpůsobil: záložky, které byly na řádcích 12 a 21, byly po úpravě uvedeny jako `@line 15` a `@line 24`. Ve verzi 5.9.8 si panel ponechával stará čísla řádků. V testu panel uváděl pozdější řádek jako první, `@line 21` před `@line 12` a `@line 24` před `@line 15`. Dvojité kliknutí na položku v panelu po takové úpravě vyzkoušeno nebylo.

Nabídka **Hledat** má stejné příkazy: **Přepnout záložku**, **Předchozí záložka**, **Další záložka** a **Odstranit všechny záložky**. Nabídka u předchozí a další záložky ukazuje Ctrl+čárka a Ctrl+tečka. Ve verzi 6.0 jsem z testovacího nástroje poslal dvakrát Ctrl+tečku a jednou Ctrl+čárku jako stisky kláves s kurzorem na řádku se záložkou a s další záložkou pod ním. Kurzor se na druhou záložku nepřesunul; do souboru se vepsaly znaky `.` a `,`. Nemohu říct, zda klávesy fungují na skutečné klávesnici, protože testovací nástroj je nemusí posílat stejně jako klávesnice.
