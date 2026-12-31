# OpenDevelop jako náhrada za ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) je open-source dekompilátor .NET. OpenDevelop má jeho engine a většinu jeho funkcí uvnitř IDE, takže zkompilovanou knihovnu můžete studovat bez dalšího programu.

Začněte stránkou [Čtení sestavení bez zdrojového kódu](assemblies.md): uvádí, jak otevřít sestavení, číst jeho kód a uložit ho. Tato stránka se týká funkcí, které znáte z ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Nahlédněte do kódu bez zdrojového textu](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Co se ve verzi 6.0 přesunulo {#moved}

Před verzí 6.0 měl dekompilátor OpenDevelopu vlastní panel **Sestavení**. Nyní:

| V ILSpy a před 6.0 | Od 6.0.0 |
|---|---|
| Strom sestavení | Panel **Projekty**. Každé sestavení je projekt jen pro čtení |
| Obory názvů, typy a členy ve stromu | [Pod sestavením](assemblies.md#find-a-type) v panelu **Projekty** |
| Základní a odvozené typy ve stromu | Pod každým typem. Také **Najít základní symboly** a **Najít odvozené symboly** v nabídce editoru |
| **Metadata**, **Odkazy** a **Prostředky** | Pod sestavením v panelu **Projekty** |
| Nabídka sestavení | Nabídka sestavení v panelu **Projekty** |
| Panely **Hledat** a **Analyzovat** | Stejné panely |

Panel nástrojů dekompilátoru obsahuje hledání, seznamy sestavení, jazyk, verzi C# a **Možnosti...**. **Okno > Použít rozložení oken > Rozložení dekompilátoru** umístí panel **Hledat** nad kód a panel **Analyzovat** pod něj.

## Hledání {#search}

Zvolte tlačítko hledání na panelu nástrojů dekompilátoru a napište název. Předpona hledání zúží:

| Předpona | Najde |
|---|---|
| `t:` | typy, například `t:JsonConvert` |
| `m:` | členy |
| `n:` | obory názvů |
| `a:` | sestavení |
| `c:` | konstanty |
| `/.../` | názvy, které odpovídají regulárnímu výrazu |
| `inassembly:` a `innamespace:` | jen v daném sestavení nebo oboru názvů |

U posledního řádku nemusíte psát: klikněte v kódu pravým tlačítkem a zvolte **Omezit hledání na toto sestavení** nebo **Omezit hledání na tento obor názvů**. Dvojité kliknutí na výsledek otevře soubor projektu na správném místě.

Hledání prochází otevřená sestavení. Chcete-li zahrnout knihovny, které sestavení používá, klikněte na sestavení pravým tlačítkem a zvolte **Načíst závislosti**.

## Čtení IL {#read-il}

Klikněte v kódu pravým tlačítkem na typ nebo metodu a zvolte **Zobrazit IL**. U metody volba **Zobrazit IL s C#** vloží mezi instrukce také příkazy C#.

Seznam jazyků na panelu nástrojů dekompilátoru má také **C#**, **IL** a **IL with C#**. Platí pro to, co dekompilátor zobrazuje sám; soubory projektu zůstávají v C#.

## Zjištění, kde se něco používá {#find-where-something-is-used}

Klikněte v kódu pravým tlačítkem na typ nebo člen a zvolte **Analyzovat**. Panel **Analyzovat** zobrazí skupiny jako **Used By**, **Uses**, **Implements** a **Implemented By**; které to budou, závisí na tom, co jste zvolili. Otevřením skupiny spustíte její hledání. Skupina pak zobrazí počet výsledků a čas, například **Used By (3 in 57ms)**. Skupina, která nic nenajde, zůstane prázdná a neukazuje žádné číslo.

Dvojité kliknutí na výsledek otevře kód. Chcete-li symbol z panelu odstranit, klikněte na něj pravým tlačítkem a zvolte **Odebrat**.

## Metadata a prostředky {#metadata}

Otevřete sestavení v panelu **Projekty**. **Metadata** obsahuje hlavičky a tabulky souboru a každá se otevře jako mřížka. **Odkazy** uvádí, z kterého souboru byla každá knihovna načtena. **Prostředky** obsahuje vložené soubory.

Zkompilovaný prostředek XAML (`.baml`) se otevírá jako XAML, i v macOS a Linuxu. Tam sada .NET SDK dodává referenční sestavení Microsoftu pro WPF a poprvé je může stáhnout z NuGetu. Potřebujete sadu .NET SDK, ale žádnou síť: bez referenčních sestavení se XAML stále otevře, jen s více slovy než originál.

Chcete-li uložit to, co zobrazuje jedna položka, klikněte na ni pravým tlačítkem a zvolte **Uložit kód...**. U několika vybraných odkazů je **Dekompilovat na novou kartu** zobrazí v jednom dokumentu.

**Uložit kód...** v nabídce prostředku `.baml` uloží zkompilovaný soubor, ne XAML. Chcete-li získat soubory `.xaml`, uložte sestavení jako projekt.

## Další položky v nabídce sestavení {#assembly-menu}

| Položka nabídky | Co dělá |
|---|---|
| **Porovnat s...** | Porovná sestavení s jiným souborem. U dvou otevřených sestavení vyberte obě a zvolte **Porovnat** |
| **Vytvořit diagram...** | Zapíše diagram typů jako webovou stránku |
| **Generovat přenosný PDB** | Zapíše symboly pro sestavení, které žádné nemá |
| **Vybrat PDB...** | Použije vybraný PDB a místní proměnné získají názvy z něj |
| **Nastavit cílovou architekturu...** a **Obnovit cílovou architekturu** | Určuje, pro který framework se vyhledávají odkazy sestavení |
| **Extrahovat všechny položky balíčku** | Zapíše soubory uvnitř programu publikovaného jako jeden soubor do složky. **Extract package entry** zapíše jeden |
| **Otevřít obsahující složku v Průzkumníku** a **Otevřít v terminálu** | Přejde do složky souboru |
| **Znovu načíst** | Načte soubor znovu, například po sestavení |

## Seznamy sestavení a možnosti {#toolbar}

Seznam sestavení je pojmenovaná sada otevřených sestavení. Zvolte některý na panelu nástrojů dekompilátoru a OpenDevelop zavře sestavení, která v něm nejsou. **Spravovat seznamy sestavení** přidává a odebírá seznamy.

**Možnosti...** otevře **Nástroje > Možnosti** na stránce **Dekompilátor**.

## Možnosti dekompilátoru {#options}

**Nástroje > Možnosti > Dekompilátor** obsahuje verzi C# a všechny přepínače dekompilátoru ve skupinách podle verze C#, která danou funkci přinesla, a za nimi další skupiny. Přepínač najdete psaním do pole **Filtr**. **Obnovit výchozí hodnoty** vloží do stránky výchozí hodnoty dekompilátoru a **OK** je uloží. Po **OK** se otevřená sestavení dekompilují znovu.

**Nástroje > Možnosti > Dekompilátor > Zobrazení** obsahuje:

- **Odsazení**: tabulátory nebo mezery, velikost tabulátoru a velikost odsazení;
- **Možnosti zobrazení dekompilace**: informace z ladicích symbolů, nezpracované posuny a bajty před každou instrukcí a dekódované bloby vlastních atributů;
- **Možnosti stromového zobrazení**: tokeny metadat, prázdné tabulky metadat a vnořené obory názvů;
- **Další možnosti**: řazení výsledků hledání podle relevance.

Čísla řádků, zalamování řádků a podobná nastavení ILSpy tam nejsou. Dekompilovaný kód se otevírá v editoru IDE, který má vlastní možnosti.

## Volba jazyka rozhraní {#language}

OpenDevelop přebírá jazyk ze systému; můžete ho také zvolit v **Nástroje > Možnosti**. Funkce dekompilátoru se jím řídí. Překlady jsou strojové a nezkontroloval je žádný rodilý mluvčí.

## Nevyzkoušeno {#not-tried}

Funkce jsem vyzkoušel v macOS a Linuxu, většinou prostřednictvím automatizace IDE. Nevyzkoušeno: tlačítka pro seznamy sestavení a tabulky metadat ve Windows.

## Viz také {#see-also}

- [Čtení sestavení bez zdrojového kódu](assemblies.md)
- [Ladění kódu bez zdrojových souborů](debugging.md#decompiled-code)
