# Okno Možnosti

**Nástroje > Možnosti** otevře okno s nastavením OpenDevelopu. Strom vlevo uvádí stránky seskupené do kategorií a vybraná stránka se zobrazí vpravo. V této příručce **Nástroje > Možnosti > Textový editor > Obecné** znamená: otevřete okno, vyberte **Textový editor** a potom **Obecné**.

Které stránky vidíte, závisí na vašem systému a na [doplňcích](addins.md), které máte. Například **Okno macOS** je jen v macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Seznamte se s OpenDevelopem](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Obecné {#general}

| Stránka | Co nastavuje |
|---|---|
| **Jazyk UI** | Jazyk nabídek a oken. Od verze 6.0.1 má každý jazyk v seznamu svůj vlastní název. Od verze 6.0.2 nabízí stejnou volbu [tlačítko v řádku nabídek](installation.md#language-of-the-ide). |
| **Vzhled** | Vizuální styl, stavový řádek a panely nástrojů a umístění karet dokumentů. |
| **Motiv rozhraní IDE** | Světlý, tmavý nebo modrý motiv oken. Viz [Písma, barvy a motivy](appearance.md). |
| **Klávesnice** | Klávesové zkratky a od verze 6.0.1 i schéma kláves. Viz [Klávesové zkratky](shortcuts.md). |
| **Projekty a řešení** | Jak se sestavují projekty. Viz [Sestavování](building.md#build-options). |
| **.NET SDK** | Sada SDK, která sestavuje, ladí a testuje vaše projekty. Viz [Instalace OpenDevelopu](installation.md#choose-the-net-sdk). |
| **Otevření/uložení** | Načítání uživatelských dat, rozpoznávání změn provedených mimo IDE, výchozí kódování souborů a to, zda se odstraněné soubory přesouvají do [koše](projects.md#delete). |
| **Okno Výstup** | Formát, zalamování řádků a písmo panelu **Výstup**. |
| **Seznam úkolů** | Značky komentářů, které sbírá panel **Seznam úkolů**. |
| **Aktualizace** | Kontrola novějších verzí. Viz [Instalace OpenDevelopu](installation.md#updates). |

Nový **Jazyk UI** se bez restartu projeví na řádku nabídek, v názvech panelů, na stavovém řádku, v prohlížeči sestavení a v panelu **Chat**. V macOS jsem přepínal mezi angličtinou, zjednodušenou čínštinou a japonštinou. Několik textů si ponechá starý jazyk do restartu, například zpráva o Omezeném režimu už zobrazená na stavovém řádku a celkový počet v panelu **Testy jednotek**.

**Okno macOS** a **Terminál** popisuje stránka [Písma, barvy a motivy](appearance.md). Kategorie obsahuje také **Funkce v náhledu**.

## Psaní kódu {#coding}

**Generování kódu**, **Upravit standardní hlavičky** a **Šablony kódu**. Šablony popisuje stránka [Úpravy kódu](editor.md#code-templates).

## Textový editor {#text-editor}

**Doplňování kódu**, **Obecné**, **Značky a pravítka** a **Chování** popisuje stránka [Úpravy kódu](editor.md#display-options). **Motiv syntaxe** a **Zvýrazňování** popisuje stránka [Písma, barvy a motivy](appearance.md). Kategorie obsahuje také **Písma a barvy**, **Možnosti XML**, **Schémata XML** a **Editor WPF**.

## Nástroje {#tools}

**Podepisování pro iOS**, **Podepisování pro Android** a **Podepisování pro Windows** uchovávají vaše týmy, klíče a certifikáty. Viz [Publikování programu](publishing.md#signing) a [Podepsání aplikace pro iOS](ios-apps.md#sign-the-app).

**Externí nástroje** uvádí programy, které spouštíte z OpenDevelopu. **Odkazy na služby** nastavují cestu k nástroji, který vytváří odkazy na služby. **Testy jednotek** obsahuje možnosti [panelu Testy jednotek](unit-testing.md).

## Správa balíčků {#package-management}

**Obecné** a **Zdroje balíčků**. Viz [Sestavování](building.md#packages).

## Doplňky {#addins}

**Obecné** a **Důvěryhodné repozitáře**. Viz [Doplňky](addins.md).

## Ladění {#debugging}

**Obecné** umí při každém uložení použít změny Hot Reload; viz [Ladění](debugging.md#change-code-while-it-runs). Kategorie obsahuje také **Symboly**.

## Návrháři a správa verzí {#designers-and-version-control}

**Návrhář Windows Forms** má stránky **Obecné**, **Možnosti mřížky** a **Model lokalizace**. **Plocha návrháře** obsahuje možnosti návrháře WPF a **Git AddIn** možnosti příkazů Gitu. Viz [Vizuální návrháři](designers.md) a [Git](git.md).
