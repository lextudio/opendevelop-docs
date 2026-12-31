# Publikování programu

Když je váš program připraven pro ostatní, OpenDevelop umí vytvořit to, co si nainstalují: obraz disku pro macOS, balíček pro Windows nebo Linux, aplikaci pro Android nebo složku pro webový server.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Publikujte aplikaci OpenAvalon](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Co můžete vytvořit {#formats}

| Výsledek | Pro | Vytvořeno v |
|---|---|---|
| Obraz disku (`.dmg`) nebo aplikace (`.app`, také jako `.zip`) | macOS | macOS |
| Balíček (`.msix`) | Windows a Microsoft Store | Windows |
| Balíček (`.deb`) | Debian a Ubuntu | Linux nebo macOS |
| Bundle (`.aab`) nebo soubor pro přímou instalaci (`.apk`) | Android a Google Play | Libovolný systém |
| Složka pro webový server | Prohlížeče | Libovolný systém |

Příkaz je k dispozici pro programy, které používají OpenAvalon, pro desktopové programy Uno Platform a pro projekty pro Android a prohlížeč. Balíčky pro Windows a Linux potřebují `OpenAvalon.Sdk` 12.0.0-preview.236 nebo novější.

Ostatní programy s okny dostávají jen formáty pro macOS a jen tehdy, když cílí na obyčejný framework, například `net10.0`. Projekt pro WPF nebo Windows Forms od Microsoftu s cílem jako `net10.0-windows` tento příkaz nemá: použijte `dotnet publish` v [Terminálu](terminal.md). Projekt ASP.NET Core má [**Publikovat do složky...**](web-projects.md#publish).

## Publikování {#publish}

1. V panelu **Projekty** klikněte na projekt pravým tlačítkem a zvolte **Publikovat…**.
2. **Co vytvořit:** zvolte výsledek. Co na vašem počítači vytvořit nelze, je šedé a s důvodem.
3. **O aplikaci:** zadejte název, ID aplikace, například `com.example.notes`, a verzi. U `.deb` zadejte také **Správce balíčku** ve tvaru `Name <name@example.com>`. Přečte si ho každý, kdo balíček získá. Tyto hodnoty se ukládají do souboru projektu.
4. **Možnosti:** zvolte procesor a [podpis](#signing). Tyto volby jsou vaše a projekt nemění.
5. Zvolte **Složku pro výsledek** a spusťte to. Starší výsledek v této složce se ponechá.
6. Poslední stránka uvádí kroky s fajfkou a časem každého z nich. Po dokončení otevře **Zobrazit ve složce** tuto složku.

Pokud to selže, panel **Výstup** ukazuje proč.

Poslední stránka ukazuje také příkaz: je to jeden `dotnet publish` s vlastnostmi. Zkopírujte ho, chcete-li totéž provést ve skriptu nebo v CI. Hesla v něm nejsou.

V macOS vytvoří **Přizpůsobit…** v projektu soubory, například `Platforms/macOS/Info.plist`, do nichž můžete přidat další informace. Od té chvíle se používají.

## Potřebujete podpis? {#signing}

Podpis říká systému, kdo program vytvořil. Pro první test se obejdete bez vlastního:

| Pro | Bez vlastního podpisu | S ním |
|---|---|---|
| macOS | macOS stažený soubor nejdřív zablokuje. Uživatelé ho povolí v **Nastavení systému > Soukromí a zabezpečení** | Otevře se normálně, poté co ho Apple zkontroloval |
| Windows | Microsoft Store balíček přijme a sám ho podepíše. Mimo Store ho Windows nenainstaluje | Windows ho nainstaluje tam, kde se certifikátu důvěřuje |
| Linux | `.deb` se nepodepisuje | |
| Android | Testovací klíč, jen na zkoušky | Google Play ho přijme |

Klíče a certifikáty patří vám, ne projektu. Jsou v **Nástroje > Možnosti > Nástroje**, na stránce pro každý druh. Hesla se uchovávají v úložišti tajných údajů vašeho systému. Počítač s Linuxem bez takového úložiště se na heslo zeptá pokaždé.

### macOS {#macos}

Potřebujete placené členství v Apple Developer Programu a klíč App Store Connect. Vedle **Podpis** zvolte **Přidat tým** a postupujte podle kroků. Klíč potřebuje přístup **Admin** a Apple jeho soubor nabízí jen jednou, proto ho uchovejte na bezpečném místě. OpenDevelop ho uchovává v klíčence Macu. Nejde o přihlášení pomocí Xcode, které používají [aplikace pro iOS](ios-apps.md#sign-the-app).

Pokud váš Mac ještě nemá certifikát **Developer ID Application**, OpenDevelop vás provede žádostí o něj. Potom program podepíše, odešle ho Applu ke kontrole a přiloží odpověď k výsledku.

Kroky na poslední stránce jsou podepisování, vytvoření obrazu disku, odeslání Applu, čekání na kontrolu Applu a přiložení odpovědi. Během podepisování počítá soubory, například „60 / 87“. Kontrola Applu obvykle trvá několik minut, někdy déle.

- Pokud se macOS zeptá na heslo vaší klíčenky, vyberte **Vždy povolit**. Jinak se bude ptát znovu u každého souboru.
- macOS neumí podepsat aplikaci, která má vedle programu v `Contents/MacOS` složku s tečkou v názvu. OpenDevelop to uvede na začátku. Takové složky patří do `Contents/Resources`.

Pro aplikaci, kterou už máte sestavenou, použijte **Nástroje > Podepsat aplikaci pro Mac…**. Pracuje na kopii a samotnou aplikaci nemění.

### Windows {#windows}

**Podepisování pro Windows** uvádí vaše certifikáty pro podepisování kódu. Pokud je klíč na podpisovém tokenu, okno tokenu se může zeptat na jeho PIN.

**Vytvořit testovací certifikát…** vytvoří certifikát platný jeden rok. OpenDevelop ho uchovává v souboru, ne v úložišti certifikátů Windows. Windows nainstaluje balíček jím podepsaný jen na počítačích, kde se certifikátu důvěřuje: zvolte **Uložit certifikát…**, soubor tam přeneste a sami mu nastavte důvěru. OpenDevelop to neudělá.

Pro Microsoft Store zvolte **Nepodepsáno, pro Microsoft Store** a zadejte **Vydavatele**, kterého ukazuje Partner Center.

### Android {#android}

**Podepisování pro Android** obsahuje vaše klíče. **Přidat klíč pro Android…** vytvoří nový nebo ho převezme ze souboru.

::: warning Uchovejte kopii klíče
Každá aktualizace aplikace potřebuje stejný klíč jako předtím. Pokud klíč nebo jeho heslo ztratíte, možná nebudete moci aplikaci aktualizovat. Použijte **Uložit kopii…**.
:::

Odebrání klíče ze seznamu neodstraní jeho soubor.

## Co bylo vyzkoušeno {#what-was-tried}

Vývojáři před vydáním 6.0.0 vyzkoušeli tyto věci:

| Výsledek | Co bylo vyzkoušeno |
|---|---|
| `.msix` | Vytvořen průvodcem ve Windows x64, nepodepsaný. Program v něm se spustí; balíček nebyl nainstalován |
| `.deb` | Vytvořen průvodcem v Ubuntu 26.04 na ARM64 a jeho obsah zkontrolován. Program se spustí. Instalace pomocí `apt` vyzkoušena nebyla |
| `.app` a `.zip` | Vytvořeny v macOS stejným příkazem, bez certifikátu. Program nebyl spuštěn |
| `.apk` | Podepsán klíčem, který vytvořil OpenDevelop, a zkontrolován nástrojem `apksigner` od Googlu. Nenainstalován |
| `.dmg`, `.aab`, složka pro webový server | Nevyzkoušeno |
| Stránky pro klíče Androidu a Windows | Přidání, uložení a odebrání klíče Androidu ve Windows a Ubuntu |

Podepsání skutečným certifikátem od Applu bylo jednou vyzkoušeno v okně **Podepsání aplikace pro Mac**. Certifikát fungoval, ale macOS aplikaci odmítl, protože měla vedle programu složku s tečkou v názvu. Kontrola Applu z tohoto okna ani z **Publikovat…** vyzkoušena nebyla.
