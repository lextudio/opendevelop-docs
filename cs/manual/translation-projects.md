# Překlad mnoha souborů najednou

Projekt překladu soustředí všechny soubory s texty do jedné pracovní plochy. Vidíte všechny texty jednoho jazyka v jednom seznamu se souborem, ve kterém jsou, a všude se používají stejné termíny. Takovým projektem se překládá i sám OpenDevelop. Jak upravit jeden soubor, popisuje stránka [Překlad souborů .resx](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Přeložte program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Překlad OpenDevelopu {#translate-opendevelop}

1. Získejte zdrojový kód: naklonujte `https://github.com/lextudio/OpenDevelop`.
2. Zvolte **Soubor > Otevřít > Projekt/řešení** a otevřete v něm `translations/OpenDevelop.transproj`. OpenDevelop sestavovat nemusíte.
3. Na kartě jsou uvedeny jazyky a soubory a to, jak daleko každý je. Pokud se neotevře sama, klikněte pravým tlačítkem na projekt v panelu **Projekty** a zvolte **Přeložit**.
4. Vedle svého jazyka zvolte **Otevřít**.
5. Zkontrolujte své jméno nad seznamem, v poli s obrázkem osoby. Pochází z vašeho účtu GitHub, když jste přihlášeni, jinak z nastavení Gitu, a můžete napsat jiné. Zapisuje se do souborů překladů spolu s tím, co přeložíte nebo zkontrolujete, takže ho může číst každý.
6. Vyberte text a přečtěte si originál a překlad ve dvou velkých polích pod seznamem. Je-li překlad chybný, opravte ho. Potom stiskněte Ctrl+Enter, nebo zvolte **Zkontrolováno, další**: označí text jako zkontrolovaný a přejde na další. Chcete-li text přenechat někomu jinému, stiskněte Ctrl+Shift+Enter nebo zvolte **Přeskočit**.
7. Uložte pomocí **Soubor > Uložit vše**. Tím se zapíše soubor překladu vašeho jazyka, například `translations/xliff/fr.xlf`.
8. Potvrďte tento soubor v Gitu (commit), spolu s `translations/OpenDevelop.tbx`, pokud jste změnili termíny, a otevřete pull request.

Soubory, které OpenDevelop čte, se ze souborů překladů vytvářejí při sestavení, takže není potřeba měnit nic dalšího. Anglické texty jsou v `StringResources.resx` a v souborech `string-resources.json` doplňků.

Jazyk nemusíte dokončit. Pomůže i pull request s několika zkontrolovanými texty. Když projekt znovu otevřete, Překlady zobrazí jazyk, filtry a text, u kterého jste skončili.

### Pokud nepoužíváte Git {#if-you-do-not-use-git}

*Zatím nevyzkoušeno: otevření projektu z rozbaleného souboru ZIP v IDE. Sestavení tímto způsobem fungovalo.*

Git a pull request jsou způsob, který doporučujeme: vidíme přesně, co jste změnili, a vaše jméno je v historii. Pokud Git nepoužíváte, můžete soubor místo toho poslat:

1. Místo kroku 1 si stáhněte [zdrojový kód jako soubor ZIP](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) a rozbalte ho.
2. Proveďte kroky 2 až 7.
3. Vložte soubor překladu svého jazyka do souboru ZIP. GitHub nepřijímá soubory `.xlf` tak, jak jsou.
4. Přiložte soubor ZIP ke komentáři v [issue svého jazyka](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) a uveďte, kterého dne jste stáhli zdrojový kód. Vaše změny doplníme za vás.

Soubor pošlete brzy po stažení zdrojového kódu. Čím déle čekáte, tím víc textů se mezitím změní.

## Jak najít, na čem pracovat {#find-what-to-work-on}

- **Začněte zde** zobrazí jen texty, které uživatelé vidí nejčastěji, například hlavní nabídku a Úvodní stránku. Je to dobré první kolo.
- **Skrýt zkontrolované** vynechá, co je hotovo. Funguje spolu s ostatními filtry.
- První pole zobrazí jen některé texty, například ty bez překladu nebo s problémem.
- **Nezkontrolováno** v prvním poli zobrazí překlady, které ještě nikdo neověřil.
- Druhé pole zobrazí jen texty jednoho souboru.
- **Referenční jazyk** zobrazí vedle originálu jiný jazyk.

## Ověřte, zda se překlad hodí {#see-whether-a-translation-fits}

Krátký text lze často přeložit několika způsoby. Pod seznamem vidíte, co pomůže rozhodnout:

- **Kde se zobrazuje** jmenuje místa textu v programu, nejvýše tři.
- Text nabídky je zobrazen ve své nabídce spolu s překlady okolních položek. Přístupová klávesa, která se v nabídce vyskytuje víc než jednou, je označena. Kliknutím na položku přejdete na její text.
- Diagram ukazuje související texty: texty se stejným nebo podobným originálem, se stejným termínem nebo ze stejné oblasti. Najeďte na kartu a uvidíte, jak souvisí, a kliknutím na ni tam přejdete. Šipka na panelu nástrojů se vrací zpět. Tlačítko **Zobrazit jako diagram** přepíná mezi diagramem a seznamem.

Část, která pro text nemá co zobrazit, je skrytá. Tlačítko **Podrobnosti o vybrané položce** na panelu nástrojů skryje všechny a znovu je zobrazí.

Některé texty mají přístupovou klávesu, například `&Open`, nebo zástupný symbol, například `{0}`. Ponechte ukazatel myši na poli originálu nebo překladu a přečtete si, co s ním dělat.

## Kdo text přeložil a kdo ho zkontroloval {#see-who-translated-a-text-and-who-checked-it}

Sloupec **Stav** ukazuje, jak daleko každý text došel, a tedy co je potřeba udělat:

| Stav | Co udělat |
|---|---|
| **Nepřeloženo** | Napsat překlad. |
| **Nutno ověřit** | Porovnat překlad s originálem a opravit ho, například proto, že se původní text změnil. |
| **Ke kontrole** | Přečíst překlad a v případě potřeby ho opravit. |
| **Částečně zkontrolováno** | Totéž. Text přišel s pull requestem, z něhož člověk zkontroloval jen část. |
| **Zkontrolováno** | Nic. Pokud překlad změníte, musí se zkontrolovat znovu. |

Po každém z prvních čtyř stiskněte Ctrl+Enter. Kliknutím na záhlaví **Stav** seřadíte seznam tak, že texty, které potřebují práci, budou první.

Ponechte ukazatel myši na stavu a tyto kroky uvidíte jako malý diagram. Označuje současný krok, jmenuje, kdo text přeložil a kdo ho zkontroloval, pokud je to známo, a říká, co udělat dál.

**Zobrazit všechny sloupce** na panelu nástrojů zobrazí v samostatných sloupcích, co zaznamenává soubor překladu. Dva z nich říkají, jak moc se na překlad můžete spolehnout:

| Sloupec | Co říká |
|---|---|
| **Původ** | Kdo překlad vytvořil: jméno osoby nebo název nástroje AI. **Neznámý** znamená, že nic neukazuje, kdo ho vytvořil. Nástroj AI, jehož model není znám, je tak uveden. |
| **Kontrola** | Zda ho zkontroloval člověk: **Nezkontrolováno**, **Částečně zkontrolováno** nebo **Zkontrolováno**, se jménem kontrolujícího. |

Překlad od AI je vždy takto označen. Obvykle zůstává **Ke kontrole**, dokud ho člověk nepřečte a neoznačí.

Výjimka: některé texty jsou **Zkontrolováno** bez jména kontrolujícího. Jsou stejné jako překlad Microsoftu pro tutéž volbu, příkaz nebo vlastnost a poznámka vybraného textu obsahuje odkaz na něj.

Když se původní text změní, musí se jeho překlad znovu zkontrolovat.

## Práce se soubory překladů {#work-with-the-translation-files}

Překladatelé pracují na jednom souboru pro každý jazyk, například `xliff/fr.xlf` ve složce projektu. Obsahuje texty všech souborů programu a také to, co tyto soubory pojmout neumějí: původ, kontrolu a poznámky. Program ho nečte. Čte vlastní soubory `.resx` a `string-resources.json`, které se zapisují ze souboru překladu.

V projektu samotného OpenDevelopu je zapisuje sestavení a v repozitáři jsou jen soubory překladů. Přidáte-li do OpenDevelopu anglický text, klikněte pravým tlačítkem na projekt v panelu **Projekty**, zvolte **Aktualizovat soubory překladů** a potvrďte (commit) spolu s ním i změněné soubory `.xlf`.

Soubory překladů jsou ve formátu XLIFF 2.1, což je standardní formát, takže je může upravovat i překladatelský nástroj, který XLIFF 2.1 čte. Původ textu změněného tímto způsobem je **Neznámý** a považuje se za **Nezkontrolováno**, dokud ho někdo neoznačí v Překladech.

## Používejte stejné termíny {#use-the-same-terms}

Termíny jsou vpravo. Každý má upřednostňovaný překlad a může mít další povolené, tvary slova a překlady, které se nesmějí použít.

- Vyberte text a uvidíte termíny, které obsahuje.
- Vyberte termín a tlačítkem filtru zobrazíte všechny texty, které ho používají. Seznam také říká, kolik z nich termín nedodržuje.
- Změníte-li upřednostňovaný překlad termínu, Překlady vypíší texty, které mají ten starý, s novým textem vedle. Zrušte zaškrtnutí u těch, které chcete ponechat, a zvolte **Nahradit vybrané**.
- U jazyka s koncovkami, například ruštiny nebo finštiny, zadejte jako tvar slova tu část slova, která se nikdy nemění.

Termíny jsou v souboru TBX, standardním formátu, který čtou i jiné překladatelské nástroje. Tlačítko importu převezme termíny z jiného souboru TBX, které vaše texty používají.

## Vytvoření projektu pro vlastní aplikaci {#make-a-project-for-your-own-app}

Zvolte **Soubor > Nový > Řešení** a vyberte **Translation Project**. Soubor `.transproj` jmenuje soubory k překladu:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Jmenuje soubory s původními texty. Překlady, například `Text.fr.resx` pro `Text.resx`, se najdou podle názvů a chybějící soubor se vytvoří s prvním překladem. `<Languages>` uvádí jazyky, například `de;fr`. Když je prázdný, má projekt jazyky, které mají jeho soubory.

`<XliffFolder>` jmenuje složku souborů překladů. Nový projekt ji má. Do `<PropertyGroup>` staršího projektu přidejte tento řádek:

```xml
<XliffFolder>xliff</XliffFolder>
```

Bez něj projekt nemá soubory překladů a Překlady neukazují, kdo text přeložil a kdo ho zkontroloval.

### Udržujte oba druhy souborů shodné {#keep-both-kinds-of-files-the-same}

V projektu ze šablony vložte do repozitáře soubory překladů i soubory programu. Uložení jazyka v Překladech zapisuje obojí. Chcete-li to udělat ručně, klikněte pravým tlačítkem na projekt v panelu **Projekty**:

- **Aktualizovat soubory překladů** převezme texty, které byly v souborech programu přidány, změněny nebo odstraněny, například poté, co jste stáhli nové commity.
- **Zapsat soubory programu** zapíše soubory programu ze souborů překladů, například poté, co jste soubor `.xlf` upravili jiným nástrojem.

Pokud byl překlad změněn na obou místech, ponechá se text ze souboru programu a musí se znovu zkontrolovat. Ten druhý je v poznámce k textu.

### Ponechání jen souborů překladů {#keep-only-the-translation-files}

S balíčkem [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) vytváří soubory `.resx` ostatních jazyků sestavení, jako v projektu samotného OpenDevelopu. V repozitáři jsou pak jen soubory `.xlf`. Balíček je verze Preview. Šablona **Translation Project** ho nepoužívá, proto změňte projekt ručně:

1. Pokud už váš program má překlady, nejdřív zvolte **Aktualizovat soubory překladů**, aby soubory `.xlf` obsahovaly všechny. Potvrďte (commit) soubory `.xlf` a potom odstraňte staré soubory ostatních jazyků, například `Texts.fr.resx`. Pokud zůstanou, sestavení programu se zastaví s chybou MSB3577, protože každý jazyk je tam dvakrát.
2. V prvním řádku souboru `.transproj` uveďte sadu SDK a její verzi a vypište jazyky. Tento příklad je ve složce `translations` vedle složky `App` programu:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` je složka, pod kterou jsou všechny soubory s původními texty.
3. Do souboru projektu programu přidejte tento cíl. Složka v `Link` je ta, která obsahuje původní soubor `.resx`:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Sestavte program a zkontrolujte, že zobrazuje překlady. Sestavení zapisuje soubory ostatních jazyků pod `obj/culture` ve složce projektu překladu.

OpenDevelop tuto sadu SDK obsahuje. `dotnet build` ji bere z nuget.org a potřebuje .NET 10 nebo novější.

### Použití termínů jiného projektu {#use-the-terms-of-another-project}

Rozšíření by mělo používat stejná slova jako program, který rozšiřuje. Se sadou SDK může jeho projekt překladu odkazovat na projekt programu:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Termíny druhého projektu platí i zde. Měnit je lze jen tam.
- Termín patří jen do jednoho projektu. Je-li slovo v obou seznamech, sestavení se zastaví s chybou LXTR005, která ho jmenuje. Odstraňte ho ze svého seznamu.
- Bez `<Languages>` má projekt jazyky toho druhého.
- Texty druhého projektu zůstávají tam. Zde se nesestavují ani nepočítají.

Vyžaduje to sadu SDK verze 0.1.0-preview.12.1 nebo novější.
