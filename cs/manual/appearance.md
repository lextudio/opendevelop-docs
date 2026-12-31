# Písma, barvy a motivy

## Motiv IDE {#theme-of-the-ide}

Motiv oken a nabídek zvolte v části **Nástroje > Možnosti > Obecné > Motiv rozhraní IDE**: Visual Studio – světlý, tmavý nebo modrý.

Záhlaví okna a dialogových oken se ve Windows řídí motivem. Ve Windows 10 jsou jen světlá nebo tmavá. V Linuxu se jím řídí tam, kde to desktopové prostředí programu dovolí. To jsem nezkoušel.

Záhlaví dialogového okna v macOS je podle motivu také světlé nebo tmavé.

V macOS volba **Nástroje > Možnosti > Obecné > Okno macOS** rozhoduje o tom, zda je nabídka na panelu nabídek macOS a zda je okno průsvitné.

## Otázky a upozornění {#message-boxes}

Okna s otázkami a upozorněními se řídí motivem. Na otázku typu ano/ne odpovíte klávesou Y nebo N a text zkopírujete pomocí Ctrl+C, například pro hlášení chyby. Escape ruší, ale otázka, která má jen **Ano** a **Ne**, zůstane otevřená. To jsem ještě nezkoušel.

## Písmo editoru {#editor-font}

Písmo a jeho velikost zvolte v části **Nástroje > Možnosti > Textový editor > Obecné**. Na téže stránce se zapínají ligatury. Písmo editoru nemění nabídky ani panely.

Výchozí je OpenMono, které je součástí OpenDevelopu, takže ho nemusíte instalovat. Terminál má vlastní písmo v části **Nástroje > Možnosti > Obecné > Terminál**.

Chcete-li použít jiné písmo, nejdřív ho nainstalujte do operačního systému:

- Windows: v kontextové nabídce souboru písma zvolte **Nainstalovat**.
- macOS: otevřete soubor v aplikaci Kniha písem.
- Linux: zkopírujte soubor do `~/.local/share/fonts` a spusťte `fc-cache`.

Pokud písmo není v seznamu, restartujte OpenDevelop. Zvolte neproporcionální písmo, jinak se sloupce kódu nezarovnají. Znaky, které písmo nemá, například čínské znaky nebo emoji, se zobrazí jiným písmem.

Upozornění

- Ve Windows používá OpenDevelop ClearType.
- V macOS používá OpenDevelop pro malý text v editoru, nabídkách a panelech Core Text.
- V Linuxu používá OpenDevelop FreeType. Pokud systémová knihovna FreeType chybí, použije OpenDevelop vestavěný vykreslovač.

## Barvy kódu {#colors-of-the-code}

**Nástroje > Možnosti > Textový editor > Motiv syntaxe** volí barvy kódu ve všech souborech, které mají barvy, včetně C#. Zvolíte jeden motiv pro světlé motivy IDE a jeden pro tmavé. Editor mezi nimi přechází spolu s IDE a nová volba se použije okamžitě.

| Pro | Motivy |
|---|---|
| Světlé motivy IDE | AtomOneLight, HighContrastLight, Light, LightPlus (výchozí), QuietLight, SolarizedLight, VisualStudioLight |
| Tmavý motiv IDE | Abbys, AtomOneDark, Dark, DarkPlus (výchozí), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Motiv také obarvuje názvy, které zná jazyková služba, například třídy, metody, parametry a pole.

### Vlastní motivy syntaxe {#your-own-syntax-themes}

Vlastní motivy syntaxe jsou novinkou verze 6.0.0. Jsou na stránce **Nástroje > Možnosti > Textový editor > Vlastní motivy syntaxe**. Každý motiv má název a uchovává se, dokud ho neodstraníte. Zobrazí se v části **Motiv syntaxe** jako „*name* (custom)“, na světlé nebo tmavé straně.

Chcete-li změnit některé barvy motivu, který se vám líbí:

1. V části **Motiv syntaxe** zvolte motiv.
2. Na stránce **Vlastní motivy syntaxe** zvolte **Kopírovat aktuální...** a kopii pojmenujte.
3. Zvolte **Upravit barvy...**. Každá položka, například Komentář, klíčové slovo nebo název třídy, má barvu (`#RRGGBB`), políčko **Tučné** a **Obnovit**. Prázdná barva ponechá barvu motivu.
4. V části **Motiv syntaxe** zvolte kopii.

Chcete-li převzít motiv z jiného editoru, na stránce **Vlastní motivy syntaxe** zvolte **Importovat...** a motiv pojmenujte. Každý import vytvoří nový motiv. Importovat lze:

| Soubor | Poznámky |
|---|---|
| Visual Studio `.vssettings` | Barvy kódu. O tom, zda je motiv světlý, nebo tmavý, rozhoduje pozadí položky Plain Text. Barvy nastavené na automatické pocházejí z motivu Visual Studio Light nebo Dark. |
| Visual Studio `.vstheme` | Jen barvy textového editoru. Formát nemá tučné písmo, takže nic není tučné. |
| Barevný motiv VS Code `.json` | O tom, zda je světlý, nebo tmavý, rozhoduje jeho `type`. Druh kódu, který motiv ponechá bez barvy, dostane barvu z Light+ nebo Dark+, ne barvu prostého textu. |

Rozšíření VS Code (`.vsix`) se nečte. Rozbalte ho a importujte soubor `.json` z jeho složky `themes`. Nečte se ani soubor `.tmTheme`.

**Přejmenovat** a **Odstranit** jsou na stejné stránce; odstranění se nejdřív zeptá. Pokud odstraníte motiv, který se používá, editor se vrátí k LightPlus nebo DarkPlus.

Tyto kroky byly ověřeny v testovací verzi 6.0.0 v macOS prostřednictvím automatizace IDE, ne ručně. Samotné okno **Upravit barvy** otevřeno nebylo.

**Nástroje > Možnosti > Textový editor > Zvýrazňování** mění barvy kolem kódu: pozadí a běžný text, výběr, čísla řádků, značky a sloupcové pravítko. Tlačítko importu na této stránce převezme tyto barvy ze souboru Visual Studio `.vssettings` a barvy kódu ignoruje. Import vyzkoušen nebyl.

Tato nastavení mění jen barvy. Doplňování, chyby ani navigace na nich nezávisejí.

## Když soubor nemá barvy {#if-a-file-has-no-colors}

Jazyk souboru se rozpozná podle přípony, takže nejdřív zkontrolujte ji. Řešení v Omezeném režimu má jen základní obarvení; viz [Váš první projekt](first-project.md#open-a-project-you-already-have).
