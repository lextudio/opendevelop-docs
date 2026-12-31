# Balíčky NuGet

Balíček NuGet je knihovna, kterou přidáte do projektu. OpenDevelop přidává, aktualizuje a odebírá balíčky v okně **Spravovat balíčky** a výsledek zapisuje do souboru projektu.

Tyto kroky byly vyzkoušeny v macOS s projektem Windows Forms a zdrojem balíčků nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Použijte balíček NuGet](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Přidání balíčku {#add-a-package}

1. Vyberte projekt v panelu **Projekty**.
2. Zvolte **Projekt > Spravovat balíčky...**. Okno se otevře s kartou **Dostupné** a seznamem oblíbených balíčků.
3. Do vyhledávacího pole napište název a stiskněte Enter, nebo vyberte balíček ze seznamu. Podokno vpravo zobrazí podrobnosti vybraného balíčku, například autora, verzi, licenci a závislosti.
4. Na řádku balíčku stiskněte **Přidat**.

![Okno Spravovat balíčky s kartou Dostupné](../../manual/images/manage-packages.png)

OpenDevelop přidá do souboru projektu řádek, například:

```xml
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

Balíček se obnoví při dalším sestavení. **Projekt > Obnovit balíčky** stáhne balíčky, na které projekt odkazuje, bez sestavování. Do té doby karta **Nainstalované** u balíčku uvádí „Not restored yet“.

**Obnovit balíčky** používá sadu SDK, kterou jste zvolili v části **Nástroje > Možnosti > Obecné > .NET SDK**. V [Omezeném režimu](workspace-trust.md) se nespouští. Obojí jsem vyzkoušel v macOS.

## Odebrání nebo aktualizace balíčku {#remove-or-update-a-package}

Karta **Nainstalované** uvádí balíčky projektu. Stisknutím **Odebrat** na řádku balíček vyjmete; jeho řádek se odstraní ze souboru projektu. Karta **Aktualizace** uvádí balíčky, které mají novější verzi. V testu byla prázdná, takže aktualizace vyzkoušena nebyla.

Okno má další karty: **Nedávné**, **Závislosti**, **Sjednotit** a **Centrální balíčky**. Vyzkoušeny nebyly.

## Zdroje balíčků {#package-sources}

Rozevírací seznam nad vyhledávacím polem volí, kde se hledá. Seznam odpovídá seznamu v **Nástroje > Možnosti > Správa balíčků > Zdroje balíčků**. Zaškrtnutím **Zahrnout předběžné verze** uvidíte verze Preview; to vyzkoušeno nebylo.

## Kontrola podpisů {#signatures}

NuGet před instalací balíčku kontroluje jeho podpis. Když tato kontrola na vašem počítači selže, ačkoli je balíček v pořádku, můžete ji v macOS a Linuxu vypnout: zaškrtněte **Nekontrolovat podpisy balíčků NuGet** v **Nástroje > Možnosti > Správa balíčků > Obecné**. Bez kontroly si nikdo nevšimne padělaného nebo změněného balíčku, proto ji nechte zapnutou, pokud to nepotřebujete. Ve Windows NuGet kontroluje vždy. Tuto volbu jsem nezkoušel.

## Konzola správy balíčků {#the-package-manager-console}

**Zobrazení > Konzola správy balíčků** otevře kartu panelu **Terminál** s názvem „Package Manager Console“ a názvem projektu. Otevřela se a zobrazila prázdnou výzvu. Co přijímá, vyzkoušeno nebylo.
