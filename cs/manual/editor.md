# Úpravy kódu

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Čtěte a vylepšujte kód](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Doplňování {#completion}

V souborech C# a Visual Basic a v dalších jazycích s jazykovou podporou se během psaní otevírá seznam návrhů. Dalším psaním ho zúžíte, šipkami se v něm pohybujete a klávesou Tab nebo Enter vložíte vybranou položku.

![Seznam návrhů po napsání plants. v souboru C#](../../manual/images/completion.png)

- Ctrl+mezerník otevře seznam na vaši žádost.
- Ctrl+Shift+mezerník zobrazí parametry metody, kterou voláte.

**Nástroje > Možnosti > Textový editor > Doplňování kódu** určuje, kdy se seznam otevře a které klávesy vkládají položku.

Seznam vám také řekne víc, jako na obrázku:

- Vedle názvu vidíte jeho parametry a na konci řádku jeho typ nebo obor názvů. Písmena, která jste napsali, jsou tučná a zastaralý člen je přeškrtnutý.
- Tlačítka pod seznamem zobrazují jen některé druhy položek, například metody nebo typy. Najetím na tlačítko zjistíte jeho druh.
- **Neimportované** zobrazí nebo skryje položky, jejichž obor názvů váš soubor zatím nepoužívá. OpenDevelop si tuto volbu pamatuje.
- Klávesa jako `.` nebo `(` vloží položku jen tam, kde to jazyk dovoluje. Tam, kde píšete nový název, například parametr lambda výrazu, ji vloží jen Tab a Enter.
- V jazycích s jazykovým serverem může Tab nahradit celé slovo u kurzoru, pokud to server podporuje.

Kolik toho uvidíte, závisí na jazyku. Obrázek je z Windows. Tlačítka a klávesy jsem ještě nezkoušel.

## Nápovědy během čtení {#hints-while-you-read}

Editor ukazuje víc z toho, co ví jazyk. Funguje to v C# a v každém jazyce, jehož jazykový server to nabízí.

![Kód C# s vloženými nápovědami, zvýrazněným symbolem a značkami sbalení v okraji](../../manual/images/editor-language.png)

- **Vložené nápovědy** jsou malé šedé texty v řádku. Jmenují parametr, do kterého hodnota jde (`scale:`, `label:`), a typ, za který stojí `var` (`: double`). Jsou na obrázku výše.
- **Zvýrazněné výskyty**: umístěte kurzor na symbol a jeho další použití v souboru dostanou pozadí.
- **Nápověda k parametrům** se otevře, když ve volání napíšete čárku, a parametr, na kterém jste, je tučný. Poznámky k vydání uvádějí, že se otevírá také na `(` a s Ctrl+Shift+mezerník a že vypisuje přetížení metody.

  ![Nápověda k parametrům pro Square.Area s druhým parametrem tučně](../../manual/images/parameter-help.png)

- **Sbalování** se řídí strukturou kódu, viz [Sbalování](#folding).

Vložené nápovědy lze vypnout v části **Nástroje > Možnosti > Textový editor > Značky a pravítka** volbou **Zobrazit vložené nápovědy parametrů a typů**. Volba **Zvýrazňovat symboly** na téže stránce vypne výskyty.

## Žárovka {#light-bulb}

Když OpenDevelop umí opravit nebo vylepšit kód u kurzoru, zobrazí žárovku. Kliknutím na ni uvidíte návrhy. Pocházejí z Roslynu a z analyzátorů vašeho projektu.

## Pohyb v kódu {#moving-around}

| Přejít na | Příkaz | Zkratka |
|---|---|---|
| Řádek, typ nebo soubor | **Hledat > Přejít na** | Ctrl+G |
| Definici symbolu | **Hledat > Přejít k definici** | F12 nebo Ctrl+kliknutí |
| Implementaci člena rozhraní | **Hledat > Přejít na implementaci** | Ctrl+F12 |
| Typ proměnné nebo člena | **Hledat > Přejít k definici typu** | |
| Všechna použití symbolu | **Hledat > Najít odkazy** | Shift+F12 |
| Místa, která volají metodu | **Hledat > Najít volající** | |
| Metody, které metoda volá | **Hledat > Najít volané funkce** | |
| Odvozené typy a přepsání | **Hledat > Najít odvozené symboly** | F6 |
| Základní typy a členy | **Hledat > Najít základní symboly** | Alt+Home |
| Párovou závorku | **Hledat > Přejít na párovou závorku** | Ctrl+] |
| Další kartu | **Okno > Další okno** | Ctrl+Tab |

**Hledat > Přejít na** (Ctrl+G) chvíli po začátku psaní také vypisuje symboly řešení, například typy a metody. Volající a volané metody se zobrazují v panelu **Výsledky hledání**. Přejít na implementaci a Přejít k definici typu skočí na dané místo. Co dělají, když je míst několik, vyzkoušeno nebylo.

Ve velkém řešení může **Najít odkazy** trvat minutu i déle. Stavový řádek ukazuje, že běží, a tlačítko **Zrušit** v něm ho ukončí.

### Jak často se něco používá {#openlens}

V C# a Visual Basic říká řádek nad každým typem a členem, jak často se používá, například „3 references“. To je OpenLens. Kliknutím na něj zobrazíte seznam míst. Počet končí na „99+ references“, stejně jako ve Visual Studiu. V seznamu jsou stále všechny, ale ve velkém řešení může jeho otevření trvat minutu i déle; stavový řádek ukazuje, že hledání běží.

Záložka označuje řádek, ke kterému se chcete vrátit. Ctrl+K, Ctrl+K ji nastaví nebo odstraní a Ctrl+K, Ctrl+N a Ctrl+K, Ctrl+P přejdou na další a předchozí záložku. Panel **Záložky** je všechny vypisuje.

## Přetahování {#drag-and-drop}

Mezi OpenDevelopem a jinými programy můžete používat myš:

- Pusťte soubor na editor a otevře se.
- Přetáhněte vybraný text do jiného programu nebo text z jiného programu do editoru. Klávesa Escape tažení zruší.

Bylo to vyzkoušeno ve Windows, stejně jako kopírování textu do Poznámkového bloku a zpět. V macOS a Linuxu jsem to nezkoušel.

## Vkládání a přepisování {#insert-and-overwrite}

Stavový řádek ukazuje **INS**, když psaní text vkládá, a **OVR**, když přepisuje text za kurzorem. Klávesa Insert mezi nimi přepíná, stejně jako ve Visual Studiu. Klávesnice Macu klávesu Insert nemají. To jsem ještě nezkoušel.

## Hledání a nahrazování {#find-and-replace}

**Hledat > Najít** (Ctrl+Shift+F) a **Hledat > Nahradit** (Ctrl+H) prohledávají výběr, aktuální dokument, všechny otevřené dokumenty, projekt nebo řešení. Přijímají prostý text, zástupné znaky a regulární výrazy. **Najít vše** vypíše všechny shody do panelu **Výsledky hledání**. F3 přejde na další shodu.

## Přejmenování {#rename}

Umístěte kurzor na symbol a zvolte **Hledat > Přejmenovat**, nebo stiskněte Ctrl+R, Ctrl+R. Tím se symbol změní všude v řešení, na rozdíl od hledání a nahrazování, které jen porovnává text.

Od verze OpenDevelop 6.0.2 zadáváte nový název v editoru do pole umístěného přes starý název. Pod polem jsou volby **Přejmenovat přetížení** (zobrazuje se u členů, například metod), **Zahrnout komentáře** a **Zahrnout řetězce**; zpočátku jsou vypnuté. Stisknutím klávesy Enter přejmenujete. Klávesou Escape nebo kliknutím jinam akci zrušíte. Pokud název nelze použít, pole zčervená, zobrazí důvod a zůstane otevřené. Starší verze se na nový název ptají v dialogovém okně. Název z .NET nebo z balíčku, například `Console`, přejmenovat nelze a stavový řádek to oznámí.

## Formátování {#formatting}

Nabídka **Úpravy > Formát** odsazuje, přeformátovává a zakomentovává kód, mění velikost písmen, řadí řádky a převádí mezi tabulátory a mezerami. Kontextová nabídka editoru má také příkazy pro zakomentování, odsazení a přeformátování kódu.

**Přeformátovat** (Ctrl+K, Ctrl+D) funguje i v souborech projektu a jiných souborech XML. Naformátuje výběr, nebo celý soubor, když není nic vybráno. Mění jen prázdné znaky mezi značkami. Soubor, který není správně vytvořený XML, zůstane, jak je, a panel Seznam chyb uvede proč. Vyzkoušel jsem případ celého souboru z kontextové nabídky v souboru `.xml` v macOS s čipem Apple, ale ne výběr, soubor projektu ani zkratku.

Editor to umí dělat při ukládání. V části **Nástroje > Možnosti > Textový editor > Chování** v oddílu **Ukládání** zvolte **Formátovat dokument při Uložit a Uložit vše**. Volba vedle při ukládání odstraňuje a řadí direktivy `using`. Obě jsou zpočátku vypnuté. Formátování jsem vyzkoušel pomocí **Soubor > Uložit** na souboru C#; volbu pro `using` jsem nezkoušel.

### EditorConfig {#editorconfig}

Pokud je ve složce souboru nebo v některé nadřazené soubor `.editorconfig`, editor z něj přebírá tato nastavení:

- styl odsazení, velikost odsazení a šířku tabulátoru;
- `insert_final_newline` a `trim_trailing_whitespace` při ukládání.

Nastavení v souboru má přednost před stejným nastavením v **Nástroje > Možnosti**. Po změně souboru `.editorconfig` zvolte **Úpravy > Formát > EditorConfig: Znovu načíst**. **Úpravy > Formát > EditorConfig: Zobrazit platná nastavení** ukazuje, co platí pro otevřený soubor.

## Velké soubory {#large-files}

Soubor s více než 3 000 000 znaky se otevře s upozorněním **Velký soubor**. Podle upozornění stále funguje obarvování syntaxe, hledání, úpravy a doplňování pomocí Ctrl+mezerník, zatímco sémantické obarvování, průběžná diagnostika, OpenLens, vložené nápovědy, sbalování a doplňování během psaní jsou pro tento soubor vypnuté. Ověřil jsem jen, že se upozornění zobrazí a že soubor má obarvenou syntaxi.

## Velká řešení {#large-solutions}

Po otevření řešení s mnoha projekty trvá chvíli, než se objeví chyby a počty odkazů, zejména na pomalém počítači. Doplňování na ně nečeká: OpenDevelop během sestavování seznamu počítání zastaví. Vývojáři to vyzkoušeli s řešením samotného OpenDevelopu v Ubuntu na počítači se čtyřmi procesory: seznam doplňování se objevil po jedné až dvou sekundách, zatímco počítání pokračovalo, a chyby přicházely a mizely během 20 sekund.

## Psaní čínštiny, japonštiny nebo korejštiny {#typing-chinese-japanese-or-korean}

Text, který v macOS nebo Linuxu skládáte metodou zadávání, je podtržený, dokud ho nepřijmete. Jedno **Zpět** pak odstraní celý text. To jsem nezkoušel.

## Neuložené soubory {#unsaved-files}

OpenDevelop se při zavírání ptá na každý změněný soubor, i na ten, který nepatří k žádnému otevřenému řešení. Vyzkoušel jsem to se dvěma textovými soubory prostřednictvím automatizace IDE v macOS: zrušení ponechalo IDE otevřené a uložení zapsalo oba soubory.

OpenDevelop také každých několik sekund kopíruje neuložený text. Po pádu nebo výpadku proudu nabídne další spuštění jeho obnovení. Od verze OpenDevelop 6.0.2 volba **Obnovit** také znovu otevře řešení nebo složku a potom vloží text do jejich souborů.

## Sbalování {#folding}

Kliknutím na značku vlevo od bloku ho sbalíte. Ctrl+M, Ctrl+M udělá totéž pro blok u kurzoru a Ctrl+M, Ctrl+L pro všechny bloky. **Úpravy > Sbalování > Zobrazit pouze definice** sbalí těla metod.

## Šablony kódu {#code-templates}

Šablona kódu je krátké slovo, které zastupuje kus kódu. Napište slovo a stisknutím Tab vložte kód. Šablony můžete měnit a přidávat vlastní v části **Nástroje > Možnosti > Psaní kódu > Šablony kódu**.

## Možnosti zobrazení {#display-options}

**Nástroje > Možnosti > Textový editor** má stránky pro editor:

- **Obecné**: čísla řádků, minimapa, zalamování řádků, sbalování a počty odkazů nad typy a členy. Minimapa zobrazuje celý soubor u pravého okraje mezi textem a svislým posuvníkem. Ve výchozím nastavení je vypnutá.
- **Značky a pravítka**: mezery, tabulátory, aktuální řádek, sloupcové pravítko, zvýrazněné symboly a vložené nápovědy.
- **Chování**: tabulátory, odsazení a kolečko myši.

Písma a barvy popisuje stránka [Písma, barvy a motivy](appearance.md).

## Co bylo vyzkoušeno {#what-was-tried}

V testovací verzi 6.0.0 v macOS s čipem Apple prostřednictvím automatizace IDE. Kontroly jsou v `tests/check-features.py`.

V konzolovém projektu C#:

- tři vložené nápovědy na obrázku výše, zvýrazněná použití `area` a sbalování obou tříd a `Main`;
- nápověda k parametrům po napsání čárky (`double Square.Area(int scale, string label)` s `string label` jako aktivním parametrem) a po napsání `(` ve volání metody se dvěma přetíženími, která vypsala obě;
- symbol `Square` v **Přejít na**;
- **Přejít na implementaci** z `IShape.Area` na `Square.Area`, **Přejít k definici typu** z proměnné na její třídu a **Najít volající** (nalezeno jedno místo);
- **Najít volané funkce** na `Main`: nalezena dvě místa, `Calc.Add` a konstruktor `Calc`; `Console.WriteLine` uvedeno nebylo;
- minimapa byla na začátku vypnutá a po zapnutí se zobrazila.

V konzolovém projektu Visual Basic: doplňování po `name.` uvedlo 122 položek včetně `Chars`; informace po najetí na `name` hlásila `(local variable) name As String`; žárovka nabídla na jednom řádku 7 akcí, například **Extract method**; a chyba sestavení `'Len' is not a member of 'String'` byla označena i v editoru. Ve Visual Basic se neobjevily žádné vložené nápovědy ani zvýrazněná použití.

S jazykovým serverem HTML (`vscode-langservers-extracted`, viz [HTML IntelliSense](html-intellisense.md)): byly nalezeny odkazy `other.html` a `x.png`, sbalování fungovalo, byly zvýrazněny obě značky elementu, informace po najetí na `div` element popsala, **Format Document** odsadil tabulátory a po napsání `<` se otevřel seznam doplňování. Server nenabídl žádné rychlé opravy: IDE odpovědělo, že neobsluhuje akce kódu.

Nezkoušeno: Ctrl+Shift+mezerník, vypnutí vložených nápověd a zvýraznění, jiné jazykové servery, Windows a Linux. Automatizace nemá jak tuto zkratku stisknout nebo tyto možnosti změnit a okna jsem ručně neproklikal. Žárovka nemá rámeček.
