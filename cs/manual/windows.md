# Okna, panely a rozložení

Okno IDE tvoří **panely** kolem editoru. Panel Projekty, panel Vlastnosti a panel Výstup jsou panely. **Rozložení** je jejich uspořádání.

Části této stránky vycházejí ze čtení zdrojového kódu OpenDevelopu a v IDE vyzkoušeny nebyly. Tyto části to uvádějí.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Seznamte se s OpenDevelopem](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Zobrazení a skrytí panelu {#show-and-hide-a-pad}

Nabídka **Zobrazení** uvádí panely: Nástroje, Osnova, Seznam chyb, Seznam úkolů, Výstup, Vlastnosti (F4), Projekty, Konzola správy balíčků a Zobrazení miniatur návrháře WPF. Položka **Nástroje** pod ní obsahuje další: Výsledky hledání, Záložky, Zobrazení definice, Testy jednotek a Dotaz XPath. Položka **Ladění** obsahuje panely pro ladění: Zarážky, Zásobník volání, Konzola, Načtené moduly, Lokální proměnné, Vlákna a Sledování. V nabídce Zobrazení jsou také **Terminál**, [C# Interactive a F# Interactive](interactive.md).

Panel, který není otevřený, se v okně nezobrazuje. Zobrazíte ho volbou jeho položky v nabídce Zobrazení. Tlačítko zavření v záhlaví panelu ho znovu skryje. Panel, který jste skryli, se znovu otevře na své straně, například Terminál dole. V novém okně je panel Osnova skrytý na levé straně a panely Výsledky hledání, Záložky a Zobrazení definice jsou skryté dole.

Podle zdrojového kódu má záhlaví panelu tři tlačítka:

- Šipka otevře nabídku s příkazy Float, Detach to window, Dock, Auto hide a Hide. Přesné názvy zkontrolujte na obrazovce.
- Špendlík zapíná a vypíná automatické skrývání. Panel, který se automaticky skrývá, se sbalí k okraji okna.
- Křížek panel zavře.

Panel můžete přetáhnout na jinou stranu okna nebo ho nechat plovoucí. Dokovací knihovna to podporuje a nic v OpenDevelopu to nevypíná; vyzkoušeno to nebylo. Žádný příkaz neobnovuje jeden panel.

V macOS a Linuxu můžete také přetáhnout panel nebo dokument ven do plovoucího okna, přesouvat toto okno za jeho jedinou kartu a znovu ho ukotvit, i do jiného plovoucího okna. V Linuxu s Waylandem program nemůže určovat, kde jeho okna jsou. Plovoucí panel se proto znovu otevře na místě, které zvolí systém; jeho velikost, ukotvení a automatické skrývání zůstanou zachovány.

Když zavřete poslední kartu ve skupině nebo okně, stane se aktivním dokument, který jste používali předtím, takže příkazy nabídky **Okno** zůstanou dostupné.

## Rozložení {#layouts}

Rozložení je uspořádání panelů uložené pod názvem. Rozložení jsou v OpenDevelopu 6.0 v nabídce **Okno**:

| Položka nabídky | Co dělá |
|---|---|
| **Uložit rozložení oken...** | Uloží aktuální uspořádání pod názvem, který napíšete. |
| **Použít rozložení oken** | Podnabídka. Uvádí **Výchozí rozložení**, **Rozložení dekompilátoru** a **Pouze dokumenty** a potom rozložení, která jste uložili. |
| **Spravovat rozložení oken...** | Otevře okno pro vaše uložená rozložení. |
| **Obnovit rozložení oken** | Vrátí standardní uspořádání. |

Od verze 6.0.1, chcete-li po **Pouze dokumenty** nebo uloženém rozložení získat zpět vlastní uspořádání, znovu zvolte zaškrtnuté rozložení. Změny, které jste mezitím v panelech provedli, se ztratí.

Starší seznam na panelu nástrojů, na kterém stálo **Výchozí rozložení**, a položka **&lt;Edit&gt;** s oknem **Edit layouts** v této verzi nejsou.

Tyto kroky byly vyzkoušeny s testovací verzí 6.0.0 v macOS prostřednictvím automatizace IDE, která dělá to, co položky nabídky, bez jejich oken. **Uložit rozložení oken...**, **Spravovat rozložení oken...** ani podnabídku **Použít rozložení oken** jsem myší neotevřel; názvy v podnabídce pocházejí ze seznamu nabídek automatizace:

- S otevřenými panely Projekty, Vlastnosti a Seznam úkolů jsem uložil rozložení jako `Mine`. Potom jsem skryl všechny panely. Okno zobrazovalo jen panely nástrojů a oblast editoru. Použití `Mine` vrátilo tyto tři panely tam, kde byly.
- **Pouze dokumenty** stejným způsobem skrylo všechny panely.
- Přejmenování rozložení a jeho odstranění fungovalo a seznam uložených rozložení to následoval. Použití názvu, který neexistuje, ohlásilo selhání a nic nezměnilo.
- **Obnovit rozložení oken** vrátilo karty Projekty, Testy jednotek a Nástroje doleva, panel Vlastnosti doprava a Seznam úkolů ponechalo dole, jako ve výchozím rozložení. Otevřený panel Seznam úkolů zůstal otevřený.

Další ze stejné verze:

- Rozložení, které jsem uložil, bylo v seznamu i po zavření IDE a jeho novém spuštění se stejnou složkou nastavení a jeho použití ohlásilo úspěch.
- Přepnutí na **Rozložení dekompilátoru** umístilo karty Projekty, Panel nástrojů a Testy jednotek doleva, panel Hledat nad editor, karty Vlastnosti a Chat doprava a panely Analyzovat, Seznam chyb, Výstup a Seznam úkolů dolů.
- Ladil jsem malý konzolový program po zarážku. Během relace se aktivní rozložení jmenovalo Debug a po ukončení relace bylo opět Default.

Co jsem nezkoušel: otevření **Uložit rozložení oken...** a **Spravovat rozložení oken...** myší. Když jsem tyto příkazy spustil z automatizace IDE, žádné okno se neobjevilo, takže jsem neviděl, jak vypadají. Samotné nabídky jsou vyskakovací okna, na která můj testovací nástroj neumí klikat.

## Celá obrazovka {#full-screen}

**Zobrazení > Celá obrazovka** roztáhne okno přes celou primární obrazovku bez rámečku. Opětovnou volbou to ukončíte. Nemá klávesovou zkratku. Vychází to ze zdrojového kódu; jak to vypadá v macOS, ověřeno nebylo.

## Kde se rozložení ukládají {#where-layouts-are-stored}

Uložená rozložení jsou soubory ve složce `layouts/saved` složky nastavení. Jeden soubor, `Index.xml`, je vypisuje a každé rozložení je soubor s vygenerovaným názvem, například `27bb7569974c484eadfeae97ace0019a.xml`. Vestavěné uspořádání je `layouts/Default.xml`.

| Systém | Složka nastavení |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Na soubory jsem se díval jen ve složce nastavení testovacího běhu v macOS; složky pro Windows a Linux pocházejí ze zdrojového kódu. Volba při spuštění `-configdir:<folder>` přesune celou složku nastavení.
