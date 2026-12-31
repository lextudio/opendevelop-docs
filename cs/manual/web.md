---
description: Používejte bezplatné IDE OpenDevelop v prohlížeči Chrome nebo Edge bez instalace. Co funguje, co ne, kde prohlížeč uchovává vaše soubory a jak o ně nepřijít.
---

# OpenDevelop v prohlížeči

Webová verze je IDE na webové stránce: [ide.opendevelop.net](https://ide.opendevelop.net/). Není nic k instalaci, ani .NET. Editor, kompilátor i vaše programy běží v prohlížeči na vašem počítači. Kdykoli chcete vyzkoušet nápad, [vytvořte nový projekt](#make-a-project). Můžete také [otevřít repozitář na GitHubu](#open-a-repository) podle jeho adresy.

::: warning Toto je verze Preview
Je to vývojové sestavení. Může být novější než poslední vydání a není tak stabilní jako desktopová verze. Projekty, na kterých záleží, uchovávejte ve [složce svého počítače](#where-your-files-are) nebo je odešlete (push) na GitHub. Pro každodenní práci si [nainstalujte OpenDevelop](installation.md).
:::

## Kdy použít desktopovou verzi {#desktop-version}

Webová verze se hodí k vyzkoušení nápadu v novém projektu kdykoli, k prohlížení repozitáře a pro malé programy. [Nainstalujte desktopovou verzi](installation.md), když chcete:

- spouštět programy ASP.NET Core nebo testy jednotek
- měnit kód za běhu programu pomocí Hot Reload
- publikovat program
- pracovat s programovacími agenty v panelu **Chat** nebo instalovat doplňky
- použít jiný server Git než GitHub

[Tato tabulka](../features/mobile-and-web.md#at-a-glance) porovnává všechny verze a [seznam níže](#what-does-not-work) uvádí podrobnosti.

## Open source bez skrytého serveru {#open-source}

- **Kód může získat kdokoli.** OpenDevelop je open source pod licencí MIT, webová verze včetně: tady je [její zdrojový kód](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) a tady [hotový web](https://github.com/lextudio/opendevelop-web). Můžete ho číst, sestavit, změnit a [umístit na vlastní server](web-server.md). Historie repozitáře webu uvádí commit OpenDevelopu, z něhož byla každá aktualizace sestavena.
- **Celá práce na programu na jedné stránce.** Vytvořte projekt nebo ho naklonujte, upravujte ho, navrhujte jeho okna, sestavujte, spouštějte a laďte ho a odešlete své změny. [Tabulka níže](#project-types) říká, co funguje pro který projekt.
- **Vše běží v izolovaném prostředí (sandboxu) prohlížeče.** IDE, kompilátory i vaše programy jsou WebAssembly v prohlížeči Chrome nebo Edge. Žádný náš účet neexistuje.
- **Server dělá dvě věci.** Posílá soubory webu. A když používáte Git s GitHubem, předává požadavky Gitu, protože GitHub neodpovídá stránkám jiných webů. To, co klonujete nebo odesíláte, pak prochází přes něj, ale nemá kód, který by to ukládal. [Stránka o soukromí](../privacy.md#opendevelop-in-the-browser) říká, co může Cloudflare zaznamenávat. Můžete si přečíst také [jeho program](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Nemusíte nám věřit na slovo. Otevřete vývojářské nástroje prohlížeče a podívejte se na kartu **Network**. Kromě samotného webu IDE kontaktuje nuget.org a zdroje balíčků, které jste přidali, když hledáte nebo obnovujete balíčky. Požadavky Gitu jdou na web na adresy začínající `/github/`. Program, který spustíte, může sám kontaktovat jiné servery. Viz [stránka o soukromí](../privacy.md#opendevelop-in-the-browser).

## Co potřebujete {#what-you-need}

- Aktuální Chrome nebo Edge na počítači se zapnutou grafickou akcelerací. Firefox, Safari a telefony nefungují.
- Obrazovku 1440 × 900 nebo větší. Pro návrháře je lepší 1920 × 1080. Jsou to rozměry po změně měřítka vaším systémem: obrazovka 2880 × 1800 při 200 % se počítá jako 1440 × 900. Stránka se nespustí na obrazovce, jejíž kratší strana je menší než 500.
- Dobré připojení pro první návštěvu: asi 90 MB, než se zobrazí okno, a asi 130 MB navíc při otevření prvního projektu, pro sadu .NET SDK, sestavení a službu C#. Tato čísla jsou spočítána ze souborů webu. Prohlížeč si soubory ponechává, takže pozdější návštěvy začínají rychleji.

Na menší obrazovce udělejte návrháři místo: zapněte [automatické skrývání](windows.md) u panelů, jako je **Výstup** a **Změny Git**, nebo je zavřete.

Pokud prohlížeč nebo obrazovka nemohou OpenDevelop spustit, stránka řekne, co chybí, dřív, než začne velké stahování, a odkáže na desktopovou verzi.

## Vyzkoušejte nápad v novém projektu {#make-a-project}

Když chcete něco vyzkoušet, vytvořte nový projekt. Nepotřebuje přihlášení, instalaci ani složku vašeho počítače. Zvolte vhodnou šablonu:

| K vyzkoušení | Šablona |
|---|---|
| Kus kódu, algoritmus nebo balíček NuGet | **Console App** |
| Okno s XAML | **OpenAvalon WPF Application** |
| Formulář s ovládacími prvky | **OpenAvalon Windows Forms App** |
| Kód, který sdílí několik programů | **Class Library** |

Každá je k dispozici pro C#, Visual Basic a F#. [Tato tabulka](#project-types) říká, co pro kterou funguje.

Pro konzolový program jsou kroky tyto. Liší se od [kroků desktopové verze](first-project.md).

1. Zvolte **Soubor > Nový > Řešení**, vyberte **Console App** a zvolte **Další**. Je-li seznam krátký, obsahuje jen šablony, které jste použili dřív: zvolte **Všechny typy projektů**.
2. Zadejte název `HelloWorld`. Ponechte umístění `/home/OpenDevelop Projects`, které je v prohlížeči, nebo zadejte složku svého počítače pod `/folders`: viz [níže](#open-a-folder-of-your-computer).
3. Ponechte vybrané **Vytvořit adresář pro řešení** a zvolte **Vytvořit**. Projekt, který leží přímo v `/home` nebo `/folders`, se nesestaví.
4. U prvního projektu stránka stáhne sadu .NET SDK a píše **Loading the .NET SDK…**. Počkejte, dokud nebude projekt v panelu **Projekty**. Potom se otevře jeho hlavní zdrojový soubor.
5. Stiskněte Ctrl+F5. Program se sestaví a běží v panelu **Terminál**, protože tu žádné okno konzoly není.
6. Stisknutím F5 ho laďte. Ladicí program je vytvořený pro prohlížeč a [umí méně](#what-does-not-work) než ten v desktopové verzi.

Chrome a Edge si některé zkratky ponechávají pro sebe, například Ctrl+N, Ctrl+T a Ctrl+W. Pro tyto příkazy použijte nabídky.

Projekt WPF nebo Windows Forms se spouští stejně. Jeho okno nebo formulář se otevře v návrháři, s výjimkou formuláře v F#, a [program běží na vlastní kartě](#run-a-wpf-program).

Chcete-li vyzkoušet balíček, zvolte **Projekt > Spravovat balíčky...**. Chcete-li projekt uchovat, [zkopírujte ho na disk nebo ho odešlete (push)](#where-your-files-are).

### Pokud se učíte C# {#learn-csharp}

Svůj první program můžete napsat a spustit, aniž byste kvůli němu nastavovali počítač. Nepotřebujete Visual Studio, Visual Studio Code, sadu .NET SDK ani účet: otevřete stránku, vytvořte **Console App** a stiskněte Ctrl+F5. Doplňování, označování chyb a ladicí program se zarážkami jsou k dispozici od začátku. Pomůže to i na počítači, kam nesmíte instalovat programy, pokud má Chrome nebo Edge.

Visual Studio Code má také webovou verzi, ale ta je určena ke čtení a úpravám. Jeho [dokumentace](https://code.visualstudio.com/docs/setup/vscode-web) říká, že terminál a ladicí program v ní k dispozici nejsou, a pro spouštění kódu doporučuje desktopovou aplikaci, GitHub Codespaces nebo tunel na jiný počítač. OpenDevelop sestavuje, spouští a ladí váš program přímo na stránce, bez počítače v pozadí.

Než začnete, vězte toto: první návštěva znamená [velké stahování](#what-you-need) a vaše programy jsou jen v tomto prohlížeči, dokud je [neuložíte jinam](#where-your-files-are).

## Vyzkoušejte ukázku {#try-a-sample}

1. Zvolte **Soubor > Otevřít > Projekt/řešení**. Okno začíná ve složce `samples`.
2. Otevřete `Menu` a vyberte `Menu.csproj`. OpenDevelop se zeptá, zda složce důvěřujete; zvolte **Důvěřovat složce**.
3. Stiskněte Ctrl+F5. Program se sestaví a spustí v panelu **Terminál**, kde se zeptá na vaše jméno.
4. Chcete-li ho ladit, nastavte zarážku v `Program.cs` a stiskněte F5. Viz [Ladění](debugging.md).

Další ukázky jsou `FSharp`, `VisualBasic` a `Mouse`.

## Otevření repozitáře na GitHubu {#open-a-repository}

### Z IDE {#from-the-ide}

1. Zvolte **Soubor > Otevřít repozitář GitHub**, nebo tlačítko na Úvodní stránce.
2. [Přihlaste se](#github-sign-in). Okno potom vypíše vaše repozitáře.
3. Některý vyberte, nebo do pole **Repozitář** zadejte `owner/name` nebo adresu na github.com. Můžete zvolit jinou větev.
4. Zvolte **Klonovat**. OpenDevelop repozitář naklonuje včetně submodulů a otevře ho.

### Podle adresy {#by-an-address}

Za `https://ide.opendevelop.net/open/` napište vlastníka a název repozitáře:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Tuto adresu otevřete v prohlížeči Chrome nebo Edge. Zatímco se IDE načítá, stránka vás požádá o přihlášení na GitHubu. Zvolte **Přihlásit se** a v okně, které se otevře, povolte aplikaci **OpenDevelop Web**. Viz [Přihlášení na GitHubu](#github-sign-in).
2. Repozitář se naklonuje včetně submodulů a stránka ukazuje průběh. **Zrušit** ho zastaví.
3. OpenDevelop se zeptá, zda složce důvěřujete. Potom otevře řešení. Pokud žádné není, otevře projekt nebo README.

Klon je v `/home/repos/<owner>/<repository>`, v prohlížeči. Otevřete-li stejnou adresu znovu, OpenDevelop otevře tento klon s vašimi změnami a nestahuje ho znovu. Nové commity získáte pomocí `git pull`.

### Odkaz na vlastní repozitář {#link-to-your-repository}

S takovou adresou v souboru README mohou ostatní otevřít váš projekt bez instalace čehokoli. Zkopírujte tento řádek a doplňte vlastníka a název svého repozitáře:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Návštěvníci potřebují Chrome nebo Edge na počítači a musí se přihlásit na GitHubu, i u veřejného repozitáře. Uveďte to vedle odkazu.
- Odkaz nejdřív otevřete sami a projekt tam sestavte. [Nefunguje každý projekt](#project-types).

## Použití Gitu {#git}

[Změny Git a Git Workbench](git.md) fungují jako v desktopové verzi: přidávání do indexu, commit, porovnávání souborů a prohlížení historie. V panelu **Terminál** můžete také psát příkazy `git`. Na stránce je [samotný Git](https://github.com/lextudio/web-git), verze 2.98. Před prvním commitem Gitu řekněte, kdo jste, a použijte jméno a adresu, které mají commity uvádět:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Potom ve složce repozitáře:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Fungují také větve, `merge`, `rebase`, `stash`, `tag`, `submodule` a klony s `--depth`. Co potřebuje jiný program, nefunguje: hooky, SSH, Git LFS, stránkovač a editor. Zprávu commitu proto zadejte pomocí `-m`.

Když jste vy i někdo jiný udělali commity, `git pull` se zeptá, jak je spojit. Použijte `git pull --rebase` nebo `git pull --no-rebase`.

Chcete-li Git použít v novém projektu, napište v jeho složce `git init`. Nové projekty nemají `.gitignore`, proto před prvním `git add .` vytvořte soubor s řádky `bin/`, `obj/` a `.od/`.

- Fungují jen repozitáře na github.com přes HTTPS. Adresa SSH na GitHubu se použije jako adresa pro HTTPS.
- Ve [složce vašeho počítače](#open-a-folder-of-your-computer) Git není, protože její `.git` zůstává mimo stránku. Použijte tam Git svého počítače.
- Celý repozitář se musí vejít do paměti prohlížeče a jeden push může mít nejvýše asi 100 MB.
- Repozitář, který se otevře, se přesto nemusí sestavit. U projektu Uno Platform došla při obnovování balíčků paměť.

### Přihlášení na GitHubu {#github-sign-in}

Všechno, co jde na GitHub, vyžaduje přihlášení: klonování, i veřejného repozitáře, `git pull` a `git push`. Stránka o něj požádá, když je potřeba, a přihlašujete se na vlastní stránce GitHubu. Můžete se přihlásit i sami: zvolte **Přihlásit se** na pravém konci řádku nabídek. Tabulka ukazuje, co funguje bez přihlášení a s ním. Potom je tam váš obrázek a jméno s nabídkou pro správu přístupu a odhlášení.

**OpenDevelop Web** je GitHub App a web neuchovává žádný účet ani heslo. Přihlášení je jen v paměti stránky. Končí, když stránku zavřete nebo znovu načtete, a nejpozději po osmi hodinách.

| Chcete-li | Potřebujete |
|---|---|
| Klonovat veřejný repozitář | Přihlášení |
| Klonovat soukromý repozitář | Přihlášení a aplikaci nainstalovanou pro tento repozitář |
| Odeslat změny (push) | Přihlášení, aplikaci nainstalovanou pro tento repozitář a právo do něj zapisovat |

Pokud aplikace pro repozitář nainstalovaná není, zvolte **Spravovat přístup k repozitářům** v nabídce pod svým jménem. Adresu má i chybová zpráva příkazu `git`. GitHub vám umožní zvolit, které repozitáře smí aplikace používat. Chcete-li změnit repozitář někoho jiného, nejdřív si na GitHubu vytvořte jeho fork a otevřete svůj fork.

Pro nové projekty, složky vašeho počítače, commity ani pro úpravy, sestavování, spouštění a ladění přihlášení nepotřebujete.

Vývojáři otestovali **Přihlásit se** a **Otevřít repozitář GitHub** s programem, který GitHub zastupuje, zatím ne se samotným GitHubem.

## Které projekty fungují {#project-types}

**Soubor > Nový > Řešení** nabízí všechny typy z této tabulky kromě posledních dvou. Nový konzolový program nebo knihovna jsou pro .NET 11 a nový program WPF pro .NET 10, pokud nezvolíte jiný **Framework**. Oba druhy běží.

| Projekt | Úpravy | Sestavení | Návrh | Spuštění | Ladění |
|---|---|---|---|---|---|
| **Console App** v C#, Visual Basic nebo F# | Ano | Ano | | Ano, v panelu **Terminál** | Ano |
| **Class Library** v C#, Visual Basic nebo F# | Ano | Ano | | Z programu, který ji používá | Z konzolového programu, který ji používá |
| **OpenAvalon WPF Application** v C# nebo Visual Basic | Ano | Ano | Ano | Ano, na [vlastní kartě](#run-a-wpf-program) | [Ano](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** v F# | Ano | Ano | Nevyzkoušeno | Ano, na [vlastní kartě](#run-a-wpf-program) | [Ano](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** v C# nebo Visual Basic | Ano | Ano | [Ano](#design-a-form) | Ano, na [vlastní kartě](#run-a-wpf-program) | [Ano](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** v F# | Ano | Ano | Ne, formulář napište v kódu | Ano, na [vlastní kartě](#run-a-wpf-program) | [Ano](#debug-a-wpf-program) |
| Testovací projekty (xUnit, NUnit, MSTest) | Ano | Ano | | Ne | Ne |
| ASP.NET Core a Node.js | Jako text | Ne | | Ne | Ne |

Existující projekty posledních dvou typů můžete otevřít, ale k jejich spuštění použijte [desktopovou verzi](installation.md).

## Návrh formuláře Windows Forms {#design-a-form}

Nový projekt Windows Forms otevře svůj formulář v [návrháři](designers.md#windows-forms-programs) se zdrojovým kódem pod ním. Přetáhněte ovládací prvky z panelu **Panel nástrojů** na formulář, měňte je v panelu **Vlastnosti** a dvojitým kliknutím na tlačítko napište jeho obslužnou rutinu kliknutí.

- **Nový projekt jednou sestavte.** Do té doby může řádek pod formulářem hlásit, že typ `System.ComponentModel.Container` nebyl nalezen. Sestavení ho odstraní.
- Ovládací prvky z vlastního projektu se ve formuláři také zobrazí po sestavení.

## Spuštění programu WPF nebo Windows Forms {#run-a-wpf-program}

Stiskněte Ctrl+F5, nebo zvolte **Ladění > Spustit bez ladění**. Program se otevře na nové kartě prohlížeče.

- Pokud se žádná karta neotevře, prohlížeč ji zablokoval. Klikněte na odkaz **Show** s názvem programu, který se pak objeví na stránce IDE.
- Všechna okna programu jsou na této jediné kartě. Program skončí, když zavřete jeho poslední okno nebo kartu.
- Soubory, které program změnil, se do IDE vrátí, když skončí tímto způsobem. Zastavíte-li ho z IDE, tyto změny se ztratí.
- Karta na pozadí stojí, takže program, který neladíte, čeká, zatímco se díváte na IDE.
- Okna vykresluje vlastní verze OpenAvalon stránky, ne verze, kterou jmenuje váš projekt.
- U Windows Forms je karta obrazovkou: každý formulář v ní má záhlaví a můžete ho tam přesouvat, měnit jeho velikost, maximalizovat a minimalizovat, ale ne ho z ní vytáhnout. Přetahování funguje uvnitř programu, ne z jiných oken ani do nich.

### Ladění programu WPF nebo Windows Forms {#debug-a-wpf-program}

Stiskněte F5. Program se otevře ve vlastním okně prohlížeče, takže ho můžete umístit vedle IDE. Zarážky, lokální proměnné a krokování fungují jako u konzolového programu a okno programu nepřijímá vstup, když je program zastaven. Shift+F5 program ukončí a zavře jeho okno.

**Ladění > Přerušit** zastaví takový program jen tehdy, když se v jeho okně něco stane, například když kliknete na tlačítko.

V projektu F# pro WPF je chyba v XAML jen ve výstupu sestavení. Panel **Seznam chyb** jen hlásí, že sestavení selhalo.

## Otevření složky vašeho počítače {#open-a-folder-of-your-computer}

1. Zvolte **Soubor > Otevřít > Projekt/řešení** a potom **Open a folder of this computer...**. Složku můžete také přetáhnout na stránku.
2. Prohlížeč se zeptá, zda stránka smí soubory vidět a měnit. Povolte to.
3. Složka je nyní v `/folders` pod vlastním názvem. Otevřete tam svůj projekt.

Co uložíte, jde na váš disk, a co tam změní jiné programy, přijde na stránku. Pokud se soubor změnil na obou stranách, OpenDevelop se zeptá, kterou verzi ponechat. Odstraníte-li víc než deset souborů, zeptá se, než je odstraní na disku.

- `bin`, `obj`, `.git` a `node_modules` se nevyměňují. V takové složce proto [Git není](#git).
- Složka může mít až 20 000 souborů a 1 GB. Soubory větší než 100 MB se vynechávají.
- Při další návštěvě se prohlížeč může zeptat na povolení znovu.

## Kde jsou vaše soubory {#where-your-files-are}

| Soubory | Kde | Kdy zmizí |
|---|---|---|
| Složka vašeho počítače, kterou jste otevřeli | Na vašem disku | Jako u jakéhokoli jiného programu |
| Všechno ostatní: nové projekty, klony repozitářů, balíčky, nastavení | V tomto prohlížeči, na tomto počítači, pro tuto adresu | Když odstraníte data prohlížeče pro `ide.opendevelop.net` nebo zavřete anonymní okno |

**Vymazání dat webu odstraní vaše projekty a klony se všemi commity, které jste neodeslali (push).** Na našem serveru se nic neukládá, takže je nikdo nevrátí a jiný prohlížeč ani počítač je nezobrazí. Včas odešlete commity pomocí `git push` nebo projekt zkopírujte na disk. Chcete-li projekt přesunout z prohlížeče na disk, otevřete složku svého počítače a projekt zkopírujte v panelu **Terminál**, například pomocí `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Používejte jednu kartu. Druhá oznámí, že OpenDevelop je otevřen na jiné kartě, a vaše změny neuchovává.

## Co funguje {#what-works}

- Úpravy C# a Visual Basic s doplňováním a označováním chyb. F# má jen obarvení.
- Sestavování, spouštění a ladění konzolových programů v C#, Visual Basic a F# s podmíněnými zarážkami, krokováním, zásobníkem volání, proměnnými a výjimkami.
- Návrh oken WPF v projektech, které používají [OpenAvalon](../ui-framework/use-openavalon.md), a [spouštění a ladění těchto programů](#run-a-wpf-program) v C#, Visual Basic a F#. Návrhář s projekty F# vyzkoušen nebyl.
- [Návrh formulářů Windows Forms](#design-a-form) v C# a Visual Basic a [spouštění a ladění programů](#run-a-wpf-program) v C#, Visual Basic a F# v projektech, které používají OpenAvalon.
- [Klonování repozitáře na GitHubu](#open-a-repository) a [používání Gitu](#git) v IDE i v panelu **Terminál**.
- Obnovování balíčků NuGet z nuget.org. Jiný zdroj balíčků funguje jen tehdy, když umožňuje webovým stránkám ho číst (CORS).
- Prohlížení sestavení [dekompilátorem](assemblies.md). Kód získáte tak, že na složku sestavení **Zdrojový kód** kliknete pravým tlačítkem a zvolíte **Stáhnout zdrojový kód (.zip)**. Soubor obsahuje všechny soubory C#, ale žádný soubor projektu ani prostředky, takže ho tak, jak je, nesestavíte.
- Panel **Terminál** s malou sadou příkazů, mezi nimi `dotnet build` a `dotnet run`. Ostatní uvidíte po napsání `help`.

## Co má desktopová verze a tato nemá {#what-does-not-work}

- **Váš program:** programy ASP.NET Core neběží. Program nemůže spouštět jiné ani otevírat síťové sokety. `dotnet publish` není: chcete-li program publikovat, použijte desktopovou verzi. Soubory C# bez projektu neběží.
- **Ladicí program:** bez Hot Reload, bez připojování k procesu, bez výpisů paměti, bez **Set Next Statement**, bez lambd ve sledovaných výrazech a bez vnořování do kódu bez symbolů, například do samotného .NET.
- **Testy:** panel **Testy jednotek** je nespouští.
- **Git:** jediný server je [GitHub](#git) a nejsou tu hooky, SSH ani Git LFS.
- **Nástroje:** žádný Chat, C# a F# Interactive, nástroje pro Android a iOS ani jazykové servery pro jiné jazyky. Nelze instalovat doplňky.
- **Sada SDK:** stránka má jednu sadu .NET 11 SDK. Jinou zvolit nelze.

## Soubory projektů, které se ptají na systém {#msbuild}

Projekt může mít podmínky pro operační systém a kroky, které spouštějí jiné programy. Ve webové verzi vidí MSBuild toto:

| Výraz | Hodnota |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, také s `'Linux'` nebo `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Oddělovač adresářů je `/`. Nespoléhejte se zde na `$(NETCoreSdkRuntimeIdentifier)`: jeho hodnota o prohlížeči nic neříká a může se změnit.

Podmínka jako `'$(OS)' != 'Windows_NT'` je tedy pravdivá, ale neexistuje žádný shell ani systémový příkaz. Úloha `Exec` nebo jiná úloha, která spouští program jako Git nebo npm, selže s chybou MSB6003, která říká, že `sh` se nepodařilo spustit. S `ContinueOnError="true"` je to upozornění a sestavení pokračuje.

Chcete-li takový krok vynechat jen ve webové verzi, ptejte se na prohlížeč:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Na desktopu krok běží jako dřív. Výše uvedené hodnoty, tuto podmínku a chybu jsem ověřil na veřejném webu 26. prosince 2026 se sadou .NET SDK 11.0.101 a podmínku také v macOS, kde krok běží.

## Spouštějte jen kód, kterému důvěřujete {#only-run-code-that-you-trust}

Program dostane jen soubory otevřeného řešení. Běží ale na stejné adrese jako IDE a jeho kód, který používá vlastní funkce prohlížeče, může číst a měnit všechno, co prohlížeč pro tuto adresu uchovává: vaše ostatní projekty tam a nastavení. Projekt od někoho jiného si proto před spuštěním prohlédněte, stejně jako na desktopu. Viz [Proč se OpenDevelop ptá, zda důvěřujete složce](workspace-trust.md).

## Když se zastaví {#if-it-stops}

- Když se OpenDevelop zastaví kvůli chybě, stránka se sama spustí znovu. Pokud se to stane dvakrát během tří minut, nabídne **Start again** a **Start with nothing open**.
- Uložené soubory se zachovají. Vrátí se i text, který jste neuložili, také poté, co jste kartu zavřeli. Text, který se nepodařilo obnovit, je ve složce `/home/unsaved-` s časem v názvu.
- Když existuje nová verze webu, stránka to oznámí. **Load it now** vaše soubory zachová.

## Použití vlastního serveru {#use-your-own-server}

[Webovou verzi můžete umístit na vlastní server](web-server.md), například abyste sami rozhodovali, kdy se změní.

## Licence a soukromí {#licenses-and-privacy}

Viz [licence](https://ide.opendevelop.net/licenses/) všeho, co stránka posílá. Git má vlastní licenci, GPL 2, a [jeho zdrojový kód je také veřejný](https://github.com/lextudio/web-git). Viz také [stránka o soukromí](../privacy.md#opendevelop-in-the-browser).

## Co bylo vyzkoušeno {#what-was-tried}

Dne 23. prosince 2026 jsem vyzkoušel vývojové sestavení v prohlížeči Chrome v macOS: ukázku, sestavování, spouštění a zarážky ve třech jazycích, složku počítače, dekompilátor, aktualizaci balíčku, uložené soubory po opětovném načtení a druhou kartu. Dne 26. prosince 2026 jsem vyzkoušel veřejný web v macOS v prohlížeči založeném na Chromiu, který je součástí jiného programu: ukázku C# se zarážkou a krokováním, nový konzolový projekt, příkazy v panelu **Terminál** a nový projekt WPF v C#. Změnil jsem jeho okno v XAML, viděl změnu v návrháři, spustil program a ladil ho se zarážkou v obslužné rutině kliknutí tlačítka. Po opětovném načtení tam soubory stále byly. Tento prohlížeč neumí otevírat složky počítače a kartu programu neotevřel sám, takže tyto dvě věci jsem na veřejném webu nezkoušel.

Vývojáři také spustili a ladili program WPF v C# na veřejném webu v Ardia, jiném prohlížeči založeném na Chromiu. V F# takový program spustili a ladili na hotovém webu před jeho zveřejněním. Program WPF ve Visual Basic neladili. Zbytek této stránky pochází ze zdrojového kódu webové verze a od jejích vývojářů, jejichž automatické testy pokrývají také návrhář WPF a spuštění programu WPF. Edge, Windows a Linux vyzkoušeny nebyly. Dne 27. prosince 2026 jsem ve stejném prohlížeči vyzkoušel na veřejném webu další verzi: veřejný repozitář otevřený podle adresy, `git status`, `git log` a `git pull`, který v té době nevyžadoval přihlášení, `dotnet build` a `dotnet run` a nový projekt Windows Forms v C#, který se sestavil a zobrazil svůj formulář. Později ten den bylo zapnuto přihlašování na GitHubu a viděl jsem, že o něj stránka žádá. Nepřihlásil jsem se.

Večer téhož dne jsem na veřejném webu vyzkoušel verzi s návrhářem Windows Forms a se samotným Gitem: nový projekt Windows Forms v C# a jeden ve Visual Basic s tlačítkem přetaženým z panelu **Panel nástrojů** a ve Visual Basic s jeho obslužnou rutinou kliknutí. V novém repozitáři v prohlížeči jsem vyzkoušel commity, značku, `git stash` a `git rebase` v panelu **Terminál**, commit v panelu **Změny Git** a **Git Workbench**. Nezkoušel jsem `git push`, submoduly, obrázky ve formuláři, ovládací prvky projektu ve formuláři, ladění programu Windows Forms, stažení dekompilovaného kódu ani úplné přihlášení: tyto části vycházejí ze zdrojového kódu a z testů vývojářů. Ti přihlášení a push vyzkoušeli jen se simulovaným GitHubem.

Rozměry obrazovky pocházejí z testu vývojářů z 28. prosince 2026: nový projekt WPF se všemi otevřenými panely na veřejném webu v Ardia. Návrhář Windows Forms a samotný soubor C# v různých velikostech testovány nebyly.
