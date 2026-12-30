# Uvítací stránka a nabídka Nápověda

**Uvítací stránka** se otevře, když se OpenDevelop spustí bez řešení nebo souboru k otevření. Uvádí řešení, která jste otevřeli dříve. Nabídka **Nápověda** obsahuje odkazy na webové stránky projektu, kontrolu aktualizací a okno O aplikaci.

Tyto části byly vyzkoušeny s testovacími verzemi 6.0.0 ve Windows a v macOS (čip Apple).

## Uvítací stránka {#the-start-page}

![Uvítací stránka se čtyřmi posledními řešeními](../../manual/images/start-page.png)

Stránka je karta v oblasti dokumentů a má tyto části:

- Záhlaví s logem, názvem produktu, slovy **The .NET Workbench** a vpravo s číslem verze.
- Pole **Zvolte projekt**. Uvádí vaše poslední řešení. Každá položka zobrazuje název, datum poslední změny a cestu. Řešení, která už na disku neexistují, jsou vynechána.
- Tlačítka **Otevřít řešení**, **Nové řešení** a **Otevřít repozitář GitHub...** pod seznamem. Pokud jste se přihlásili ke [GitHubu](../../manual/github.md), je vedle nich vaše jméno.
- Část **Učit se**. Zobrazuje první [průvodce](walkthroughs.md), které jste ještě nedokončili, a to tolik, kolik se jich do okna vejde. Výběrem průvodce otevřete jeho kroky v panelu **Průvodci**, volbou **Všichni průvodci** celý seznam. Tlačítko **Skrýt** tuto část odebere. Chcete-li ji vrátit, zvolte **Nápověda > Průvodci** a dole v panelu zaškrtněte **Zobrazit na úvodní stránce**.
- Dole je oznámení o autorských právech a sdělení, že OpenDevelop je licencován pod licencí MIT.

### Opětovné otevření stránky {#open-the-page-again}

Zvolte **Zobrazení > Ukázat uvítací stránku**. Při spuštění se stránka otevře jen tehdy, když není načteno nic jiného. Podle kódu programu se za načtené považuje i řešení nebo soubor, které předáte na příkazovém řádku, a uvítací stránka se pak nezobrazí; to vyzkoušeno nebylo. Nastavení, které by stránku vypnulo, nalezeno nebylo.

### Otevření posledního řešení {#open-a-recent-solution}

Klikněte na název řešení nebo vyberte jeho položku a stiskněte Enter. Řešení se otevře a uvítací stránka se sama zavře. Pokud složce ještě nedůvěřujete, OpenDevelop se nejdřív zeptá, zda [důvěřujete jejím autorům](../../manual/workspace-trust.md).

Kliknutím pravým tlačítkem na položku otevřete nabídku se dvěma příkazy:

- **Otevřít obsahující složku v Průzkumníku** zobrazí složku řešení ve správci souborů vašeho systému.
- **Odebrat ze seznamu posledních projektů** odebere položku ze seznamu. Soubory řešení zůstanou.

### Nevyzkoušeno {#not-tried}

Příkaz **Otevřít obsahující složku v Průzkumníku**, stránka po přihlášení ke GitHubu a stránka v Linuxu.

## Nabídka Nápověda {#the-help-menu}

Nabídka obsahuje tyto položky:

| Položka | Co dělá |
|---|---|
| Kontextová nápověda (F1) | Při zkoušce, kdy nebylo nic otevřeno, byla neaktivní. Jinak nevyzkoušeno. |
| Témata nápovědy (Alt+F1) | Podle definice nabídky otevře `https://github.com/lextudio/OpenDevelop/blob/master/README.md` ve vašem prohlížeči. Kliknutí na tuto položku vyzkoušeno nebylo. |
| Průvodci | Otevře panel se všemi [průvodci](walkthroughs.md). |
| Web | Seznam odkazů, viz níže. |
| Zkontrolovat aktualizace… | Hledá novější vydání. Viz [Instalace](installation.md#updates). |
| O aplikaci… | Otevře okno O aplikaci. |

OpenDevelop nemá vlastní prohlížeč nápovědy: položka **Témata nápovědy** otevře webovou stránku.

### Podnabídka Web {#the-web-submenu}

Odkazy jsou OpenDevelop na GitHubu, Dokumentace, Ke stažení, Nahlásit problém, Přispívání, Oznámení o softwaru třetích stran a Podpořit OpenDevelop a za nimi projekty, na kterých OpenDevelop staví: AvalonEdit, AvalonDock, ILSpy, LibreWPF a SharpDbg. Položky a jejich webové adresy pocházejí z definice nabídky. Při zkoušce otevřeny nebyly.

### Okno O aplikaci {#the-about-window}

Příkaz **Nápověda > O aplikaci…** otevře okno **O aplikaci OpenDevelop**. Jeho karta **O aplikaci** říká, co je OpenDevelop, a uvádí verzi, verzi .NET, operační systém, jazykovou verzi, zda je proces 32bitový nebo 64bitový, a využitou paměť. Karta **Informace o verzi** při zkoušce otevřena nebyla. Pod kartami okno zobrazuje verzi a autorská práva. Když hlásíte problém, uveďte údaje z tohoto okna; viz [Řešení potíží](troubleshooting.md).
