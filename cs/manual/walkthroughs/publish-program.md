<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Publikujte aplikaci OpenAvalon

Vytvořte balíček svého programu, který si ostatní mohou nainstalovat.

Toto je průvodce **Publikujte aplikaci OpenAvalon** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Otevřete nebo vytvořte program {#create}

Otevřete svůj projekt OpenAvalon, nebo vyberte Soubor > Nový > Řešení a potom „OpenAvalon WPF Application“.

## 2. Ověřte, že funguje {#run}

Stiskněte F5 a program vyzkoušejte. Potom ho zavřete.

## 3. Spusťte průvodce {#wizard}

Vyberte projekt v panelu „Projekty“ a stiskněte toto tlačítko, nebo na projekt klikněte pravým tlačítkem a vyberte „Publikovat“. Zvolte, co ostatní dostanou: balíček .msix se vytváří ve Windows, .app nebo .dmg v macOS, balíček .deb v Linuxu a macOS.

Tlačítko v IDE: **Publikovat**

## 4. Popište aplikaci {#about}

Zadejte název, ID aplikace a verzi. ID zůstává pro všechny verze stejné, například com.example.myapp. Tyto hodnoty se ukládají do souboru projektu. U balíčku pro Linux zadejte i správce balíčku.

## 5. Rozhodněte o podpisu {#sign}

Podepsaný balíček se nainstaluje bez varování. K tomu potřebujete certifikát pro Windows nebo Developer ID od Applu pro macOS. Dokud průvodce zkoušíte, můžete podpis vynechat.

## 6. Získejte balíček {#result}

Poslední stránka balíček sestaví. „Zobrazit ve složce“ vede k souboru. Stránka ukazuje i příkaz, který můžete použít ve vlastních skriptech.

## 7. Vyzkoušejte ho na jiném počítači {#try}

Nainstalujte balíček na počítač, který nemá .NET SDK. Než budete publikovat znovu, zvyšte verzi.

## Další informace {#read-more}

- [Publish a program](../../../manual/publishing.md)
