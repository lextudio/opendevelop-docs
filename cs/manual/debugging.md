---
description: Laďte program .NET v OpenDevelopu. Zarážky, krokování, proměnné, sledované výrazy, připojení k procesu a spouštěcí profily, včetně klávesových zkratek.
---

# Ladění

Tato stránka používá malý program. Chcete-li postupovat podle ní, vytvořte konzolovou aplikaci jako na stránce [Váš první projekt](first-project.md) a nahraďte obsah souboru `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Naučte se C#](walkthroughs/learn-csharp.md), [Váš první konzolový program](walkthroughs/first-console-program.md), [Napište program v TypeScriptu](walkthroughs/first-node-program.md), [Pokročilé ladění](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Zastavení na řádku {#stop-at-a-line}

1. Klikněte na okraj vlevo od `total += i;` nebo umístěte kurzor na tento řádek a stiskněte F9. Zarážku ukazuje červená značka.
2. Stiskněte F5. Program se spustí a zastaví se dříve, než tento řádek provede.
3. Podívejte se na panel **Lokální proměnné**: `total` je 0 a `i` je 1.
   ![Program je zastavený na zarážce a panel ukazuje proměnné](../../manual/images/debugging.png)

4. Stisknutím F10 řádek proveďte. Hodnota `total` se změní na 1.
5. Stisknutím F5 pokračujte, dokud program znovu nedojde k zarážce, nebo ho ukončete stisknutím Shift+F5.

## Příkazy {#commands}

| Co chcete udělat | Příkaz | Klávesová zkratka |
|---|---|---|
| Spustit v ladicím programu | **Ladění > Spustit** | F5 |
| Spustit bez ladicího programu | **Ladění > Spustit bez ladění** | Ctrl+F5 (v macOS Alt+F5) |
| Nastavit nebo odebrat zarážku | **Ladění > Přepnout zarážku** | F9 |
| Provést řádek | **Ladění > Krokovat bez vnoření** | F10 |
| Vstoupit do metody, kterou řádek volá | **Ladění > Krokovat s vnořením** | F11 |
| Dokončit metodu a zastavit v metodě, která ji volala | **Ladění > Krokovat s vystoupením** | Shift+F11 |
| Pokračovat k další zarážce | **Ladění > Pokračovat v ladění** | F5 |
| Zastavit běžící program tam, kde právě je | **Ladění > Přerušit** | |
| Ukončit program | **Ladění > Ukončit program** | Shift+F5 |
| Ukončit ladění a nechat program běžet dál | **Ladění > Odpojit** | |

Když je program zastavený, najdete v místní nabídce editoru také příkazy **Spustit po kurzor** a **Nastavit aktuální příkaz**.

Od verze 6.0.1 spustí Ctrl+F10 (v macOS Cmd+F10) během ladění program po řádek s kurzorem. Od verze 6.0.1 také dokumenty ve vlastních oknech a skupiny karet zůstávají na svém místě, když ladění začne nebo skončí, a klávesnice se vrátí do dokumentu.

## Zarážky, které umí víc {#breakpoints-that-do-more}

Klikněte pravým tlačítkem na zarážku a změňte, kdy se na ní program zastaví:

- **Podmíněná**: jen když je splněn výraz, například `i == 2`.
- **Počet zásahů**: jen když program k řádku došel tolikrát, kolikrát určíte. Napište `5`, `>=5` nebo `%3` pro každý třetí průchod.
- **Protokolovat**: nezastavovat, ale zapsat zprávu do výstupu.

Panel **Zarážky** uvádí všechny zarážky. Zarážku v něm můžete zakázat, aniž byste o ni přišli.

## Prohlížení programu {#look-at-the-program}

Tyto panely najdete v nabídce **Zobrazení > Ladění**:

| Panel | Co zobrazuje |
|---|---|
| **Lokální proměnné** | Proměnné aktuální metody |
| **Sledování** | Výrazy, které zadáte |
| **Zásobník volání** | Volání, která vedla k aktuálnímu řádku; dvojitým kliknutím na volání na něj přejdete |
| **Vlákna** | Vlákna programu |
| **Konzola** | Vyhodnocuje výraz, který napíšete |
| **Načtené moduly** | Načtená sestavení |

## Volba toho, co spustí F5 {#choose-what-f5-starts}

F5 spustí spouštěný projekt, který nastavíte příkazem **Projekt > Nastavit jako spouštěný projekt**. Seznam na panelu nástrojů Ladění obsahuje profily z jeho souboru `Properties/launchSettings.json`, které nastavují argumenty, proměnné prostředí a adresy URL. U projektu, který cílí na několik platforem, seznam také určuje, která z nich se spustí.

Složku, kterou [otevřete bez řešení](projects.md#open-a-folder), lze ladit pomocí jejího souboru `.vscode/launch.json`. Vyzkoušena byla jedna konfigurace typu `node`: tlačítko **Spustit** na panelu nástrojů spustilo program s jeho `args` a program se zastavil na zarážce. K tomu je potřeba Node.js. Ostatní typy konfigurací vyzkoušeny nebyly.

## Ladění programu, který už běží {#debug-something-that-already-runs}

Příkaz **Ladění > Připojit k procesu** připojí ladicí program k běžícímu programu .NET. Příkaz **Ladění > Ladit spustitelný soubor** spustí program, který není součástí řešení. K procesu se můžete připojit i tehdy, když už nějaký program ladíte.

Ladění ukončíte jedním z těchto příkazů:

| Příkaz | Program, ke kterému jste se připojili | Program, který spustil OpenDevelop |
|---|---|---|
| **Ladění > Ukončit program** | Běží dál | Skončí |
| **Ladění > Odpojit** | Běží dál | Běží dál |

Oba příkazy působí na všechny programy, které ladíte. Připojený program běží dál i po zavření OpenDevelopu. Oba příkazy byly vyzkoušeny v macOS s konzolovými aplikacemi, ne ve Windows ani v Linuxu. Zavření OpenDevelopu vyzkoušeno nebylo.

Příkaz **Ladění > Znovu připojit k procesu** se znovu připojí k poslednímu programu, i když byl mezitím znovu spuštěn. Vyzkoušeno s konzolovou aplikací v macOS.

## Ladění několika programů {#debug-several-programs}

Ladicí program umí ladit více programů najednou, například několik [spouštěných projektů](projects.md#the-startup-project), služby aplikace [Aspire](aspire.md) nebo proces, ke kterému se připojíte během ladění. Když se jeden program zastaví, ostatní se také pozastaví a příkaz **Pokračovat** je všechny znovu rozběhne. Chcete-li nechat ostatní běžet, zrušte zaškrtnutí možnosti **Přerušit všechny programy, když se jeden z nich zastaví** v části **Nástroje > Možnosti > Ladění**. Toto pozastavení vyzkoušeno nebylo.

Panely ladění, příkaz **Pokračovat** a příkazy pro krokování se vztahují k jednomu programu. Vyberete ho v seznamu procesů na panelu nástrojů Ladění nebo dvojitým kliknutím v okně **Procesy**. Pokud se během prohlížení zastaveného programu zastaví jiný program, IDE ho zobrazí, až budete pokračovat.

Příkaz **Zastavit** ukončí ladění všech programů. Ty, ke kterým jste se připojili, běží dál.

Vyzkoušeny byly dva spouštěné projekty a dvě služby aplikace Aspire v macOS s čipem Apple, prostřednictvím automatizace IDE: oba programy byly v seznamu, každý bylo možné vybrat a příkaz **Zastavit** je ukončil. Vyzkoušeno bylo i připojení k druhému programu: příkaz **Zastavit** ukončil spuštěný program a připojený běžel dál. Nebylo vyzkoušeno, co se stane, když se během prohlížení jednoho programu zastaví jiný.

## Krokování do balíčku {#step-into-a-package}

Ladicí program může otevřít zdrojový kód balíčku NuGet pomocí SourceLink, pokud je v balíčku zaznamenáno, kde se zdrojový kód nachází. Zdrojový kód se stáhne, když vstoupíte krokováním do balíčku nebo vyberete některý z jeho rámců zásobníku. Vyzkoušeno to nebylo.

## Ladění kódu bez zdrojového kódu {#decompiled-code}

Knihovnu můžete ladit i bez jejího zdrojového kódu. OpenDevelop ji dekompiluje do jazyka C#.

1. Pozastavte program, například na zarážce.
2. Okno **Zásobník volání** vynechává rámce knihoven. Klikněte v něm pravým tlačítkem a vyberte **Zobrazit externí kód**. Dekompilovaný rámec, ve kterém se program zastavil, je v seznamu vždy.
3. Dvakrát klikněte na rámec knihovny. Dekompilovaný soubor se otevře na příkazu, který se právě provádí.
4. Nastavte v tomto souboru zarážky, prohlédněte si lokální proměnné nebo krokujte.

Karta má symbol zámku a za názvem text **[dekompilováno]** a knihovna se objeví v panelu **Projekty**. Kód můžete číst, ale ne měnit. Program se na zarážkách zastaví i po novém spuštění. Pokud ladicí program najde původní symboly a zdrojový kód knihovny, zobrazí je a nic nedekompiluje.

Můžete také kliknout pravým tlačítkem na knihovnu v okně **Načtené moduly** a vybrat **Otevřít dekompilovaný kód**. Viz [Čtení sestavení bez zdrojového kódu](assemblies.md).

Příkaz **Krokovat s vnořením** vstoupí do kódu knihovny jen tehdy, když je v části **Nástroje > Možnosti > Ladění** vypnutá možnost **Při krokování používat funkci Pouze můj kód**. Ve výchozím nastavení je zapnutá a příkaz **Krokovat s vnořením** pak zůstává ve vašem vlastním kódu. Když je vypnutá, ladicí program se zastavuje i v malých pomocných metodách .NET; příkaz **Krokovat s vystoupením** vás vrátí zpět.

Velká knihovna potřebuje při prvním použití čas: základní knihovna .NET trvala na počítači autora 20 až 25 sekund a v pomalém virtuálním počítači přes dvě minuty. Průběh ukazuje stavový řádek a tlačítko **Zrušit** operaci zastaví. Kód pak není k dispozici, dokud nezačnete ladit znovu.

Pokud se žádný kód neotevře:

- Možnost **Při ladění dekompilovat kód bez symbolů** může být v části **Nástroje > Možnosti > Dekompilátor** vypnutá. Stavový řádek to v takovém případě oznámí.
- Některé knihovny nemají položku v adresáři ladicích informací a OpenDevelop pro ně nemůže vytvořit symboly. Oznámí to panel **Výstup**.

Pro tuto příručku to bylo vyzkoušeno v macOS a Linuxu a vývojáři to vyzkoušeli ve Windows, s knihovnami .NET a Newtonsoft.Json.

## Společné ladění C# a C++ {#native-code}

Ve Windows x64 může jedna relace ladění zahrnovat program v C# i knihovny C++, které volá.

1. Sestavte knihovnu C++ s ladicími informacemi a ponechte si její soubor `.pdb`.
2. Otevřete možnosti projektu C# příkazem **Projekt > Možnosti projektu**. Na stránce **Ladění** zaškrtněte **Ladit i nativní kód (C++, ve Windows x64)**. Ve výchozím nastavení je tato možnost vypnutá.
3. Nastavte zarážky v souborech `.cs` a `.cpp` a stiskněte F5.

Okno **Zásobník volání** potom zobrazuje volání obou jazyků v jednom seznamu. Lokální proměnné a parametry funkcí C++ se zobrazují i se svými strukturami a příkazy **Krokovat s vnořením**, **Krokovat bez vnoření** a **Krokovat s vystoupením** přecházejí z C# do C++ a zpět.

Tato možnost odpovídá vlastnosti projektu `EnableUnmanagedDebugging`. Chcete-li ji zapnout jen pro jeden spouštěcí profil, zapište do souboru `Properties/launchSettings.json` toto:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Co tato možnost neumí:

- Funguje jen ve Windows x64. V ostatních systémech se ladí jen kód C#.
- Je určena pro programy, které spustíte klávesou F5, ne pro příkaz **Připojit k procesu**.
- Hodnoty proměnných C++ si můžete prohlížet, ale ne měnit. Sledovaný výraz může obsahovat jen proměnné, členy a prvky, například `a.b->c[1]`.
- Zarážka v kódu C++ nemůže mít podmínku.
- Hot Reload je vypnutý. Oznámí to výstup **Ladění**.
- Když ladění zastavíte, program skončí. Nelze se od něj odpojit.
- Kód C++ bez symbolů nemá zdrojový kód, ve kterém by se dalo zastavit.

Knihovny C++/CLI, které se sestavují s `/clr`, tuto možnost nepotřebují: jejich spravovaný kód se ladí jako C#.

Vývojáři to vyzkoušeli v IDE ve Windows x64, s testovací verzí 6.0.0 a s ladicím programem, který je její součástí. Pro tuto příručku to vyzkoušeno nebylo.

Chcete-li v OpenDevelopu otevřít a sestavit i knihovnu C++, přečtěte si stránku [Projekty C++](cpp-projects.md).

## Změna kódu za běhu {#change-code-while-it-runs}

Příkaz **Ladění > Spustit Hot Reload** spustí program s funkcí Hot Reload, pokud ji daný druh projektu podporuje. Upravte kód a potom vyberte **Ladění > Použít změny Hot Reload**. V části **Nástroje > Možnosti > Ladění > Obecné** lze nastavit, aby se změny použily při každém uložení. Když [ladíte i kód C++](#native-code), je Hot Reload vypnutý.

Hot Reload pro C# funguje i po použití příkazu **Ladění > Připojit k procesu**, pokud byl program spuštěn s proměnnou prostředí `DOTNET_MODIFIABLE_ASSEMBLIES=debug` a jde o sestavení z výstupní složky vašeho projektu. Vyzkoušeno v macOS s konzolovou aplikací: použila se i změna, která nebyla uložena. V Linuxu to zatím neběželo. Když program úpravy přijmout nemůže, například proto, že chybí tato proměnná, je ve výstupu **Ladění** řádek, který začíná textem „No Hot Reload:“ a uvádí důvod. Informace o kontejnerech najdete v části [Správce kontejnerů](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Další okna a příkazy {#more-debugger-windows}

Tato část byla vyzkoušena s testovací verzí 6.0.0 v macOS s čipem Apple, s malou konzolovou aplikací, prostřednictvím automatizace IDE. Co vyzkoušeno nebylo, je označeno. Vlastní testy projektu pro tyto funkce běží ve Windows a macOS. V Linuxu se ověřuje jen základní ladění.

**Další okna.** Okna **Automatické**, **Paralelní zásobníky**, **Paměť**, **Registry** a **Zpětný překlad** jsou nová. Okno **Rychlé kukátko** (Shift+F9) vyhodnotí výraz a sleduje ho během krokování. V okně **Vlákna** můžete vlákna zmrazit, přepínat mezi nimi a označit příznakem ta, která chcete znovu najít; příznaky vyzkoušeny nebyly.

- Okno **Úlohy** uvádí nedokončené úlohy programu: metody `async`, které čekají na `await`, a úlohy, které provádí některé vlákno. Seznam v horní části okna **Paralelní zásobníky** přepíná mezi vlákny a úlohami.
- Okno **Paralelní kukátko** zobrazuje hodnoty vašich výrazů v každém volání aktuální metody, ve všech vláknech.
- Okno **Průzkumník trasování zásobníku** přijme trasování zásobníku, které do něj vložíte, například z protokolu. Dvojitým kliknutím na řádek přejdete na jeho kód v otevřeném řešení. Cesta z jiného počítače se přiřadí podle názvu souboru.
- Okna **Živý vizuální strom** a **Průzkumník živých vlastností** zobrazují prvky běžícího programu WPF a jejich vlastnosti. Program spusťte s funkcí Hot Reload. Příkaz **Vybrat prvek** umožňuje kliknout na prvek v programu a najít ho ve stromu, kde můžete změnit lokální hodnotu. Když je program pozastavený, nezobrazují tato okna nic nového. Tato dvě okna vyzkoušena nebyla.

  Od verze 6.0.1 se po najetí na odznak Hot Reload v záhlaví spuštěného programu zobrazí dvě tlačítka pro ně. **Živý vizuální strom** přenese IDE s tímto oknem do popředí a **Vybrat prvek** zahájí nebo ukončí výběr prvku.

Okno **Registry** obsahuje také vektorové registry a řídicí registry pro plovoucí desetinnou čárku: `V0` až `V31` na ARM64 a `XMM0` až `XMM15` na x64. 32bitový program x86 žádné nemá. Zobrazují se jen tehdy, když je vybrán horní rámec zásobníku volání. Popisek vektorového registru uvádí jeho obsah jako hodnoty double, float a celá čísla. Zobrazení `V0` až `V31` bylo ověřeno v macOS s čipem Apple; x64 vyzkoušeno nebylo.

**Konzolové programy v terminálu.** Konzolový program, který ladíte, běží v panelu **Terminál**, kde můžete psát jeho vstup. Panel zůstává vpředu během ladění i po skončení programu. Chcete-li mít výstup raději ve výstupu **Ladění**, vypněte možnost **Spouštět konzolové programy v okně Terminál, které přijímá jejich vstup** v části **Nástroje > Možnosti > Ladění**. Pokud program nebylo možné spustit, přejde dopředu místo toho výstup **Ladění** s uvedením důvodu. Program, který nelze spustit, vyzkoušen nebyl.

V systémech macOS a Linux běží v panelu **Terminál** také konzolový program spuštěný bez ladicího programu (Ctrl+F5, v macOS Alt+F5), a to podle stejné možnosti. Ve Windows si ponechává vlastní okno konzoly. Příkaz **Ukončit program** (Shift+F5) pro takový program není dostupný: stiskněte Ctrl+C na jeho kartě nebo kartu zavřete.

**Změna hodnoty.** V okně **Lokální proměnné** můžete lokální proměnné přiřadit novou hodnotu. Můžete tam měnit i členy a prvky polí rozbalené hodnoty. Změna v oknech **Sledování** a **Rychlé kukátko** a v popisku vyzkoušena nebyla.

**Hledání hodnoty.** Okna **Lokální proměnné**, **Automatické** a **Sledování** mají panel hledání, který hledá název, hodnotu nebo typ, i uvnitř rozbalených hodnot. Je skrytý, dokud ho nepotřebujete: stiskněte v panelu Ctrl+F (v macOS Cmd+F) nebo klikněte pravým tlačítkem vedle řádků a vyberte **Najít**. Klávesa Esc ho zavře a znovu zobrazí všechny hodnoty. Příkaz **Zobrazovat hodnoty šestnáctkově** v místní nabídce hodnoty změní způsob zobrazení všech čísel.

**Kolekce.** Vizualizér seznamu nebo pole zobrazuje jeden řádek pro každou položku a jeden sloupec pro každý její člen. Řádky můžete filtrovat, řadit a exportovat do souboru CSV. Vyzkoušeno to nebylo.

**Zarážky, které umí víc.** Kliknutím pravým tlačítkem na zarážku ji můžete nastavit jako **Dočasná**, aby se odebrala, jakmile se na ní program zastaví, omezit ji na vlákno nebo proces příkazem **Filtr** nebo ji příkazem **Čekat na** nechat čekat na jinou zarážku. Přidělte zarážkám **Popisky** a seskupte je tak v okně **Zarážky**. Zaškrtávací políčko skupiny zapne nebo vypne všechny její zarážky. Příkazy **Exportovat zarážky** a **Importovat zarážky** je uloží do souboru a znovu z něj načtou. Příkazy **Filtr** a **Čekat na** vyzkoušeny nebyly.

**Pohyb v programu.** Příkaz **Vynutit spuštění ke kurzoru** dojde na řádek s kurzorem a cestou ignoruje zarážky. Příkaz **Zobrazit další příkaz** vás po prohlížení jiného kódu vrátí na příkaz, který se provede jako další. Panel nástrojů **Ladění** uvádí při pozastavení programu vlákna a rámce zásobníku. Z těchto tří věcí byla vyzkoušena jen první.

**Druhá instance.** Příkaz **Ladění > Spustit novou instanci** v místní nabídce projektu ho spustí znovu vedle programů, které už ladíte.

**Generátory zdrojového kódu.** Projekt generátoru nebo analyzátoru se spouštěcím profilem `DebugRoslynComponent` se spustí klávesou F5 a zarážky v něm program zastaví. Vyzkoušeno to nebylo.

**Zarážky a krokování.** Zarážka funkce zastaví program v metodě podle jejího názvu: **Ladění > Nová zarážka funkce**. Bod snímku zaznamená proměnné bez zastavení programu, a to v okně **Snímky**. Příkaz **Ladění > Krokovat s vnořením do konkrétní metody** uvede volání na řádku a vy vyberete to, do kterého chcete vstoupit. Funkce **Run to Click** zobrazí při pozastavení programu šipku vedle řádku a kliknutím na ni program doběhne až k němu. Možnost, která při krokování ponechá ostatní vlákna pozastavená, vyzkoušena nebyla.

**V editoru.** Když je program pozastavený, zobrazují se hodnoty proměnných v malých barevných bublinách za řádky, které je používají: modrošedá pro hodnotu, oranžová pro hodnotu, která se od posledního zastavení změnila, a světle zelená pro dobu trvání kroku. Hodnota, která se nevejde do šířky editoru, se zkrátí nebo vynechá, takže širší editor ukáže víc. Chcete-li hodnoty vypnout, zrušte zaškrtnutí možnosti **Při ladění zobrazovat hodnoty proměnných na konci řádků** v části **Nástroje > Možnosti > Ladění**.

Tipy PerfTip ukazují, jak dlouho krok trval, a popisek s daty lze připnout k jeho řádku. Řetězce JSON mají vizualizér, který je zobrazuje jako strom. Vizualizéry pro HTML a obrázky vyzkoušeny nebyly.

**Výjimky.** Když program zastaví výjimka, zobrazí se pod řádkem karta s jejím typem a zprávou, místo dotazu.

**Knihovny.** Ladicí program hledá původní symboly knihovny ve vašich složkách symbolů, a pokud to zapnete, i na serverech symbolů. Než přejde k [dekompilaci](#decompiled-code), zobrazí původní zdrojový kód. Vyzkoušeno s Newtonsoft.Json. Zobrazuje se i zdrojový kód vložený do souboru PDB; to vyzkoušeno nebylo.

**Výpisy paměti.** Příkaz **Ladění > Ladit výpis paměti** otevře soubor výpisu, takže si můžete prohlédnout jeho vlákna, zásobníky a proměnné. Výpis musí pocházet ze stejného operačního systému a architektury jako IDE. Vyzkoušeno bylo otevření výpisu, který zapsal modul runtime .NET při pádu programu (`DOTNET_DbgEnableMiniDump=1`), a výpisu uloženého na zarážce příkazem **Ladění > Uložit výpis jako**.

**Just My Code.** Možnost v části **Nástroje > Možnosti > Ladění** je zpočátku zapnutá. Když ji vypnete, vstupuje příkaz **Krokovat s vnořením** [do knihoven](#decompiled-code).

## Když se program na zarážce nezastaví {#if-a-breakpoint-is-not-hit}

- Sestavte konfiguraci Debug. Kód Release je optimalizovaný, takže některý řádek už nemusí samostatně existovat.
- Pokud se kód od posledního sestavení změnil, sestavte ho znovu.
