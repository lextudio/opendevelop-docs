# Překlad souborů .resx

Překlady upravují překlady aplikace. Otevřou soubor kultury, například `Text.fr.resx`, který je vedle souboru s původními texty `Text.resx`. Zvolte kartu souboru **Překlady**. Upravují také soubory gettext `.po`.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Přeložte program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Co zobrazují {#what-it-shows}

Každý řádek je jeden text s originálem, vaším překladem a stavem. Text bez překladu je **Nepřeloženo**.

Překlady také kontrolují překlady: porušené zástupné symboly, například ztracené `{0}`, slova glosáře a překlady, které se navzájem liší. Uchovávají stav kontroly, po náhledu nahrazují text, vedle originálu zobrazují pro porovnání jiný jazyk a umějí přeložit chybějící položky pomocí agenta, kterého jste vybrali v [Chatu](chat.md). Překlad odesílá texty službě tohoto agenta. Strojové překlady si před vydáním přečtěte.

## Co bylo vyzkoušeno {#what-was-tried}

V macOS na čipu Apple s testovací verzí 6.0.0 prostřednictvím automatizace IDE: francouzský soubor s jedním ze dvou textů přeloženým se tak započítal, ztracené `{0}` bylo nahlášeno a Překlady naplánovaly překlad chybějícího textu. Překlad jsem nespustil. Funkce glosáře, kontroly, nahrazování a referenčního jazyka vyzkoušeny nebyly, ani Windows a Linux.
