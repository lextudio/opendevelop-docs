# Doplňky

Doplňky přidávají do OpenDevelopu funkce, například návrháře nebo jazyk. OpenDevelop jich obsahuje mnoho. **Správce doplňků** instaluje další a umí je také aktualizovat a odebírat.

Otevřete ho pomocí **Nástroje > Správce doplňků**.

![Správce doplňků](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Publikujte doplněk](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Seznamy {#the-lists}

Správce má tři seznamy:

- **Nainstalované** zobrazuje doplňky, které jste nainstalovali. Chcete-li vidět i ty, které jsou součástí OpenDevelopu, vyberte **Zobrazit předinstalované doplňky**.
- **Dostupné** zobrazuje doplňky, které můžete nainstalovat.
- **Aktualizace** zobrazuje novější verze doplňků, které máte.

Seznam zúžíte psaním do pole **Hledat**.

## Instalace doplňku {#install-an-addin}

Vyberte doplněk v seznamu **Dostupné** a zvolte **Instalovat**. Chcete-li doplněk nainstalovat ze souboru, zvolte **Instalovat z archivu** a vyberte jeho soubor `.odaddin` nebo `.addin`. Když otevřete soubor `.odaddin` pomocí **Soubor > Otevřít > Soubor**, OpenDevelop se také zeptá, zda ho nainstalovat; to jsem nezkoušel. Změna se projeví po restartování OpenDevelopu. Doplněk se vypíná pomocí **Zakázat** a odebírá pomocí **Odinstalovat**.

## Odkud doplňky pocházejí {#where-addins-come-from}

Správce uvádí doplňky, které na GitHubu vydávají repozitáře, kterým důvěřujete. OpenDevelop 6.0 na začátku důvěřuje repozitáři `lextudio/opendevelop-addins`. Další přidejte v části **Nástroje > Možnosti > Doplňky > Důvěryhodné repozitáře** ve tvaru `owner/repository`. V části **Nástroje > Možnosti > Doplňky > Obecné** je volba pro automatickou kontrolu aktualizací.

Doplněk běží uvnitř OpenDevelopu se všemi vašimi právy, takže může dělat cokoli, co vy. Důvěřujte jen repozitářům, jejichž autory znáte.

Doplněk, který nepodporuje váš systém, je při instalaci odmítnut se zprávou, která jmenuje podporované systémy.

## Doplňky z repozitáře opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

Repozitář `lextudio/opendevelop-addins` publikuje doplňky, které nejsou součástí balíčku OpenDevelopu, například klienta HTTP, profiler, pokrytí kódu, projekty C++ a návrhář pracovních postupů (Workflow Designer). Jsou méně stabilní a mají menší podporu než doplňky dodávané s OpenDevelopem. Stránka [Další doplňky (Preview)](extra-addins.md) je uvádí spolu s tím, co se ukázalo při jejich zkoušení.

## Napište vlastní {#write-your-own}

Viz [příručku k rozšiřitelnosti](../extensibility/README.md).
