# Další doplňky (Preview)

Repozitář [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publikuje doplňky, které nejsou součástí balíčku OpenDevelopu. Když je potřebujete, nainstalujte je ze **Správce doplňků**.

> **Menší stabilita, menší podpora.** Tyto doplňky jsou méně stabilní než doplňky dodávané s OpenDevelopem. Mají také menší podporu. Počítejte s chybějícími částmi, nepřeloženými popisky a funkcemi, které nefungují na všech platformách. Problémy hlaste v [issues OpenDevelopu](https://github.com/lextudio/OpenDevelop/issues).

## Jejich instalace {#install-them}

OpenDevelop 6.0 repozitáři `lextudio/opendevelop-addins` důvěřuje hned od začátku. Jeho doplňky jsou uvedeny v části **Dostupné** v **Nástroje > Správce doplňků**. Pocházejí z vydání tohoto repozitáře na GitHubu jako soubory `.odaddin`.

1. Otevřete **Nástroje > Správce doplňků**.
2. Vyberte doplněk v seznamu **Dostupné** a zvolte **Instalovat**. Žádné potvrzovací dialogové okno se neobjeví.
3. Restartujte OpenDevelop. Doplněk se načte po restartu.

Správce nabízí nejnovější vydání repozitáře. Pokud stále zobrazuje starší nebo nezobrazuje nový doplněk, zvolte **Aktualizovat**: seznam může pocházet z dřívější návštěvy.

Aktuální vydání je `v6.0.2` a funguje s OpenDevelopem 6.0.0 a novějším. Přidává devět doplňků: Python, PowerShell, ladicí program pro Firefox, návrhář pro .NET MAUI, Aspire, Azure Functions, AWS Lambda, Google Cloud a Copilot CLI for Chat. Ostatní doplňky jsou stejné jako ve `v6.0.1`. Poznámky k vydání [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) a [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) uvádějí změny a známé problémy.

Doplněk, který nepodporuje váš systém, se nenainstaluje. V macOS zobrazí **C++ Binding** hlášení „Cpp Binding cannot be installed here: it supports only windows, and this is macos.“ **File Type Registerer** se v macOS také nenainstaluje.

29 doplňků z vydání `v6.0.2` dohromady představuje stahování o velikosti asi 330 MB. Z toho návrhář pro Uno a WinUI má 117 MB, návrhář pro .NET MAUI 87 MB a Stride Game Studio 70 MB.

## Doplňky {#the-addins}

Nainstaloval jsem 14 doplňků z vydání `v6.0.1` do OpenDevelopu 6.0.1 v macOS (čip Apple): všechny kromě Profiler, Pokrytí kódu, Container Manager, File Type Registerer, Stride Game Studio a C++ Binding. Všechny se načetly. Kde poslední sloupec uvádí `v6.0.1`, viděl jsem to v tomto vydání. Zbytek pochází z dřívějších testovacích sestavení a kandidátů na vydání, z macOS, pokud není uveden jiný systém. Ve Windows vývojáři nainstalovali Správcem doplňků tři doplňky z vydání `v6.0.0-rc12` do pozdní testovací verze 6.0.0: C++ Binding, Reporting a Workflow Designer. Všechny tři se načetly. O něco starší sestavení ostatních se tam také načetla. V Ubuntu vývojáři nainstalovali Workflow Designer a Code Coverage pomocí Správce doplňků: Workflow Designer použili, včetně jeho dialogových oken nad plovoucím oknem, a Code Coverage se pouze načetl.

| Doplněk | Co dělá | Kde ho najdete | Co se ukázalo |
|---|---|---|---|
| [Python](python.md) | Doplňování, spouštění, ladění a testy pro Python | Otevřete soubor `.py` | Obarvení a hlášení o ty |
| [PowerShell](powershell.md) | Doplňování, spouštění a ladění skriptů | Otevřete soubor `.ps1` | Doplňování funguje |
| [Ladicí program pro Firefox](web-projects.md#debug-in-firefox) | Ladí stránky ve Firefoxu | Konfigurace `launch.json` typu `firefox` | Nabízí se pro složku |
| [Návrhář pro .NET MAUI](maui-designer.md) | Navrhuje stránky MAUI | Otevřete soubor `.xaml` MAUI | Funguje, s mezerami |
| [Copilot CLI for Chat](chat.md#github-copilot) | Přidává GitHub Copilot do okna Chat | **Zobrazení > Chat** | Je uveden jako agent |
| HTTP Client | Odesílá požadavky ze souborů `.http` | **Nástroje > HTTP Client** | Funguje |
| Editor prostředků | Upravuje soubory `.resx` | Otevřete soubor `.resx` | Funguje |
| Nástroje pro regulární výrazy | Testuje regulární výrazy | **Nástroje > Nástroje pro regulární výrazy** | Funguje |
| [Hex Editor](#hex-editor) | Zobrazuje binární soubory šestnáctkově | **Otevřít v programu...** u souboru v panelu **Projekty** | Funguje |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Navrhuje aktivity Windows Workflow Foundation (CoreWF) | Otevřete soubor `.xaml` pracovního postupu | Funguje |
| MewUI Designer | Navrhuje okna Aprillz.MewUI | Otevřete soubor `.mxaml` | Funguje |
| [GTK Designer](#gtk-designer) | Navrhuje okna pro GTK 4 | Otevřete soubor `.ui` pro GTK 4 | Funguje ve Windows; `v6.0.1` i v macOS |
| [Návrhář pro Uno a WinUI](#uno-and-winui-designer) | Navrhuje XAML pro Uno Platform a WinUI | Otevřete soubor `.xaml` takového projektu | Novinka ve vydání `v6.0.1` |
| Diagram tříd | Kreslí typy projektu | **Diagram tříd** v kontextové nabídce projektu | Funguje, s mezerami |
| Profiler | Zaznamenává profily CPU a alokací | **Analýza > Profiler** | Funguje, s mezerami |
| Pokrytí kódu | Ukazuje, který kód testy spustily | **Analýza > Test > Spustit všechny testy s pokrytím kódu** | Funguje, s mezerami |
| Container Manager | Vypisuje kontejnery a obrazy | **Zobrazení > Kontejnery** | Částečně |
| [Google Cloud](google-cloud.md) | Zobrazuje `gcloud`, služby a protokoly Cloud Run a nasazuje do Cloud Run | **Nástroje > Google Cloud...** | Otevře se |
| [AWS Lambda](aws-lambda.md) | Zobrazuje `aws`, funkce a protokoly Lambda a nasazuje do Lambda | **Nástroje > AWS Lambda...** | Otevře se |
| [Azure Functions](azure-functions.md) | Vytváří a místně spouští projekty Azure Functions | **Nástroje > Azure Functions...** | Otevře se |
| [Aspire](aspire.md) | Vytváří aplikace Aspire, spouští AppHost a připojuje ladicí program | **Nástroje > Aspire...** | Funguje, s mezerami |
| Průzkumník databáze | Prochází databázová připojení | **Zobrazení > Průzkumník databáze** | Panel se otevře |
| Code Quality | Zobrazuje matice závislostí sestavení | **Analýza > Analyzovat kvalitu kódu** | Otevře se |
| Icon Editor | Upravuje soubory `.ico` | Otevřete soubor `.ico` | Funguje ve Windows; `v6.0.1` zobrazí ikonu i v macOS |
| AddIn Scout | Prochází načtený strom AddIn | **Nástroje > AddIn Scout** | Funguje ve vydání `v6.0.1` |
| File Type Registerer | Registruje typy souborů OpenDevelopu | **Nástroje > Možnosti > Obecné > Přidružení typů souborů** | Jen Windows |
| [Reporting](#report-designer) | Navrhuje sestavy | Otevřete soubor `.srd` | Funguje ve Windows, s mezerami; `v6.0.1` ho otevře i v macOS |
| [Stride Game Studio](#stride-game-studio) | Hostuje editory prostředků a scén Stride | Otevřete soubor `.sdpkg` hry Stride | Funguje, s mezerami |
| [C++ Binding](cpp-projects.md) | Otevírá a sestavuje projekty C++ | Otevřete soubor `.vcxproj` | Funguje ve Windows, s mezerami. Jen Windows |

Všech devět doplňků nových ve `v6.0.2` vývojáři nainstalovali Správcem doplňků do OpenDevelopu 6.0.2 v Ubuntu (ARM64). Všechny byly uvedeny a načetly se. Poslední sloupec říká, co se tam ukázalo. Více uvádějí stránky jednotlivých doplňků.

## Poznámky k jednotlivým doplňkům {#notes-per-addin}

### HTTP Client {#http-client}

Soubory `.http` mají obarvenou syntaxi. Umístěte kurzor na požadavek a zvolte **Nástroje > HTTP Client > Odeslat požadavek HTTP**, nebo stejný příkaz v nabídce po kliknutí pravým tlačítkem. Odpověď se otevře v novém dokumentu se stavovým řádkem, hlavičkami a tělem.

Všechny příkazy tohoto doplňku jsou v **Nástroje > HTTP Client**.

Dobře to funguje s projektem ASP.NET Core. Šablona `webapi` vytvoří `Api.http` s požadavkem `GET {{Api_HostAddress}}/weatherforecast/`:

1. Spusťte projekt pomocí **Spustit projekt bez ladicího programu**. Okno Výstup ukáže adresu, například `Now listening on: http://localhost:5104`. `@Api_HostAddress` na začátku `Api.http` má stejnou adresu.
2. Umístěte kurzor na řádek `GET` a odešlete ho. Odpověď ukáže `HTTP/1.1 200 OK` a předpověď ve formátu JSON.

Dokument s odpovědí se otevře jako nezměněný, takže **Uložit vše** ani sestavení po vás nežádají jeho uložení.

Požadavek, který selže, zobrazí okno s chybou a důvodem, například „Request failed: Connection refused (127.0.0.1:18766)“. Zavřete ho volbou **Pokračovat**.

### Editor prostředků {#resource-editor}

Zobrazuje **Název**, **Typ**, **Obsah** a **Komentář** každého prostředku s polem **Filtr**.

### Hex Editor {#hex-editor}

Binární soubor se otevře v textovém editoru. Chcete-li ho zobrazit šestnáctkově, klikněte na něj pravým tlačítkem v panelu **Projekty**, zvolte **Otevřít v programu...** a potom **Hex editor**.

Šestnáctkový editor zobrazuje posun, bajty a text, 16 bajtů na řádek, s popisky sloupců `0` až `F`. Když je editor úzký, vodorovný posuvník posouvá bajty a text a sloupec posunů zůstává na místě.

Textový sloupec zobrazuje za každý bajt jeden znak: tisknutelné znaky ASCII tak, jak jsou, a za ostatní bajty tečku.

Přetažením přes bajty v kterémkoli sloupci je vyberete. Výběr se v tomto sloupci zvýrazní a v druhém orámuje. Kliknutím na bajt na něj umístíte kurzor a tečkovaný rámeček označí tentýž bajt v druhém sloupci. Obojí funguje i při posunutém zobrazení. Kopírování bajtů vyzkoušeno nebylo.

### Workflow Designer a MewUI Designer {#workflow-designer-and-mewui-designer}

Oba se otevírají se zobrazením **Návrh** a zdrojovým zobrazením vedle sebe a s panelem nástrojů.

- **Workflow Designer:** Vytvořte pracovní postup z některé z jeho šablon, nebo otevřete soubor `.xaml`, který nějaký obsahuje. V konzolovém projektu uvádí panel nástrojů ve vydání `v6.0.1` 43 aktivit a stavový řádek hlásí počet aktivit v pracovním postupu.
- **MewUI Designer:** náhled vykresluje okno.

S vydáním `v6.0.1` v macOS jsem do konzolového projektu přidal pracovní postup ze šablony, přidal aktivitu **WriteLine** a spustil ho až do konce. Otevřel jsem také soubor `.mxaml`.

**Nalezení chyby v pracovním postupu.** Vyberte aktivitu a zvolte tlačítko **Zarážka** nad návrhem (Ctrl+E, B) a potom **Spustit**. Tlačítka vedle pokračují takto:

| Tlačítko | Co dělá | Klávesy |
|---|---|---|
| **Pokračovat** | Běží dál k další zarážce | Ctrl+E, D |
| **Krok** | Přejde na další aktivitu, i na vnitřní | Ctrl+E, S |
| **Krokovat bez vnoření** | Přejde na další aktivitu na stejné úrovni a vnitřní spustí bez zastavení | |
| **Krokovat s vystoupením** | Běží, dokud se neopustí aktivita kolem této | |

Zarážka zastaví před spuštěním své aktivity a zůstává u aktivity, i když pracovní postup změníte. Zobrazují se i kroky vývojového diagramu, které nejsou propojené. Vývojáři vyzkoušeli zarážku a **Krokovat bez vnoření** s vydáním `v6.0.0-rc12` ve Windows. Ostatní tlačítka a zbytek tohoto odstavce vycházejí z poznámek k vydání a ze zdrojového kódu.

Návrhové zobrazení ukazuje aktivitu, na které se běh zastaví.

Engine, který pracovní postup spouští, pochází z [Rehosted Workflow Designer](/cs/openavalon/showcase#rehosted-workflow-designer) od Andreie Orose.

### GTK Designer {#gtk-designer}

Přidává kartu **Návrh** k souborům `.ui` vytvořeným pro GTK 4. Soubory pro GTK 3 se otevírají jen v textovém editoru. Ve vašem počítači musí být nainstalováno GTK 4.

Objekt, který v návrháři přejmenujete, dostane nový název i v kódu a **Zpět** vrátí obojí. Vývojáři otevřeli okno pomocí návrháře ve Windows. Já jsem to nezkoušel.

Když táhnete ovládací prvek uvnitř kontejneru typu box, čára ukazuje, kam se umístí. Vyžaduje to OpenDevelop 6.0.1.

### Návrhář pro Uno a WinUI {#uno-and-winui-designer}

Je to návrhář XAML pro projekty Uno Platform ve Windows, macOS a Linuxu a pro projekty WinUI ve Windows, s Hot Reload. Než otevřete XAML projektu, projekt sestavte. Náhled projektu WinUI je vždy světlý. V části **Nástroje > Možnosti** ponechte hostitele Surface, který je výchozí: hostitel Microsoft WinUI není součástí doplňku. Tento doplněk jsem nainstaloval, ale žádný projekt jsem s ním neotevřel.

### Návrhář sestav {#report-designer}

Doplněk **Reporting** navrhuje sestavy, což jsou soubory `.srd`. Chcete-li vytvořit prázdnou, zvolte **Soubor > Nový > Soubor** a vyhledejte `report`. Sestava má tři karty: návrh, své XML v **XmlView** a náhled ve **WpfPreview**.

Pracujete myší:

- **Přidání položky:** přetáhněte ji z panelu **Panel nástrojů** do oddílu, nebo ji tam vyberte a nakreslete. K dispozici jsou `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` a `Image`.
- **Její změna:** přesuňte ji, i do jiného oddílu, nebo přetáhněte její úchyty. Nakreslením rámečku kolem několika položek je vyberete. Panel **Vlastnosti** ukazuje, co mají společného.
- **Další příkazy:** klikněte na položku pravým tlačítkem pro **Vyjmout**, **Kopírovat**, **Vložit**, **Odstranit** a **Zobrazit kód**. Na prázdném místě oddílu je jen **Vložit**. Samotné oddíly odstranit nelze.

Sestava ze SharpDevelopu 4 si při uložení zachová to, co tento návrhář nezná.

**Skupiny a řazení** se upravují ve **Vlastnostech** nebo v dialogovém okně. Náhled zobrazuje ukázkové řádky, ne data z vaší databáze, a exportuje do PDF.

Co nemusí fungovat podle očekávání:

- `sum()` v zápatí stránky sčítá všechny řádky sestavy, ne řádky stránky, stejně jako v SharpDevelopu 4.
- Položku s textem delším než 200 znaků se nemusí podařit odstranit.
- **Soubor > Otevřít** klávesami Ctrl+O nedělá nic, dokud má fokus návrh. Nejdřív klikněte do jiného panelu.

S vydáním `v6.0.1` v macOS jsem v návrháři otevřel sestavu vytvořenou ze šablony. Neupravoval jsem ji.

Zbytek vývojáři vyzkoušeli ve Windows s vlastními sestaveními OpenDevelopu a doplňku. S vydáním `v6.0.0-rc12` přesunuli položku, uložili sestavu a otevřeli nabídku po kliknutí pravým tlačítkem. Poslední dva body seznamu byly pozorovány s tímto vydáním.

### Stride Game Studio {#stride-game-studio}

Vývojáři OpenDevelopu otevřeli scény s vydáním `v6.0.0-rc9` v macOS. Najednou může být otevřena jen jedna hra Stride.

Hra vytvořená se starší verzí Stride potřebuje upgrade, například ze 4.3 na 4.4. OpenDevelop se nejdřív zeptá a vypíše, co se mění:

- **Přeskočit** nic nezmění. Hra se neotevře.
- **Upgrade** změní projekt a otevře hru. Původní soubor projektu se uchová ve složce `.stride-backup-` s časem vedle hry.

Upgrade může rozbít prostředky hry, proto hru předtím commitněte nebo zkopírujte. Po **Přeskočit** restartujte OpenDevelop: ve vydání `v6.0.0-rc9` se do té doby neotevře žádná hra Stride, i když zpráva říká, že můžete soubor zavřít a otevřít znovu.

Obě odpovědi jsem vyzkoušel s malou hrou bez prostředků v testovací verzi OpenDevelopu 6.0.0 v macOS s čipem Apple.

### Diagram tříd {#class-diagram}

V kontextové nabídce projektu v panelu **Projekty** zvolte **Diagram tříd**. Vytvoří `<project>.cd` a nakreslí typy projektu. Stavový řádek uvádí počet typů a jejich vztahů.

Vlastnosti, které `record` deklaruje ve svém primárním konstruktoru, se nezobrazují. Objeví se jen vlastnosti v těle záznamu.

### Profiler {#profiler}

**Analýza > Profiler > Profilovat aktuální projekt (CPU)** spustí spouštěný projekt a zobrazí malé okno „Collecting samples...“. Používejte program a potom zvolte **Zastavit a zobrazit sestavu**. Sestava se otevře jako `cpu.nettrace` s časovou osou a **Stromem volání**. Její soubory se uchovávají ve složce `.od/profiling` řešení.

U projektu ASP.NET Core tvořil většinu stromu volání proces `dotnet run` (`Microsoft.DotNet.Cli...`), ne webová aplikace. Profiler nebyl vyzkoušen s konzolovým ani desktopovým projektem.

### Pokrytí kódu {#code-coverage}

**Analýza > Test > Spustit všechny testy s pokrytím kódu** sestaví testy, spustí je s AltCover a otevře panel **Pokrytí kódu**.

U projektu xUnit vytvořeného ze šablony `xunit` panel uváděl sestavení testovacího frameworku (`xunit.core`, `Microsoft.TestPlatform...`) a hlásil, že žádný jejich kód nebyl navštíven. Šablona nemá žádný testovaný projekt. Pokrytí samostatného testovaného projektu vyzkoušeno nebylo.

### Container Manager {#container-manager}

Panel **Kontejnery** našel nástroj příkazového řádku `container` od Applu a zobrazil jeho verzi a počet, například „1 containers (1 running), 8 images“. Samotný seznam zůstal prázdný. **Nástroje > Container Manager...** vyzkoušeno nebylo.

Doplněk také obarvuje soubory Dockerfile. Viz [Zvýrazňování a doplňování v souborech Dockerfile](dockerfile.md).

**Ladění projektu .NET v kontejneru.** To jsem nezkoušel. Projekt musí cílit na .NET 10 nebo novější.

- **Přidat spouštěcí profil kontejneru** v kontextové nabídce projektu zapíše spouštěcí profil s `"commandName": "Docker"`. S tímto profilem F5 ladí projekt v novém linuxovém kontejneru a Ctrl+F5 ho tam spustí. Kontejner se po skončení programu odstraní.
- **Připojit ladicí program** v seznamu kontejnerů připojí ladicí program k programu .NET v běžícím kontejneru.
- C# [Hot Reload](debugging.md#change-code-while-it-runs) v kontejneru funguje. S F5 nepotřebuje nic navíc. U **Připojit ladicí program** musel být kontejner spuštěn s `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` a musí v něm běžet stejné sestavení, jaké je ve výstupní složce projektu. Pokud ne, obsahuje výstup **Ladění** řádek, který začíná „No Hot Reload:“ a uvádí důvod, a můžete ladit bez něj.
- Těsně po otevření projektu se jeho odkazy ještě načítají. OpenDevelop vás pak může požádat, abyste za chvíli změnu použili znovu.

Hot Reload byl otestován s konzolovou aplikací .NET 10 v `container` od Applu v macOS s čipem Apple. Webové projekty, Docker, Podman, Windows a Linux testovány nebyly.

### Průzkumník databáze {#database-explorer-and-chat}

Panel zobrazuje **Přidat připojení...** a uzel **Databáze**. Vývojáři vytvořili připojení k SQLite v Linuxu a macOS. Já jsem žádné nevyzkoušel.

[Chat](chat.md) je součástí OpenDevelopu, ne doplňkem, který instalujete.

### Code Quality {#code-quality}

Otevírá **Code Quality Analyzer** s kartou **Dependency Matrix**, tlačítky **Přidat sestavení** a **Add Current Project Assembly** a textem „Please select an assembly“. Načtení sestavení vyzkoušeno nebylo.

### Nástroje pro regulární výrazy {#regular-expressions-toolkit}

Otevírá se jako karta dokumentu. Do **Regex** napište vzor a do pole níže nějaký text a potom zvolte **Najít**. Shody se vypíšou se svými údaji **Hodnota**, **Index**, **Konec**, **Délka** a **Skupiny**. Vyzkoušeno bylo jen **Najít**.

### AddIn Scout {#addin-scout}

Karta se otevře se seznamem doplňků a jejich cest vlevo a podrobnostmi vpravo.

### Icon Editor {#addins-that-did-not-work}

Zobrazuje obrázky ikony ve všech velikostech a barevných hloubkách. Vývojáři ho vyzkoušeli ve Windows a já jsem otevřel ikonu s vydáním `v6.0.1` v macOS.

### Pravidla StyleCop {#stylecop}

Doplněk Source Analysis, který kontroloval kód pomocí StyleCop, už není vydáván. Pokud ho máte, odeberte ho ve **Správci doplňků**. Není potřeba: [přidejte balíček NuGet](packages.md#add-a-package) `StyleCop.Analyzers` do svého projektu C#. Při sestavení kompilátor hlásí pravidla jako upozornění s čísly, například SA1300. Verzi 1.2.0-beta.556 tohoto balíčku jsem vyzkoušel s malým konzolovým projektem v macOS a `dotnet build`, ne v IDE.

## Odebrání doplňku {#remove-an-addin}

Vyberte ho v seznamu **Nainstalované**, zvolte **Odinstalovat** nebo **Zakázat** a potom restartujte. Viz [Doplňky](addins.md).
