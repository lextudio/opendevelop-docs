# Záložky

Záložka označuje řádek, ke kterému se chcete vrátit. Panel **Záložky** je uvádí všechny a jeho tlačítka přecházejí od jedné k další.

Tyto kroky byly vyzkoušeny v macOS v OpenDevelopu 5.9.8 s ukázkou TipCalculator ze stránky [Váš první program s OpenAvalon](../ui-framework/first-program.md). Kde se v textu píše 6.0, vyzkoušel jsem to znovu v testovací verzi 6.0.0.

## Nastavení záložky {#set-a-bookmark}

Umístěte kurzor na řádek a stiskněte Ctrl+K, Ctrl+K, nebo zvolte **Hledat > Přepnout záložku**. V okraji vlevo od čísla řádku se objeví ikona záložky. Dalším stisknutím těchto dvou kláves na stejném řádku ji odstraníte.

![Dvě záložky v Tip.cs a panel Záložky](../../manual/images/bookmarks.png)

V testu byly záložky nastaveny na řádcích 10 a 21 souboru `Tip.cs` pomocí Ctrl+M, klávesy verze 6.0.0. Ikona se zobrazila na řádku 10 a panel **Záložky** uváděl `Tip.cs @line 10` a `Tip.cs @line 21`.

## Panel Záložky {#the-bookmarks-pad}

Panel se otevírá z položky **Nástroje** nabídky Okno. Jeho panel nástrojů má pět tlačítek, zleva doprava:

| Tlačítko | Co dělá |
|---|---|
| Nastaví nebo odstraní záložku na aktuálním řádku | Totéž co Ctrl+K, Ctrl+K. |
| Vrátí se na předchozí záložku | Přesune kurzor na předchozí záložku. |
| Přejde na další záložku | Přesune kurzor na další záložku. |
| Odstranit záložku | Odstraní vybranou záložku. |
| Odstranit všechny záložky ve všech vyrovnávacích pamětech | Odstraní všechny záložky ve všech otevřených souborech. |

S kurzorem na řádku 1 ho **Přejde na další záložku** přesunulo na řádek 10 a potom na řádek 21 a **Vrátí se na předchozí záložku** ho přesunulo zpět na řádek 10. Stavový řádek ukazoval řádek. **Odstranit záložku** odstranilo vybranou záložku a druhou ponechalo. **Odstranit všechny záložky ve všech vyrovnávacích pamětech** seznam vyprázdnilo. Tato klávesa na řádku, který už záložku má, ji odstranila.

Když jsem ve verzi 6.0 přidal na začátek souboru tři řádky, ikona v okraji se posunula dolů spolu se svým řádkem. Panel **Záložky** se přizpůsobil: záložky, které byly na řádcích 12 a 21, byly po úpravě uvedeny jako `@line 15` a `@line 24`. Ve verzi 5.9.8 si panel ponechával stará čísla řádků. V testu panel uváděl pozdější řádek jako první, `@line 21` před `@line 12` a `@line 24` před `@line 15`. Dvojité kliknutí na položku v panelu po takové úpravě vyzkoušeno nebylo.

Nabídka **Hledat** má stejné příkazy: **Přepnout záložku**, **Předchozí záložka**, **Další záložka** a **Odstranit všechny záložky**. Ve výchozím schématu kláves verze 6.0.1 je předchozí záložka Ctrl+K, Ctrl+P a další Ctrl+K, Ctrl+N. Tyto dvě klávesy jsem nevyzkoušel.
