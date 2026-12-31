# Keystone Shell: produkty postavené na hostiteli OpenDevelopu {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell je experiment, který OpenDevelop ořezává na samostatné produkty. Produkt je okno OpenDevelopu a zavaděč doplňků s vlastním názvem a ikonou, jen s částmi IDE, které potřebuje, a s jedním nebo několika rozšířeními. Visual Studio mělo stejnou myšlenku ve svém izolovaném prostředí (isolated shell). „Keystone Shell“ je kódové označení, stejně jako samotný Keystone.

Tato stránka vysvětluje, jak to funguje a proč. Neříká, jak produkt sestavit, protože pro to zatím žádná sada SDK neexistuje.

::: warning Stav
Standard je návrh a během verzí 6.x je experimentální. Existují tři produkty ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) a [OpenProbe](../tools/openprobe.md)) a sestavil a vyzkoušel jsem je jen místně v macOS s čipem Apple. Nic není ke stažení a Windows ani Linux nebyly vyzkoušeny.
:::

## Myšlenka {#the-idea}

Některé věci, které OpenDevelop umí, jsou užitečné i bez IDE kolem: správa kontejnerů, čtení zkompilované knihovny, profilování programu. Místo psaní druhé aplikace pro každou z nich je rozšíření, které tu práci dělá, totéž, jaké načítá IDE. Produkt přidává jen název, ikonu a seznam.

Z toho vyplývají čtyři pravidla:

- **Jedno rozšíření, dva domovy.** Produkt neobsahuje žádný kód funkcí. Jeho funkce jsou v rozšířeních, která se beze změny načítají i v IDE, a rozšíření se nikdy neptá, v kterém produktu běží. Ptá se, zda je nějaká schopnost k dispozici.
- **Jen Keystone.** Rozšíření v produktu používají pouze [rozhraní API Keystone](concepts.md). Starý systém doplňků odhaluje vnitřnosti hostitele a standard na něm postavený by je zmrazil.
- **Volitelné části.** Produkt zobrazuje okna hostitele, která uvede, a nic jiného. Část, kterou přidá pozdější hostitel, je v existujících produktech vypnutá, takže aktualizace hostitele jim nikdy nepřidá nabídku.
- **Žádný sdílený stav.** Produkt má vlastní složku nastavení, vlastní identitu jediné instance, vlastní dočasnou složku a vlastní identifikátor balíčku macOS. Nikdy nečte ani nezapisuje nastavení OpenDevelopu, takže oba mohou běžet vedle sebe.

## Co je produkt {#what-a-product-is}

