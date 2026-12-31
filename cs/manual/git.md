# Git

OpenDevelop zobrazuje stav vašich souborů v Gitu. Má také dvě zobrazení repozitáře:

- **[Změny Git](#stage-and-commit)** přidává vaše změny do indexu a vytváří z nich commity.
- **[Git Workbench](#git-workbench)** zobrazuje graf všech commitů a pracuje s větvemi, značkami a položkami stash.

Používají `git` vašeho počítače s vaším nastavením, přihlášením a háčky. Pokud ho OpenDevelop nenajde, [nastavte jeho cestu](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Uchovávejte verze pomocí Gitu](walkthroughs/use-git.md), [Slučujte větve v Gitu](walkthroughs/git-branches.md), [Pracujte s GitHubem](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Co zobrazuje panel Projekty {#what-the-projects-pad-shows}

Když je složka řešení repozitářem Git, má soubor, který jste změnili, v panelu **Projekty** na ikoně malou značku.

![Změněný soubor označený v panelu Projekty](../../manual/images/git.png)

## Změněné řádky v editoru {#changed-lines-in-the-editor}

V souboru, který Git sleduje, označuje pruh v okraji vlevo od kódu řádky, které se liší od posledního commitu:

| Barva | Význam |
|---|---|
| Zelená | Řádky, které jste přidali |
| Modrá | Řádky, které jste změnili, a řádek nad řádky, které jste odstranili |
| Žlutá | Řádky, které jste změnili od posledního uložení souboru |

Přidaný řádek vedle změněného je označen modře jako součást změny. Pruhy se zobrazují i u souboru, který není v otevřeném řešení.

Najetí myší na pruh má v překryvném okně ukázat commitnutou verzi těchto řádků; to vyzkoušeno nebylo.

## Příkazy {#commands}

Klikněte pravým tlačítkem na řešení, projekt, složku nebo soubor v panelu **Projekty**. Tyto příkazy jsou na konci nabídky:

| Chcete-li | Příkaz | Co se otevře |
|---|---|---|
| Vytvořit commit svých změn | **Git Commit** | **Změny Git** |
| Zjistit, co se změnilo | **Git Diff** | [Porovnání](#compare-a-file) u souboru, nebo **Změny Git** u složky |
| Přečíst historii | **Git Show Log** | Protokol v panelu **Výstup** |
| Zobrazit graf repozitáře | **Zobrazit v Git Workbench** | **Git Workbench** |

## Přidání do indexu a commit {#stage-and-commit}

Otevřete **Zobrazení > Změny Git**. Panel je vpravo.

Od verze 6.0.1, pokud řešení nebo otevřená složka není v repozitáři Git, zvolte v panelu **Vytvořit repozitář Git**. Vytvoří repozitář v této složce, přidá `.gitignore` pro .NET, pokud tam žádný není, a nic nepotvrdí. První větev se jmenuje podle vašeho nastavení Gitu `init.defaultBranch`. Pracovní prostor musí být [důvěryhodný](first-project.md#open-a-project-you-already-have).

1. Najeďte na soubor v části **Not staged** a zvolte **Přidat do indexu**, nebo nad seznamem **Přidat vše do indexu**.
2. Napište zprávu commitu.
3. Zvolte **Commit**, nebo ve zprávě stiskněte Ctrl+Enter.

Chcete-li opravit poslední commit, nejdřív vyberte **Opravit**. Pokud je zpráva prázdná, OpenDevelop doplní zprávu posledního commitu.

**Zahodit změny** zahodí to, co není v indexu. OpenDevelop se zeptá dvakrát. Nové soubory se odstraní. Nelze to vrátit.

Tlačítka nahoře provádějí fetch, pull, push a stash. Číslo u **Pull** nebo **Push** říká, kolik commitů čeká.

Od verze 6.0.1 panel po potvrzení zobrazí hash a předmět commitu. V repozitáři bez vzdáleného repozitáře jsou tlačítka **Fetch**, **Pull** a **Push** šedá.

Soubor se v seznamu objeví, jakmile ho v OpenDevelopu uložíte, vytvoříte, odstraníte nebo přejmenujete.

## Porovnání souboru {#compare-a-file}

Dvakrát klikněte na soubor v okně **Změny Git** nebo v podrobnostech commitu. Karta zobrazí celý soubor před a po vedle sebe. Alt+šipka dolů a Alt+šipka nahoru přejdou na další a předchozí změnu.

![Změny Git vpravo a porovnání souboru Program.cs](../../manual/images/git-changes.png)

U změn, které nejsou commitnuté, nemusíte brát celý soubor:

- **Jedna změna:** tlačítky mezi oběma stranami ji přidejte do indexu, odeberte z indexu nebo ji zahoďte.
- **Některé řádky:** vyberte je, klikněte pravým tlačítkem a zvolte **Přidat vybrané řádky do indexu**, **Odebrat vybrané řádky z indexu** nebo **Zahodit vybrané řádky**.

Soubor, který není textem v UTF-8, lze do indexu přidat jen celý.

## Git Workbench {#git-workbench}

Otevřete **Zobrazení > Git Workbench**. Karta zobrazí nejnovějších 300 commitů s jejich větvemi, značkami a položkami stash. **Načíst další** získá starší.

![Graf malého repozitáře v Git Workbench](../../manual/images/git-workbench.png)

| Chcete-li | Jak |
|---|---|
| Zobrazit commit a jeho soubory | Vyberte ho |
| Porovnat dva commity | Vyberte oba |
| Najít commit | Do **Hledat commity** napište zprávu, autora, větev, značku nebo hash a stiskněte Enter. Prohledávají se jen načtené commity |
| Zobrazit jednu větev nebo skrýt vzdálené | Použijte seznam větví a **Zobrazit vzdálené větve** na panelu nástrojů |
| Vytvořit větev nebo značku, provést cherry-pick, revert, checkout nebo reset | Klikněte pravým tlačítkem na commit |
| Provést checkout, merge, rebase, push, přejmenování nebo odstranění větve | Klikněte pravým tlačítkem na její název v grafu. Dvojité kliknutí provede checkout |
| Použít nebo zahodit položku stash | Klikněte na ni pravým tlačítkem |

Než příkaz přijde o práci, přepíše commity nebo změní vzdálený repozitář, OpenDevelop se vás zeptá.

Pokud otevřený soubor obsahuje text, který jste neuložili, checkout a tvrdý reset se vás nejdřív zeptají. **Zrušit** text ponechá.

Pokud repozitář obsahuje submoduly, vyberte některý v seznamu repozitářů.

### Které značky jsou odeslány {#see-which-tags-are-pushed}

| Graf ukazuje | Značka |
|---|---|
| `v1.0 \| origin` | Je ve vzdáleném repozitáři `origin` |
| `v1.0 \| ↑` | Není v žádném vzdáleném repozitáři |
| `v1.0 \| origin ≠` | Na `origin` je na jiném commitu |
| `v1.0` | Neznámo. Zvolte **Aktualizovat** a zeptejte se vzdáleného repozitáře |

Když odesíláte větev, OpenDevelop nabídne značky, které vzdálený repozitář nemá, ale nevybere je: značka může spustit vydání. Chcete-li odeslat nebo odstranit jednu značku, klikněte na ni pravým tlačítkem.

## Řešení konfliktů {#resolve-conflicts}

Když se merge, rebase, cherry-pick nebo revert zastaví na konfliktu, otevře se **Změny Git** a zobrazí **Pokračovat** a **Přerušit**.

1. Dvakrát klikněte na soubor s konfliktem. Obě strany jsou nahoře a výsledek dole.
2. U každého konfliktu zvolte vlevo od výsledku **Vlevo**, **Vpravo** nebo **Obojí**, nebo výsledek upravte. Alt+šipka dolů přejde na další konflikt, Alt+šipka nahoru na předchozí.
3. Když je **Conflicts left** 0, zvolte **Označit jako vyřešené**. Tím se soubor uloží, přidá do indexu a karta se zavře.
4. Když jsou vyřešeny všechny soubory, zvolte v okně **Změny Git** **Pokračovat**. Po merge se tím vytvoří slučovací commit.

![Tři konflikty v Plant.cs s volbami Vlevo, Vpravo a Obojí u každého](../../manual/images/git-merge.png)

Chcete-li pro celý soubor vzít jednu stranu, klikněte na něj v okně **Změny Git** pravým tlačítkem a zvolte **Použít jednu stranu**. Je to způsob i pro obrázky a pro soubor, který jedna strana odstranila.

**Přerušit** vrátí stav před operací. Konflikty, které jste vyřešili, se ztratí.

## Možnosti {#options}

V části **Nástroje > Možnosti > Git AddIn**:

| Volba | Výchozí |
|---|---|
| **Automaticky přidávat nové soubory do Gitu** | Zapnuto |
| **Automaticky odebírat smazané soubory z Gitu** | Zapnuto |
| **Cesta ke gitu (prázdné: vyhledat)** | Prázdné |
| **Git Workbench: počet commitů načítaných najednou** | 300 |
| **Git Workbench: ask the remotes for their tags when a repository is opened, to show which are pushed** | Zapnuto |

## Omezení {#limits}

- Ve složce, které [nedůvěřujete](workspace-trust.md), si můžete repozitář prohlížet, ale ne ho měnit: `git` může spouštět programy, které repozitář jmenuje.
- Neexistuje interaktivní rebase a nemůžete přidávat ani upravovat vzdálené repozitáře.
- Tato zobrazení má i [webová verze](web.md) pro repozitáře na GitHubu. Nemá [žádné háčky, žádné SSH ani Git LFS](web.md#git).

Vývojáři tato zobrazení vyzkoušeli ve Windows a macOS a kartu, která [řeší konflikty](#resolve-conflicts), jen ve Windows. Já jsem je nezkoušel.

## Další práce s Gitem {#other-git-work}

Pro všechno ostatní otevřete panel **Terminál** a používejte `git` tam. **Git Workbench** ukáže výsledek sám. Terminál se spustí ve složce projektu, na který kliknete pravým tlačítkem, příkazem **Otevřít v terminálu**.

Klonování repozitáře z GitHubu popisuje stránka [GitHub](github.md).
