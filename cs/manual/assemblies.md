# Čtení sestavení bez zdrojového kódu {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop zobrazuje zkompilovaný program nebo knihovnu .NET jako kód C#. Použijte to, abyste viděli, jak funguje knihovna, kterou používáte, nebo abyste nahlédli do programu, který jste sestavili. Dekompilátorem je engine nástroje [ILSpy](https://github.com/icsharpcode/ILSpy).

Sestavení se otevře jako projekt jen pro čtení v panelu **Projekty**. Panel **Sestavení** z dřívějších verzí už není. Další funkce dekompilátoru, například **Analyzovat**, tabulky metadat a porovnávání, popisuje stránka [OpenDevelop jako náhrada za ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Nahlédněte do kódu bez zdrojového textu](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Otevření sestavení {#open-an-assembly}

1. Zvolte **Soubor > Otevřít > Sestavení...**.
2. Vyberte jeden nebo více souborů `.dll` nebo `.exe`, balíček NuGet (`.nupkg`) nebo program publikovaný jako jeden soubor.

Řešení k tomu nepotřebujete. Pokud je nějaké otevřené, sestavení se objeví vedle jeho projektů.

Balíček může obsahovat tutéž knihovnu pro několik verzí .NET. OpenDevelop se pak zeptá, která **Sestavení, která se mají otevřít**, a sestavení pro nejnovější .NET je už vybrané. Pokud otevřete dvě z nich, mají v panelu **Projekty** stejný název; z prvních řádků každého souboru poznáte, ze kterého pochází.

### Další cesty {#other-ways-in}

- **Soubor > Otevřít > Otevřít z běžícího procesu...** uvádí programy .NET, které běží pod vaším účtem. Vyberte některý, abyste viděli jeho sestavení, a potom přidejte ta, která chcete, nebo zvolte **Přidat vstupní sestavení**.
- **Soubor > Otevřít > Otevřít sestavení z GAC...** je jen ve Windows.
- **Přejít k definici** na typu nebo členu knihovny otevře jeho kód, když není zdrojový kód.
- Během ladění otevřete rámec, který nemá zdrojový kód. Viz [Ladění kódu bez zdrojových souborů](debugging.md#decompiled-code).

Sestavení, která jste otevřeli sami, se při dalším spuštění otevřou znovu. Ta, která OpenDevelop otevřel kvůli definici, ne. Chcete-li některé zavřít, klikněte na něj v panelu **Projekty** pravým tlačítkem a zvolte **Zavřít**.

## Nalezení typu nebo členu {#find-a-type}

Rozbalte sestavení v panelu **Projekty**, abyste viděli jeho obory názvů. Rozbalte obor názvů, abyste viděli jeho typy, a typ, abyste viděli jeho členy. Typ má také **Základní typy** a, pokud od něj mohou být odvozeny jiné typy, **Odvozené typy**.

- Kliknutím na typ nebo člen uvidíte, který soubor obsahuje jeho kód. Složka **Zdrojový kód** se otevře a soubor označí rámeček. To, na co jste klikli, zůstane vybrané a žádný soubor se neotevře.
- Dvojím kliknutím na typ nebo člen otevřete jeho kód na správném řádku.
- Klikněte na něj pravým tlačítkem a zvolte **Zobrazit ve zdrojovém kódu**, abyste přešli k souboru v panelu. Táž nabídka obsahuje **Analyzovat**, **Dekompilovat na novou kartu** a **Uložit kód...**.

Složka **Zdrojový kód** obsahuje všechny soubory C# sestavení, jeden pro každý typ, a zpočátku je zavřená. Je v ní také označen soubor, který máte v editoru.

<a id="the-toolbar"></a>

## Čtení kódu {#read-the-code}

Otevřete typ nebo soubor ve složce **Zdrojový kód**. Jeho karta má zámek a za názvem **[dekompilováno]**. Kód můžete číst a kopírovat, ale ne měnit.

První řádky říkají, odkud kód pochází: sestavení a jeho verze, soubor nebo balíček a verze enginu dekompilátoru a OpenDevelopu. Když má sestavení soubor PDB, místní proměnné si zachovají názvy ze zdrojového kódu.

- **Přejít k definici** a **Najít odkazy** fungují jako ve vašem vlastním kódu. **Najít odkazy** také vede mezi vaším kódem a otevřeným sestavením, v obou směrech.
- **Najít základní symboly** a **Najít odvozené symboly** vypisují typy nad typem a pod ním.
- **Hledat v dokumentaci Microsoftu...** otevře dokumentaci typu nebo členu .NET ve vašem webovém prohlížeči.
- **Zobrazit IL** otevře [IL](ilspy.md#read-il) typu nebo metody.

Tyto položky jsou v nabídce, kterou otevře kliknutí pravým tlačítkem na název. Poprvé mohou v nabídce chybět **Přejít k definici**, **Najít odkazy** a dvě za nimi, protože OpenDevelop název ještě vyhledává. Otevřete nabídku znovu.

## Uložení jako projekt {#save-as-a-project}

Klikněte na sestavení v panelu **Projekty** pravým tlačítkem, zvolte **Uložit jako projekt C#...** a vyberte složku. OpenDevelop v ní vytvoří složku s názvem sestavení. Pokud tato složka existuje a není prázdná, nic se neuloží. Chcete-li uložit několik sestavení najednou, vyberte je a zvolte **Uložit jako řešení...**.

Zpráva uvede, kolik částí nešlo dekompilovat. Ukládají se i prostředky a zkompilovaný XAML se opět změní na soubory `.xaml`.

Uložený kód je jen začátek a bez úprav se nemusí sestavit. Projekt knihovny .NET Standard může odkazovat na soubory modulu runtime .NET ve vašem počítači. Pokud se nesestaví, nahraďte tyto odkazy balíčky NuGet, které knihovna používá.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Možnosti {#options}

**Nástroje > Možnosti > Dekompilátor** nastavuje verzi C# a styl kódu. Po **OK** se otevřená sestavení dekompilují znovu. Viz [možnosti dekompilátoru](ilspy.md#options).

Pokud nechcete během ladicí relace dekompilovaný kód, zrušte zaškrtnutí **Při ladění dekompilovat kód bez symbolů**.

## Vyzkoušené a nevyzkoušené {#tried-and-not-tried}

Tyto kroky jsem vyzkoušel v macOS a Linuxu s knihovnami Newtonsoft.Json, Serilog, knihovnami .NET a vlastními programy, většinou prostřednictvím automatizace IDE. Ve Windows vývojáři vyzkoušeli otevírání z GAC a z běžícího procesu.

Typy a členy v panelu **Projekty** jsem vyzkoušel s Newtonsoft.Json v testovací verzi 6.0.0 v macOS prostřednictvím automatizace, ne se skutečnou myší.