Produkt je složka se souborem `product.json` v kořeni aplikace. Hostitel ho přečte jako první, ještě před úvodní obrazovkou. Bez něj je hostitelem OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` je název v obráceném zápisu DNS. Odvozuje se z něj složka nastavení, identita jediné instance a identifikátor balíčku, takže se nikdy nemění.
- `name`, `version`, `publisher` a `icon` se používají v záhlaví okna, v nabídce macOS, v oknech se zprávami a v okně O aplikaci. Náhradní název neexistuje: produkt bez názvu se nesestaví.
- `extensions` uvádí přesně ta rozšíření, která se načtou. Vše ostatní ve složce se ignoruje.
- `workspace` je největší pracovní prostor, který může produkt otevřít: `none`, `folder` nebo `solution`. Hostitel zatím `solution` nepřijímá.
- `updates` je volitelné. Bez něj produkt nikdy nehledá aktualizace a nikdy nepoužívá kanál OpenDevelopu.

## Části {#parts}

Část je pojmenovaný díl vlastních oken hostitele. Produkt jmenuje části, nikdy cesty v nabídkách ani názvy tříd, takže hostitel může své nabídky a panely volně přesouvat. První verze má tyto:

| Část | Co přidává |
|---|---|
| (vždy) | Okno, stavový řádek a nabídky Soubor > Konec, Zobrazení, Okno a Nápověda > O aplikaci |
| `options` | Nástroje > Možnosti |
| `themes` | Volbu motivu. Bez ní se produkt řídí systémem |
| `terminal` | Panel Terminál |
| `output` | Panel Výstup |
| `editor` | Textové dokumenty a nabídky Úpravy, Formát a Hledat |
| `folders` | Otevřít složku, Zobrazení složky a Důvěryhodnost pracovního prostoru. Vyžaduje `editor` |
| `decompiler` | Prohlížeč sestavení a dekompilátor doplňku ILSpy s vlastními položkami nabídky ILSpy. Vyžaduje `editor` |

Standard jmenuje i `properties`, `errors`, `projects` a `debugger`, ale hostitel je zatím neimplementuje. Název, který hostitel nezná, zastaví spuštění se zprávou.

Nabídka bez položek se nezobrazuje. Nabídka, do které přidává položky některé uvedené rozšíření, se zobrazuje, i když jde o nabídku hostitele, kterou by produkt jinak neměl, například Analýza v OpenProbe.

## Co hostitel načítá {#what-the-host-loads}

Hostitel načítá jen doplňky stojící za uvedenými částmi a uvedená rozšíření. Tři doplňky, které patří k samotnému hostiteli, se filtrují podle částí. Co přidá rozšíření, je jeho věc.

Rozšíření může záviset na doplňku, který patří k části, již produkt vynechává. Profiler například závisí na doplňku testování jednotek kvůli svému příkazu **Profile Selected Tests**. Hostitel pak rozšíření načte bez tohoto doplňku a odkazy na něj vynechá. Říká se tomu prominutá závislost. Příkazy, které chybějící část potřebují, je nutné skrýt.

## Dotaz na část {#asking-for-a-part}

Rozšíření, které používá chybějící část, dostane `ExtensibilityUnavailableException`, která tuto část jmenuje. Nikdy se tiše nic nestane. Chcete-li skrýt příkaz v produktu, kterému některá část chybí, použijte aktivační omezení:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

To čte hodnotu kontextu `Shell.AbsentParts`, která uvádí části, jež produkt vynechává. V IDE jsou všechny části, takže se příkaz zobrazuje jako dříve. `ShellPart` je vlastní rozhraní API OpenDevelopu bez protějšku v modelu rozšiřitelnosti Visual Studia, takže je experimentální a nese diagnostiku `ODEXT003`.

## Proč jsou velké {#why-they-are-big}

Dosud sestavený produkt má rozbalený 180 až 200 MB a sbalený asi 50 MB. Přibližně 24 MB z toho je modul runtime .NET, který produkt nese. Samotný OpenDevelop má 922 MB.

| Aplikace | Části | Rozbalená | Sbalená |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` a Profiler | 180 MB | 48 MB |

Jde o sestavení pro macOS s čipem Apple z ladicího (Debug) sestavení hostitele. Většina úspory pochází z toho, co se nikdy nenačte: .NET načte sestavení až tehdy, když se kompiluje metoda, která ho používá, takže hostitel bez projektů nepotřebuje Roslyn, MSBuild ani NuGet, dokud se jich nedotkne žádná cesta při spuštění. Uvnitř sestavení se nic neořezává. Hostitel hledá typy podle názvu z manifestů a XAML, takže IL linker ani Native AOT použít nelze.

## Co není hotovo {#what-is-not-done}

- Windows a Linux. Balicí skript je pro ně napsán, ale nebyl tam spuštěn.
- Sada SDK pro produkty: typ projektu s kontrolami sestavení, F5, balením a kontrolou shody. Dnes se produkt balí skriptem z repozitáře OpenDevelopu.
- Části, které jsou ve standardu jen pojmenované.
- Žádné vydání produkt nesestavuje a schéma není zmrazené. Bude po tom, co na něm bude postaven druhý, odlišný produkt.

## Viz také {#see-also}

- [Jak rozšíření fungují](concepts.md)
- [Samostatné nástroje](../tools/README.md): co tyto tři produkty dělají.
- Poznámka k návrhu [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) v repozitáři OpenDevelopu, která je závazným textem.
