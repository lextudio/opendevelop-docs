<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Publikujte doplněk

Zabalte svůj doplněk, otestujte balíček a umožněte ostatním nainstalovat si ho z GitHubu.

Toto je průvodce **Publikujte doplněk** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Otevřete svůj doplněk {#open}

Otevřete řešení doplňku, který funguje. Průvodce „Napište jednoduchý doplněk“ ukazuje, jak ho napsat.

## 2. Zabalte ho {#pack}

Klikněte pravým tlačítkem na projekt, vyberte „Otevřít v terminálu“ a zadejte tento příkaz:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

Ve složce bin/odaddin je teď soubor s názvem projektu a příponou .odaddin.

Potom tento krok označte jako hotový.

## 3. Otestujte balíček {#test}

Otevřete Nástroje > Správce doplňků, zvolte „Instalovat z archivu“ a vyberte soubor. Restartujte OpenDevelop a vyzkoušejte doplněk tak, jak ho budou používat vaši uživatelé.

Potom tento krok označte jako hotový.

## 4. Publikujte ho na GitHubu {#release}

Umístěte kód do veřejného repozitáře na GitHubu. Vytvořte tam vydání s tagem v1.0.0 a připojte soubor, na webu nebo pomocí GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Tag musí odpovídat verzi balíčku.

Potom tento krok označte jako hotový.

## 5. Řekněte ostatním, jak ho nainstalovat {#users}

Uživatelé zadají váš repozitář jako owner/name v Nástroje > Možnosti > Doplňky > Důvěryhodné repozitáře. Správce doplňků potom nabídne váš doplněk a jeho aktualizace. Doplněk má všechna práva svého uživatele, proto uveďte, kdo jste.

Potom tento krok označte jako hotový.

## 6. Učte se dál {#more}

Příručka uvádí pravidla pro verze a další způsoby publikování.

[Otevřít příručku](../../../extensibility/publishing.md)

## Další informace {#read-more}

- [AddIns](../../../manual/addins.md)
