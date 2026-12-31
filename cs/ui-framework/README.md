# Framework uživatelského rozhraní

OpenAvalon přináší známý programovací model WPF na desktop, mobilní zařízení a do prohlížeče. OpenDevelop sám používá OpenAvalon k provozu svého IDE založeného na WPF ve Windows, macOS a Linuxu. Balíčky OpenAvalon jsou verze Preview; než naplánujete vydání, otestujte svou aplikaci na každém cíli.

[Prozkoumejte OpenAvalon](/cs/openavalon/) a to, co poskytuje na jednotlivých platformách.

## Začněte zde {#start-here}

1. [Váš první program s OpenAvalon](first-program.md): vytvořte malý program a spusťte ho na svém systému.
2. [Migrace programu WPF nebo Windows Forms](migrating.md): změňte existující projekt krok za krokem.
3. [OpenAvalon](openavalon.md): co poskytuje, včetně kompilace XAML, hostitelů pro mobilní zařízení a prohlížeč, přístupnosti a tisku.
4. [Použití balíčků OpenAvalon](use-openavalon.md): přidejte zdroj balíčků a zapněte generátor zdrojového kódu XAML.

## Z čeho se skládá {#what-it-is-made-of}

OpenAvalon spouští programy WPF a programy Windows Forms ve Windows, macOS a Linuxu a programy WPF na iOS, Androidu a v prohlížeči, ve WebAssembly. Program může používat WPF, Windows Forms nebo obojí. Grafický engine pod nimi kreslí pomocí Metal, Vulkan nebo Direct3D 12 a v prohlížeči pomocí WebGPU. Části obvykle nevybíráte sami: přináší je `OpenAvalon.Sdk`.

OpenAvalon udržuje LeXtudio, stejně jako OpenDevelop. Jeho vlastní kód používá [licenci MIT](https://github.com/lextudio/openavalon/blob/main/LICENSE); [oznámení třetích stran](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) uvádějí projekty, které obsahuje, a jejich licence.

## Odkud pochází {#where-it-comes-from}

OpenAvalon spojuje kód tří open-source projektů, jejichž autorem je Wiesław Šoltés: LibreWPF, LibreWinForms a ProGPU. Mají licenci MIT a jsme za ně vděční. LeXtudio přidává vlastní návrhovou práci a opravy, přebírá z těchto projektů novou práci, nabízí jim zpět své změny a publikuje balíčky, které se k sobě hodí.

## Porovnání s WPF a Windows Forms od Microsoftu {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Systémy | Windows | Windows, macOS a Linux |
| Stav | Podporovaný produkt | Preview |
| Součást sady .NET SDK | Ano | Ne, soubor projektu jmenuje balíček `OpenAvalon.Sdk` |
| Tisk a přístupnost | Ano | Liší se podle distribuce a platformy; viz [OpenAvalon](openavalon.md) |

OpenDevelop pracuje s oběma. U nového projektu zvažte začít s `OpenAvalon.Sdk`, i když je program určen nejdřív pro Windows: nejlépe funguje s OpenDevelopem. Šablony projektů jsou součástí, návrhové zobrazení funguje ve Windows, macOS i Linuxu a program může později běžet na ostatních systémech. Jak začít, ukazuje stránka [Váš první program s OpenAvalon](first-program.md).

Pokud potřebujete podporovaný produkt, a ne verzi Preview, zvolte verzi od Microsoftu. Návrhové zobrazení projektu, který ji používá, je k dispozici jen ve Windows.

## Jak získat pomoc {#getting-help}

Otázky, nápady i hlášení chyb jsou vítány jako [issue na GitHubu v OpenDevelopu](https://github.com/lextudio/OpenDevelop/issues), ať se týkají IDE, nebo OpenAvalon. Uveďte verzi balíčku, operační systém a architekturu a malý program, který problém reprodukuje.
