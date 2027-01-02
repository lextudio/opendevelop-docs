# Návrhář pro .NET MAUI

Návrhář pro .NET MAUI zobrazuje stránku MAUI jako obrázek, který můžete měnit, v macOS, Windows a Linuxu.

> **Novinka ve verzi Preview.** Doplněk je součástí vydání `v6.0.2` repozitáře [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) a funguje s OpenDevelopem 6.0.0 a novějším. Nainstalujte ho ze **Správce doplňků**, jak popisuje stránka [Další doplňky](extra-addins.md). Programy, které stránky vykreslují, jsou samostatné programy pod licencí GPL 3.0; balíček uvádí, kde je jejich zdrojový kód.

## Co potřebujete {#what-you-need}

- **macOS:** nic dalšího.
- **Windows:** [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 nebo novější.

Bez Windows App Runtime nebo GTK můžete upravovat XAML stránky, ale stránka se nevykreslí.

## Návrh stránky {#design-a-page}

Otevřete soubor `.xaml` stránky MAUI a zvolte zobrazení **Návrh**.

- Kliknutím na prvek ho vyberte. Panel **Vlastnosti** a osnova dokumentu (**Document Outline**) se přizpůsobí.
- Přetáhněte prvek z **Panelu nástrojů** na stránku.
- Přetažením prvek přesunete. Přetažením úchytu změníte jeho velikost. V rozložení typu stack přesunutí mění pořadí.
- Odstranění, vyjmutí, kopírování, vložení a vrácení zpět fungují z klávesnice i z kontextové nabídky.
- Poklepáním na text ho upravíte přímo na místě.
- Seznam nad obrázkem obsahuje velikosti telefonu, tabletu a počítače a světlý a tmavý motiv.

Každá změna se zapíše do XAML stránky.

## Známé problémy {#known-issues}

- Jsou-li obrázek a XAML vedle sebe, XAML zobrazí změnu až po kliknutí do něj. Změna se neztratí.
- XAML v MAUI nemá doplňování.
- Náhledy v emulátoru Androidu a v iOS Simulatoru součástí nejsou.
- Na dvou obrazovkách s různým měřítkem může obrázek na jedné z nich vypadat neostře.

## Co bylo vyzkoušeno {#what-was-tried}

Vývojáři nainstalovali doplněk Správcem doplňků do OpenDevelopu 6.0.2 v Ubuntu (ARM64). Stránka se vykreslila pomocí GTK, bylo vybráno tlačítko, změněn jeho text a soubor uložen. Ve Windows pomocí myši vybírali, přesouvali a měnili velikost tlačítka a vraceli změny zpět se sestavením těsně před vydáním. V macOS vyzkoušeli dřívější sestavení v OpenDevelopu 6.0.1. Tento doplněk jsem nezkoušel.
