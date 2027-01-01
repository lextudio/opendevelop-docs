---
description: Stáhněte a nainstalujte OpenDevelop ve Windows, macOS nebo Ubuntu a vyberte modul runtime .NET a sadu SDK, které potřebuje.
---

# Instalace OpenDevelopu

Chcete-li OpenDevelop vyzkoušet bez instalace, otevřete [webovou verzi](web.md) v prohlížeči Chrome nebo Edge. Je to verze Preview a není tak stabilní jako verze, kterou si nainstalujete.

## Co potřebujete {#what-you-need}

- Počítač s Windows, macOS nebo Ubuntu. Viz [Podporované systémy](#supported-systems). Verze pro [tablety s Androidem](../features/mobile-and-web.md#on-an-android-tablet) a [iPad](../features/mobile-and-web.md#on-the-ipad) budou k dispozici už brzy.
- [Modul runtime .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), ve kterém běží samotný OpenDevelop.
- Sadu .NET SDK, která sestavuje vaše projekty. Instalační program sady SDK obsahuje i odpovídající modul runtime, takže sada .NET 11 SDK pokrývá obojí. Nové projekty cílí na .NET 10, pokud máte nainstalovaný i jeho modul runtime, jinak na nejnovější verzi, kterou máte.
- U projektů, které už máte: musí být [ve stylu SDK](projects.md#sdk-style). Starší soubory projektů nejsou podporovány.

## Podporované systémy {#supported-systems}

| Systém | Procesor | Podpora |
|---|---|---|
| Windows | x64, ARM64 | Oficiální |
| macOS | Čip Apple | Oficiální |
| Ubuntu 26.04 nebo novější | x64, ARM64 | Oficiální |
| Ostatní distribuce Linuxu | x64, ARM64 | Podle možností |

**Oficiální** znamená, že OpenDevelop pro tento systém sestavujeme a testujeme a zabýváme se chybami, které se v něm vyskytnou.

**Podle možností** znamená, že tam OpenDevelop může fungovat, ale netestujeme ho. Distribuce musí mít glibc 2.43 nebo novější. Chybu můžete nahlásit, ale její opravu neslibujeme. Pokud se chyba vyskytuje i v Ubuntu, uveďte to v hlášení.

Co tato příručka říká o IDE v Linuxu, platí pro Ubuntu.

## Stažení a spuštění {#download-and-start}

Stáhněte soubor pro svůj systém ze [stránky vydání](https://github.com/lextudio/OpenDevelop/releases) a přečtěte si známé problémy v poznámkách k vydání.

**Windows.** Rozbalte `OpenDevelop-win.7z`. Windows 11 umí soubory `.7z` otevřít samy; starší verze potřebují 7-Zip. Spusťte `OpenDevelop.exe`, na počítači s ARM64 `OpenDevelopARM64.exe`.

Vydání obsahují také `OpenDevelop-setup.exe` pro Windows 11. Tento program stáhne OpenDevelop, zeptá se na složku a nainstaluje ho do ní. Použije nejnovější vydání. Složka ve vašem uživatelském profilu nevyžaduje práva správce. Instalační program neinstaluje .NET: pokud modul runtime chybí, upozorní na to. Pokud se IDE nespustí, přečtěte si stránku [Spuštění OpenDevelopu ve Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md).

**macOS.** Otevřete `OpenDevelop-macos.dmg` a zkopírujte OpenDevelop do složky Aplikace. Při prvním spuštění se macOS zeptá, zda otevřít program stažený z internetu: zvolte **Otevřít**. Od verze 6.0.0 je OpenDevelop podepsaný a zkontrolovaný společností Apple.

Pokud macOS odmítne otevřít starší verzi, odeberte značku karantény a spusťte ji znovu:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu a ostatní distribuce Linuxu.** Rozbalte `OpenDevelop-linux-x64.tar.xz` nebo `OpenDevelop-linux-arm64.tar.xz` a spusťte v něm soubor `OpenDevelop`. Pokud se nespustí, najdete potřebné knihovny na stránce [Spuštění OpenDevelopu v Linuxu](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md).

Od verze 6.0.1 najde spouštěcí skript `OpenDevelop` také sadu .NET SDK, která není v `PATH`, například v `~/.dotnet`. Pokud nenajde žádný modul runtime .NET 11, řekne, co nainstalovat.

Dialogová okna pro otevírání a ukládání souborů a složek používají `zenity` nebo `kdialog`. Pokud není nainstalován ani jeden z těchto programů, žádné takové okno se nezobrazí. V Ubuntu jeden z nich nainstalujete příkazem `sudo apt install zenity`.

## Výběr sady .NET SDK {#choose-the-net-sdk}

OpenDevelop kompiluje, ladí a testuje vaše projekty pomocí sady SDK vybrané v části **Nástroje > Možnosti > Obecné > .NET SDK**. Výchozí je sada SDK nainstalovaná pro celý systém.

Stránka uvádí sady SDK, které OpenDevelop najde, až po .NET SDK 11. Chcete-li použít jinou, například novější sadu SDK nebo sadu, kterou jste rozbalili do složky, zvolte **Přidat vlastní cestu...**.

### Nástroje sestavení ve Windows {#build-tools}

Ve Windows má stejná stránka skupinu **Nástroje sestavení**. Určuje, který program sestavuje vaše projekty .NET:

- **Sestavovat projekty .NET pomocí rozhraní příkazového řádku .NET**, výchozí volba.
- **Sestavovat projekty .NET pomocí nástroje MSBuild sady Visual Studio**. Obnovení, sestavení, opětovné sestavení, vyčištění a publikování pak probíhají tímto programem se sadou SDK vybranou výše. Publikování s touto volbou nebylo vyzkoušeno.

Pod tím vyberete, které Visual Studio nebo Build Tools použít: **Automaticky**, tedy nejnovější, jedno ze seznamu nebo složku, kterou zvolíte. [Projekty C++](cpp-projects.md) a projekty, které se na ně odkazují, je potřebují vždy, ať je výše vybráno cokoli. Pokud vybrané už neexistuje, zobrazí se zpráva. OpenDevelop místo něj nepoužije jiné. Změna platí okamžitě, bez restartu.

Při použití MSBuild mějte na paměti:

- Projekty F# potřebují kompilátor F#, který přidáte v instalačním programu Visual Studio. Bez něj použijte rozhraní příkazového řádku .NET.
- Pokud je Visual Studio pro vybranou sadu SDK příliš staré, OpenDevelop vezme ze stejné složky nejnovější starší sadu SDK, kterou toto Visual Studio umí použít a která je pro vaše projekty dost nová. Pokud žádná taková není nebo sadu SDK určuje `global.json`, zobrazí se zpráva. Tento případ nebyl vyzkoušen.
- Projekt, který používá OpenAvalon, potřebuje verzi OpenAvalon dodávanou s OpenDevelop 6.0.1 nebo novější. Starší verze nelze sestavit pomocí MSBuild.
- Projekt se zdroji ve druhém jazyce se může zastavit s chybou `MSB3086`. Viz [Řešení potíží](troubleshooting.md#al-exe).

## Aktualizace {#updates}

Příkaz **Nápověda > Zkontrolovat aktualizace** hledá novější vydání. Chcete-li aktualizovat, stáhněte novou verzi a nahraďte jí starou. Vaše nastavení jsou uložena ve složce vašeho uživatelského účtu, ne ve složce programu.

::: tip Pokud máte kandidátskou verzi (RC) 6.0.0
Příkaz **Zkontrolovat aktualizace** nabízí nejnovější verzi v RC9 a novějších. V RC8 a starších oznámí, že máte nejnovější verzi: stáhněte si nejnovější ze [stránky vydání](https://github.com/lextudio/OpenDevelop/releases) sami.
:::

Pokud jste OpenDevelop ve Windows nainstalovali pomocí `OpenDevelop-setup.exe`, spusťte pro aktualizaci tento program znovu. Odebrat OpenDevelop můžete ve Windows v části **Nastavení > Aplikace**.

## Jazyk IDE {#language-of-the-ide}

Jazyk nabídek a oken vyberte v části **Nástroje > Možnosti > Obecné > Jazyk UI**. Kromě angličtiny jich je 21: čeština, čínština (zjednodušená a tradiční), finština, francouzština, italština, japonština, korejština, maďarština, němčina, nizozemština, norština, polština, portugalština (Portugalsko a Brazílie), rumunština, ruština, španělština (Španělsko a Mexiko), švédština a turečtina.

Od verze OpenDevelop 6.0.2 můžete použít také tlačítko jazyka na pravém konci řádku nabídek, vlevo od **Přihlásit se** nebo od svého účtu GitHub. Vypisuje jazyky pod jejich vlastními názvy, aktuální je zaškrtnutý a volba se projeví hned. Tlačítko je určeno pro myš. S klávesnicí použijte stránku možností.

Mnoho textů jsou překlady pořízené umělou inteligencí, které zatím žádný rodilý mluvčí nečetl. Napište nám, co je špatně, do [problému (issue) pro váš jazyk](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Další stránka: [Váš první projekt](first-project.md).
