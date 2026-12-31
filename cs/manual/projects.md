# Projekty a řešení

**Řešení** seskupuje projekty, které patří k sobě, a **projekt** sestavuje jeden program nebo knihovnu. Panel **Projekty** zobrazuje obojí jako strom: řešení, jeho projekty a soubory a závislosti každého projektu. Pokud panel není vidět, otevřete ho z nabídky **Zobrazení**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Otevřete projekt, který už máte](walkthroughs/open-existing-project.md), [Pracujte s několika projekty](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Otevření řešení {#open-a-solution}

Zvolte **Soubor > Otevřít > Projekt/řešení** (Ctrl+Shift+O) a vyberte soubor řešení (`.sln` nebo `.slnx`) nebo soubor projektu. Soubor projektu se otevře ve vlastním řešení. Jak vytvořit nový projekt, popisuje stránka [Váš první projekt](first-project.md).

### Když už je OpenDevelop otevřený {#choose-a-window}

Od verze 6.0.1: pokud spustíte OpenDevelop znovu se soubory k otevření, například ze správce souborů nebo z příkazového řádku, zeptá se, **ve kterém okně** se mají otevřít. Vyberte jedno z otevřených oken nebo **Nové okno** a klikněte na **OK**. **Zrušit** neotevře nic. Řešení, projekt nebo složka se vždy otevře ve vlastním okně.

## Projekty musí být ve stylu SDK {#sdk-style}

OpenDevelop podporuje jen projekty ve stylu SDK. Soubor takového projektu uvádí sadu SDK, obvykle na prvním řádku:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Starý soubor projektu má `ToolsVersion`, sám importuje soubory jako `Microsoft.CSharp.targets` a uvádí každý zdrojový soubor. Často je vedle něj soubor `packages.config`. Takový projekt není podporován, i když se zdá, že něco z něj funguje. Nejdřív ho převeďte:

- **Nástrojem:** ve Visual Studiu ve Windows požádejte agenta GitHub Copilot pro modernizaci, aby vaše projekty převedl na styl SDK. Převede také `packages.config` na odkazy na balíčky. Viz [převod na styl SDK](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) v dokumentaci Microsoftu. Starší nástroj .NET Upgrade Assistant je zastaralý.
- **Ručně:** vytvořte nový projekt stejného typu a přidejte do něj své zdrojové soubory, balíčky a odkazy. Microsoft popisuje [soubor projektu](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Nástroj pro tuto příručku vyzkoušen nebyl.

Výjimkou jsou projekty C++ (`.vcxproj`). Potřebují doplněk a fungují jen ve Windows: viz [Projekty C++](cpp-projects.md).

## Otevření složky {#open-a-folder}

Příkaz **Soubor > Otevřít > Otevřít složku** otevře složku, která nepotřebuje řešení. Panel **Projekty** potom ukazuje **Zobrazení složky** s jejími soubory, bez `node_modules`, a uvádí to i název panelu. Tlačítko **Přepnout mezi řešeními a dostupnými zobrazeními** v panelu přepíná mezi složkou a řešeními, která v ní byla nalezena.

Zobrazení složky sleduje soubory a složky, které vytvoří, přejmenují nebo odstraní jiné programy, takže nepotřebujete příkaz **Aktualizovat**. Ověřeno v macOS s čipem Apple, ne ve Windows ani v Linuxu.

## Aplikace C# založené na souboru {#file-based-apps}

V IDE funguje i jediný soubor `.cs` s direktivami `#:`, který `dotnet run` spustí bez projektu. Otevřete jeho složku a potom soubor: editor ho analyzuje jako takový program. Příkaz **Sestavení > Sestavit aplikaci založenou na souboru** ho sestaví a příkaz **Sestavení > Převést aplikaci založenou na souboru na projekt** zapíše projekt do složky vedle souboru a soubor ponechá.

Soubor nemusí obsahovat direktivu: funguje i soubor `.cs`, který má příkazy nejvyšší úrovně nebo statickou metodu `Main`, pokud jeho složka nebo některá nadřazená složka neobsahuje projekt C# (`.csproj` nebo `.shproj`). V takovém případě soubor patří k tomuto projektu.

| Co chcete udělat | Příkaz |
|---|---|
| Ladit soubor se zarážkami | F5 nebo **Ladit aplikaci založenou na souboru** v místní nabídce editoru |
| Spustit ho v panelu **Terminál** | Ctrl+F5 (v macOS Alt+F5) nebo **Spustit aplikaci založenou na souboru** v místní nabídce editoru |

Oba příkazy místní nabídky fungují i bez otevřené složky nebo při otevřeném řešení. Když je řešení otevřené, spustí F5 toto řešení.

V otevřené složce spustí F5 a Ctrl+F5 soubor v aktivním editoru. Pokud tento soubor nelze spustit samostatně, vyhledají ve složce jiný program, například jediný soubor `.cs` tohoto druhu na její nejvyšší úrovni. Pokud jich je několik, OpenDevelop vás požádá, abyste otevřeli ten, který chcete spustit.

Chcete-li programu předat argumenty nebo proměnné prostředí, zvolte **Ladění > Nastavení spuštění aplikace založené na souboru**. Příkaz otevře soubor vedle programu, například `hello.run.json` pro `hello.cs`. Nastavte v něm `commandLineArgs`. Klávesy F5 a Ctrl+F5 ho použijí.

Vyzkoušeno s malým programem v testovací verzi 6.0.0 v macOS s čipem Apple: zarážka, proměnné i výstup fungovaly. Argumenty byly vyzkoušeny prostřednictvím automatizace IDE. Windows a Linux vyzkoušeny nebyly.

## Projekty Node {#node-projects}

OpenDevelop podporuje také projekty Node (`.nodeproj`). Ve složce se souborem `package.json` nabízí tlačítko **Přepnout mezi řešeními a dostupnými zobrazeními** vytvoření takového projektu.

Nový projekt se v macOS načte. Ve Windows a Linuxu to ověřeno nebylo.

## Přidání do projektu {#add-to-a-project}

Nabídka **Projekt** a místní nabídka panelu **Projekty** mají společné příkazy **Přidat**:

| Co chcete udělat | Příkaz |
|---|---|
| Vytvořit projekt v řešení | **Přidat > Nový projekt** |
| Vytvořit soubor ze šablony, například třídu | **Přidat > Nová položka** |
| Vytvořit prázdný soubor nebo složku | **Přidat > Nový soubor**, **Přidat > Nová složka** |
| Použít soubor nebo složku, které už existují | **Přidat > Přidat existující soubor**, **Přidat > Přidat existující složku** |

Některé příkazy se zobrazují jen tam, kde mají smysl. Například příkaz **Přidat > Nový projekt** je nabízen u řešení.

Od verze 6.0.1 nabízí **Přidat > Nová položka** šablony **Okno WPF**, **Uživatelský ovládací prvek WPF**, **Stránka WPF** a **Slovník prostředků WPF** a také **Formulář Windows** a **Uživatelský ovládací prvek Windows Forms**, v C# a Visual Basicu. Jsou na začátku seznamu a zobrazují se jen v projektu, který používá WPF nebo Windows Forms (`UseWPF` nebo `UseWindowsForms`). Nový soubor C# dostane kořenový obor názvů projektu následovaný názvy složek.

Nová složka se v panelu objeví hned a její název napíšete přímo do jejího řádku, stejně jako když něco [přejmenováváte](#rename).

### Přetahování, kopírování a přesouvání souborů {#drop-and-paste}

Soubory můžete do projektu přenést myší nebo přes schránku:

- **Z Průzkumníka nebo Finderu:** přetáhněte soubory nebo složky na projekt, složku nebo soubor v panelu **Projekty**, nebo je tam zkopírujte a vložte v panelu. OpenDevelop je zkopíruje do projektu.
- **V rámci panelu:** přetažením do jiné složky soubor přesunete. Podržením klávesy Ctrl ho zkopírujete. Soubor, který přetáhnete do jiného projektu, se zkopíruje.
- **Pomocí klávesnice:** v panelu fungují zkratky Ctrl+X, Ctrl+C a Ctrl+V.

Když přetáhnete soubor na jiný soubor projektu, OpenDevelop se zeptá, kam patří. Volba **Pod tento soubor** ho přiřadí k danému souboru, jako `Form1.Designer.cs` patří k `Form1.cs`. Volba **Do jeho složky** ho umístí vedle souboru.

Soubor se stejným názvem se nahradí jen po dotazu. Když přesunete, přejmenujete, zkopírujete, vyloučíte, zahrnete nebo odstraníte formulář nebo okno, platí to i pro jejich soubory návrháře a prostředků.

Panel také zobrazuje všechny soubory projektu, například stránky Razor, šablony stylů a obrázky.

Tato část vychází ze zdrojového kódu a poznámek k vydání. Vyzkoušena nebyla.

Panel sleduje soubory, které ve složce projektu vytvoří nebo odstraní jiný program. Můžete také v panelu kliknout pravým tlačítkem a příkazem **Aktualizovat** znovu načíst strom z disku.

### Nastavení způsobu sestavení souboru {#file-properties}

Vyberte soubor v panelu **Projekty**. Panel **Vlastnosti** obsahuje tato nastavení souboru:

- **Akce sestavení** určuje, co sestavení se souborem udělá, například `Compile`, `Content`, `Resource` nebo `None`. Seznam obsahuje akce projektu.
- **Kopírovat do výstupního adresáře** určuje, zda se soubor zkopíruje vedle programu.
- **Vlastní nástroj** a **Obor názvů vlastního nástroje** určují nástroj, který ze souboru vytváří kód, například u [textových šablon](text-templates.md).

Změna se hned zapíše do souboru projektu. Neplatí to pro projekty C++. Zatím to nebylo vyzkoušeno.

## Zobrazení typů a členů souboru {#types-in-a-file}

Soubor C# v projektu můžete v panelu **Projekty** rozbalit. Pod ním jsou jeho typy a pod typem jeho členy.

- Dvojitým kliknutím na typ nebo člen otevřete soubor na příslušném řádku. Jedno kliknutí ho jen vybere.
- Dvojitým kliknutím na samotný soubor ho otevřete, stejně jako dříve.
- Vybraný soubor otevře i klávesa Enter. Tato klávesa zatím vyzkoušena nebyla.

Seznam sleduje editor: když změníte kód, je seznam aktuální chvíli poté, co přestanete psát. Soubor nemusíte ukládat.

Kód, který `#if` v aktuální konfiguraci projektu vynechává, v seznamu není. Soubor, který obsahuje jen příkazy nejvyšší úrovně, nemá žádné typy k zobrazení. Soubory, které patří k sobě, například `Form1.Designer.cs`, zůstávají pod svým hlavním souborem nad typy.

Vyzkoušeno s třídami, záznamy, výčty a rozhraními v testovací verzi 6.0.0 v macOS s čipem Apple, prostřednictvím automatizace IDE. Vývojáři OpenDevelopu to vyzkoušeli ve Windows. Informace o zkompilovaném sestavení najdete v části [Hledání typu nebo členu](assemblies.md#find-a-type).

## Odstranění souborů {#delete}

Klikněte pravým tlačítkem na soubor nebo složku v panelu **Projekty** a zvolte **Odstranit**. Poprvé se OpenDevelop také zeptá, kam se mají odstraněné soubory ukládat: **Přesunout do koše** nebo **Trvale odstranit**. Volba **Zrušit** nic neodstraní a příště se dotaz zobrazí znovu. V macOS a Linuxu jde o systémový koš.

OpenDevelop si vaši odpověď zapamatuje. Chcete-li ji změnit, použijte možnost **Při odstraňování souborů používat koš** v části **Nástroje > Možnosti > Obecné > Otevření/uložení**. Pokud koš soubor nepřijme, zůstane soubor na svém místě.

V zobrazení složky fungují příkazy **Přejmenovat** a **Odstranit** pro soubory. Nabídka složky je neobsahuje.

Klávesa Delete udělá totéž s tím, co jste vybrali, i s několika soubory najednou. Na Macu je to klávesa s popiskem „delete“. Složka v panelu zůstane i po odstranění svého posledního souboru.

Tlačítko **Zobrazit všechny soubory** na panelu nástrojů v panelu projektů zobrazí i soubory, které k projektu nepatří. Chcete-li některý přidat, klikněte na něj pravým tlačítkem a zvolte **Zahrnout do projektu**. Tlačítko a příkaz klávesy Delete u posledního souboru složky byly vyzkoušeny v testovací verzi 6.0.0 v macOS prostřednictvím automatizace IDE. Samotná klávesa, několik souborů najednou ani příkaz **Zahrnout do projektu** vyzkoušeny nebyly.

Příkaz **Odstranit** v nabídce byl vyzkoušen v macOS s čipem Apple, ne ve Windows ani v Linuxu.

## Odebrání chybějícího souboru {#missing-files}

Projekt může uvádět soubor, který už na disku není. Chcete-li ho z projektu vyřadit, klikněte na něj pravým tlačítkem v panelu **Projekty** a zvolte **Odebrat** nebo **Odebrat z projektu**. Příkaz **Odebrat** byl vyzkoušen v macOS.

## Odkazy a balíčky {#references-and-packages}

Příkaz **Projekt > Přidat odkaz** přidá do vybraného projektu odkaz na jiný projekt nebo sestavení. Příkaz **Projekt > Spravovat balíčky** instaluje balíčky NuGet; viz [Sestavování](building.md#packages).

## Spouštěný projekt {#the-startup-project}

Příkazy pro spuštění a ladění spouštějí **spouštěný projekt**. Chcete-li ho změnit, klikněte pravým tlačítkem na projekt a zvolte **Nastavit jako spouštěný projekt**. Pokud řešení obsahuje více programů, klikněte pravým tlačítkem na řešení a zvolte **Konfigurovat spouštěné projekty**.

F5 (ladění) a Ctrl+F5 (spuštění bez ladicího programu) vždy spustí spouštěný projekt bez ohledu na to, co je vybráno v panelu **Projekty**.

Ve Windows ponechá Ctrl+F5 okno konzolového programu otevřené, dokud nestisknete klávesu. Vyzkoušeno to nebylo. V systémech macOS a Linux běží program v panelu **Terminál**, pokud nevypnete možnost **Spouštět konzolové programy v okně Terminál, které přijímá jejich vstup** v části **Nástroje > Možnosti > Ladění**.

F5 ladí každý projekt nastavený na **Spustit**, nejen první. Příkaz **Zastavit** je všechny ukončí a příkaz **Restartovat** je všechny znovu sestaví a spustí. Viz [Ladění několika programů](debugging.md#debug-several-programs). Při jednom spuštění se ladí jen jedna webová stránka a jedna aplikace pro Android; ostatní stránky se otevřou ve vašem běžném prohlížeči a další aplikace pro Android běží bez ladicího programu. Stránku, která se neladí, uvádí výstup Ladění.

Klávesa F5 a příkaz **Zastavit** byly vyzkoušeny se dvěma konzolovými projekty v macOS s čipem Apple a klávesy F5 a Ctrl+F5 při vybraném souboru nebo řešení ve Windows, vše s testovacími verzemi 6.0.0. Příkaz **Restartovat**, webové stránky ani aplikace pro Android vyzkoušeny nebyly.

Příkazy **Spustit projekt** a **Spustit projekt bez ladicího programu** ve stejné nabídce spustí jeden projekt bez ohledu na to, který projekt je spouštěný.

## Dockerfile a Containerfile {#dockerfile-and-containerfile}

Soubor s názvem `Dockerfile` nebo `Containerfile` patří mezi soubory projektu. Jiné soubory bez přípony, například `README` a `Makefile`, mezi ně nepatří.

Soubor `Dockerfile`, který byl při zkoušce zapsán do složky konzolového projektu mimo IDE, se objevil sám.

## Sdílené projekty {#shared-projects}

Sdílený projekt (`.shproj`) obsahuje zdrojové soubory, které jiné projekty kompilují jako své vlastní. Sám žádný výstup nemá. OpenDevelop ho načte: zobrazí se v panelu **Projekty** se svými soubory a projekt, který importuje jeho soubor `.projitems`, je sestaví. Vyzkoušeno s konzolovým projektem v macOS; soubory byly napsány ručně, ne vytvořeny v IDE.

## Úprava souboru projektu {#edit-the-project-file}

Klikněte pravým tlačítkem na projekt a zvolte **Upravit soubor projektu**, chcete-li jeho soubor `.csproj` změnit v editoru. Příkaz **Projekt > Možnosti projektu** otevře nastavení projektu v okně; viz [Možnosti projektu](building.md#project-options). Příkazem **Vlastnosti** zobrazíte vlastnosti vybrané položky.

Když od verze 6.0.1 změníte soubor, který projekt importuje, například `Directory.Build.props`, `Directory.Build.targets` nebo `Directory.Packages.props`, změna se projeví bez restartu. Funguje to i pro nový soubor s některým z těchto názvů a pro změnu provedenou Gitem nebo jiným editorem. OpenDevelop tyto soubory kontroluje, když se vrátíte do jeho okna, když některý z nich uložíte a po příkazu Git v IDE. Pro změny zvenčí musí být zapnutá volba **Zjišťovat vnější změny souborů** v části **Nástroje > Možnosti > Obecné > Otevření/uložení**, jako je tomu ve výchozím nastavení.

## Nalezení souborů na disku {#find-the-files-on-disk}

Tyto příkazy najdete po kliknutí pravým tlačítkem na projekt nebo soubor:

- **Otevřít složku v Průzkumníku** zobrazí složku ve vašem správci souborů. Od verze 6.0.1 se v macOS nazývá **Otevřít složku ve Finderu** a v Linuxu **Otevřít složku ve správci souborů**.
- **Otevřít výstupní složku** ukáže, kam sestavení zapisuje program.
- **Otevřít v terminálu** spustí v této složce terminál.

První dva příkazy používají správce souborů vašeho systému. V macOS a Linuxu vyzkoušeny nebyly.

## Přejmenování {#rename}

Klikněte pravým tlačítkem na soubor, složku, projekt nebo složku řešení v panelu **Projekty** a zvolte **Přejmenovat**. Klávesa F2 udělá totéž s vybranou položkou. Přejmenovat můžete i řešení. Nový název potom dostane i jeho soubor nastavení.

Nový název napíšete přímo do řádku stromu:

- Aktuální název je vybraný, u souboru jen část před první tečkou.
- Klávesa Enter nový název přijme, stejně jako kliknutí jinam. Klávesa Esc ponechá starý.
- Název, který není možný, se označí už během psaní a pod ním se zobrazí důvod. Klávesa Enter v tu chvíli nic neudělá. Pokud řádek opustíte, zůstane starý název a stavový řádek uvede proč.

Psaní v tomto místě zatím vyzkoušeno nebylo.

Soubor otevřený v editoru zůstane otevřený pod novým názvem, i se změnami, které jste neuložili. Zadáte-li název, který už má jiný soubor, nic se nezmění.

Nový název dostane jen soubor. Chcete-li přejmenovat třídu ve všech souborech, které ji používají, přečtěte si stránku [Editor](editor.md#rename).

S testovacími verzemi 6.0.0 bylo v macOS s čipem Apple prostřednictvím automatizace IDE vyzkoušeno přejmenování řešení, souboru, otevřeného souboru s neuloženými změnami a složky. Linux vyzkoušen nebyl.
