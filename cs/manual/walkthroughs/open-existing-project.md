<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Otevřete projekt, který už máte

Přineste řešení nebo složku z jiného editoru a potom program sestavte a spusťte.

Toto je průvodce **Otevřete projekt, který už máte** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Otevřete ho {#open}

Vyberte řešení (.sln nebo .slnx) nebo soubor projektu. OpenDevelop pracuje s projekty ve stylu SDK: jejich první řádek uvádí Sdk. Starší projekty je nutné nejdřív převést.

Tlačítko v IDE: **Otevřít projekt/řešení**

## 2. Rozhodněte se, zda mu důvěřujete {#trust}

Sestavení projektu může spustit kód z jeho složky, proto se OpenDevelop nejdřív zeptá. Vyberte „Důvěřovat složce“, pokud víte, odkud kód pochází. V omezeném režimu můžete číst a upravovat, ale ne sestavovat ani spouštět. Rozhodnutí změníte v nabídce Nástroje > Důvěryhodnost pracovního prostoru. Potom tento krok označte jako hotový.

## 3. Sestavte program {#build}

Stiskněte F8. Pokud je něco špatně, uvede to panel „Seznam chyb“; dvojitým kliknutím na položku přejdete na dané místo. Pokud sada .NET SDK chybí nebo je nesprávná, vyberte jinou v Nástroje > Možnosti > .NET SDK. Potom tento krok označte jako hotový.

## 4. Spusťte ho {#run}

Pokud má řešení víc programů, klikněte v panelu „Projekty“ pravým tlačítkem na ten, který chcete spustit, a vyberte „Nastavit jako spouštěný projekt“. Potom stiskněte F5.

Tlačítko v IDE: **Spustit ladění**

## 5. Nebo otevřete složku {#folder}

Soubor > Otevřít > Otevřít složku otevře složku bez řešení, jako to dělají jiné editory. Panel „Projekty“ ukáže její soubory a program pro Node.js nebo webovou stránku v .vscode/launch.json lze spustit. Potom tento krok označte jako hotový.

## 6. Pokračujte dál {#more}

Manuál říká víc o řešeních, složkách a starších projektech.

[Otevřít manuál](../projects.md)

## Další informace {#read-more}

- [Váš první projekt](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
