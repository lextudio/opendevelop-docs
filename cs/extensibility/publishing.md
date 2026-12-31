# Balení a publikování

Rozšíření se publikují jako soubory `.odaddin` v GitHub Releases. Neexistuje žádná registrace ani centrální schvalování.

Rozšíření vyžadují OpenDevelop 6.0.0 nebo novější, proto to uveďte ve svém souboru README a v poznámkách k vydání.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Publikujte doplněk](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Vytvoření balíčku {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Výsledkem je `bin/odaddin/<project name>.odaddin`. Verze se do manifestu zapíše za vás. Musí to být [sémantická verze](https://semver.org/), například `1.2.3` nebo `1.2.3-rc.1`.

Chcete-li balíček otestovat, zvolte ve Správci doplňků **Instalovat z archivu...**.

## Publikování {#publish-it}

Vytvořte vydání ve **veřejném** repozitáři na GitHubu. Jeho značka je `v` následované verzí balíčku:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Značka a verze v balíčku se musí shodovat. Jinak ho OpenDevelop nenainstaluje.
- V každém vydání zachovejte stejný název souboru. OpenDevelop podle něj rozšíření rozpozná.
- Jedno vydání může obsahovat několik rozšíření. Ta pak sdílejí jeho verzi.
- Testovací verze označte jako předběžné (pre-release). Finální vydání OpenDevelopu je zobrazí jen tehdy, když je ve Správci doplňků zaškrtnuto **Zobrazit předběžné verze**.

## Jak ho uživatelé nainstalují {#how-users-install-it}

Uživatelé přidají váš repozitář ve tvaru `owner/repo` v části **Nástroje > Možnosti > Doplňky > Důvěryhodné repozitáře**. Poté Správce doplňků nabízí vaše rozšíření a jejich aktualizace. Vysvětlete uživatelům, proč vám mohou důvěřovat, protože rozšíření běží se všemi jejich právy, i ve vlastním procesu.

## Další způsoby publikování {#other-ways-to-publish}

Užitečná rozšíření pod licencí MIT lze navrhnout do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), kterému se ve výchozím nastavení důvěřuje. Navrhněte je pomocí issue typu „New add-in proposal“ v [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Schválení není zaručeno. [Příručka pro přispěvatele OpenDevelopu](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) tyto možnosti porovnává.
