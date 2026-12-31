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
<PackageReference Include="Serilog" Version="4.4.2" />
```

Balíček se obnoví při dalším sestavení. **Projekt > Obnovit balíčky** stáhne balíčky, na které projekt odkazuje, bez sestavování. Do té doby karta **Nainstalované** u balíčku uvádí „Not restored yet“.

**Obnovit balíčky** používá sadu SDK, kterou jste zvolili v části **Nástroje > Možnosti > Obecné > .NET SDK**. V [Omezeném režimu](workspace-trust.md) se nespouští. Obojí jsem vyzkoušel v macOS.

## Odebrání nebo aktualizace balíčku {#remove-or-update-a-package}

Karta **Nainstalované** uvádí balíčky projektu. Stisknutím **Odebrat** na řádku balíček vyjmete; jeho řádek se odstraní ze souboru projektu. Karta **Aktualizace** uvádí balíčky, které mají novější verzi. V testu byla prázdná, takže aktualizace vyzkoušena nebyla.

Okno má další karty: **Nedávné**, **Závislosti**, **Sjednotit** a **Centrální balíčky**. Vyzkoušeny nebyly.

## Balíčky celého řešení {#solution-packages}

Od verze 6.0.1 funguje **Spravovat balíčky** také na všech projektech najednou. Vyberte řešení v panelu **Projekty**, klikněte na něj pravým tlačítkem a zvolte **Spravovat balíčky...**. Funguje to s projekty ve stylu SDK. Řešení s jedním projektem se bere jako tento projekt.

- Karta **Nainstalované** má pro každý balíček jeden řádek s nejvyšší verzí, kterou některý projekt používá. Podrobnosti uvádějí projekty a jejich verze.
- Karta **Aktualizace** uvede balíček, jakmile je byť jen jeden projekt pozadu. **Aktualizovat vše** aktualizuje všechny projekty, které jsou pozadu.
- **Spravovat** na řádku zobrazí projekty, každý se zaškrtávacím políčkem. Na kartách **Nainstalované** a **Dostupné** zaškrtnutí znamená, že projekt balíček má: zaškrtnutím balíček nainstalujete, zrušením zaškrtnutí ho odeberete. Projekt, který balíček už má, si ponechá svou verzi. Verzi změníte na kartě **Aktualizace** nebo **Sjednotit**. Na kartě **Aktualizace** můžete zaškrtnout jen projekty se starší verzí.

Pokud vaše řešení uchovává verze v souboru `Directory.Packages.props`, aktualizace změní sdílenou verzi. Ta pak platí i pro projekty, které jste nezaškrtli, a ty se obnoví při příštím sestavení. Projekt s `VersionOverride` mění jen svou vlastní verzi. Tyto verze se zobrazují také ve správci balíčků, v panelu **Projekty** a v panelu **Vlastnosti**.

Projekt s několika položkami `PackageReference` pro jeden balíček, například s jednou pro každou cílovou architekturu, se neaktualizuje. Zpráva vás vyzve k úpravě souboru projektu. Soubor `packages.config` zde není podporován.

## Během operace {#package-operations}

Od verze 6.0.1 řádek ve spodní části okna sděluje, co se právě děje, a nad ním je ukazatel průběhu. Uvádí každou změnu a její pořadí, například **Aktualizuje se Serilog na 4.4.2 v Lib (2 z 4)**. Nejprve se změní všechny projekty a potom se společně obnoví. Během obnovování řádek zobrazuje čas a poslední řádek výstupu.

Chcete-li operaci zastavit, stiskněte **Zrušit** vedle řádku nebo klávesu Escape. Co je do té doby obnovené, zůstane, a zbytek se vrátí zpět. Zavřením okna se operace nezruší.

Pokud projekt nelze obnovit, jeho soubor se vrátí do předchozího stavu, stejně jako ve Visual Studiu. Ostatní projekty zůstanou změněné. V souboru `Directory.Packages.props` se vrátí verze, které používá neúspěšný projekt, a to pro všechny projekty. OpenDevelop nepřepíše soubor, který obsahuje jiné změny, a zpráva to uvede.

## Zdroje balíčků {#package-sources}

Rozevírací seznam nad vyhledávacím polem volí, kde se hledá. Seznam odpovídá seznamu v **Nástroje > Možnosti > Správa balíčků > Zdroje balíčků**. Zaškrtnutím **Zahrnout předběžné verze** uvidíte verze Preview; to vyzkoušeno nebylo.

## Kontrola podpisů {#signatures}

NuGet před instalací balíčku kontroluje jeho podpis. Když tato kontrola na vašem počítači selže, ačkoli je balíček v pořádku, můžete ji v macOS a Linuxu vypnout: zaškrtněte **Nekontrolovat podpisy balíčků NuGet** v **Nástroje > Možnosti > Správa balíčků > Obecné**. Bez kontroly si nikdo nevšimne padělaného nebo změněného balíčku, proto ji nechte zapnutou, pokud to nepotřebujete. Ve Windows NuGet kontroluje vždy. Tuto volbu jsem nezkoušel.

## Konzola správy balíčků {#the-package-manager-console}

**Zobrazení > Konzola správy balíčků** otevře kartu panelu **Terminál** s názvem „Package Manager Console“ a názvem projektu. Otevřela se a zobrazila prázdnou výzvu. Co přijímá, vyzkoušeno nebylo.
