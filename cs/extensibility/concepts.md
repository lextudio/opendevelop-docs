# Jak rozšíření fungují

Většinu rozhraní API vysvětlí pět myšlenek.

## 1. Příspěvky se deklarují, neregistrují {#1-contributions-are-declared-not-registered}

Rozšíření se skládá ze tříd a statických vlastností označených `[Contribution]`: příkazů, oken nástrojů, nastavení a tak dále. Právě jedna třída je odvozena od `Extension` a popisuje rozšíření jako celek:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

První argument je identita rozšíření. V každé verzi ji zachovejte, protože podle ní OpenDevelop rozpoznává aktualizace.

Sestavení přečte konfigurace a zapíše je do manifestu `.addin`. OpenDevelop proto může zobrazit vaše položky nabídky, aniž by načítal váš kód. Má to jeden důsledek: konfigurace se vyhodnocuje při sestavení, takže nesmí záviset na ničem, co je známo až za běhu.

## 2. Rozšíření běží ve vlastním procesu {#2-an-extension-runs-in-its-own-process}

Ve výchozím nastavení OpenDevelop spustí vaše rozšíření v samostatném procesu, když se poprvé použije některý z jeho příspěvků. Pokud rozšíření spadne, IDE běží dál.

`RequiresInProcessHosting = true` v `ExtensionConfiguration` nastavte jen tehdy, když potřebujete něco, co funguje pouze v procesu IDE, například typ projektu nebo zobrazení návrháře. Tím se této ochrany vzdáte.

Rozhraní API je v obou případech stejné.

## 3. Všechno je asynchronní {#3-everything-is-asynchronous}

Každé volání do IDE vrací `Task` a jako poslední parametr přijímá `CancellationToken`. Váš kód běží ve vlákně na pozadí a nikdy ve vlákně uživatelského rozhraní IDE.

- Předávejte dál token, který jste dostali.
- Neblokujte pomocí `.Result` nebo `.Wait()`.

## 4. Dostáváte snímky a věci měníte po dávkách {#4-you-get-snapshots-and-you-change-things-in-batches}

Rozhraní API vám nikdy nedá živý objekt IDE. Čtete *snímek*, neměnnou kopii dokumentu nebo projektu v jednom okamžiku. Chcete-li něco změnit, pošlete *dávku*, která se na snímek odkazuje:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Pokud uživatel po pořízení snímku něco napsal, dávka jako celek selže a nic nezmění. Zkontrolujte `response.Succeeded`, pořiďte nový snímek a zkuste to znovu, pokud to dává smysl.

## 5. Omezení jsou data {#5-constraints-are-data}

`EnabledWhen` a `VisibleWhen` rozhodují, kdy je příkaz dostupný. Jsou to popisy, které IDE vyhodnocuje samo, ne váš kód, takže vaše rozšíření nemusí být načteno:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Omezení kombinujte pomocí `&`, `|` a `!`. `ClientContextKey` uvádí hodnoty, které můžete testovat.

## Oblasti rozhraní API {#the-areas-of-the-api}

Uvnitř příspěvku vede `Extensibility` k těmto oblastem:

| Oblast | K čemu slouží |
|---|---|
| `Shell()` | Výzvy, dialogová okna, výběr souborů, průběh, schránka, okna nástrojů |
| `Documents()` | Otevírání, ukládání a zavírání souborů a události dokumentů |
| `Editor()` | Text, výběr a možnosti otevřených editorů a úpravy |
| `Workspaces()` | [Řešení a jeho projekty](projects.md) |
| `Views()` | Kanály panelu Výstup |
| `Languages()` | Diagnostika a jazykové servery |
| `Settings()` | Čtení a zápis nastavení |
| `Configuration()` | Data, která si vaše rozšíření ukládá pro sebe |

## Vlastní služby {#your-own-services}

Chcete-li registrovat služby, přepište `InitializeServices` ve třídě `Extension`. Příspěvky je dostanou prostřednictvím svých konstruktorů:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Verze {#versions}

Rozhraní API má vlastní verzi, *verzi kontraktu*, která je nezávislá na verzi OpenDevelopu. Nová vedlejší verze do rozhraní API jen přidává. Nová hlavní verze může jeho části odebrat nebo změnit. Rozšíření běží v každém OpenDevelopu se stejnou hlavní verzí a alespoň s tou vedlejší verzí, se kterou bylo sestaveno. Jinak ho OpenDevelop zakáže a uživateli řekne proč. Sestavujte proto proti nejstaršímu OpenDevelopu, který chcete podporovat.

Tento slib se nevztahuje na:

- níže uvedené [experimentální rozhraní API](#experimental-api)
- vlastní třídy IDE, například tu, kterou uvádí `HostContribution`. Jsou pro rozšíření s `RequiresInProcessHosting` a mohou se změnit v každé verzi OpenDevelopu.
- názvy, které zapisujete jako text: cesty `CommandPlacement.AtPath` a obrazové prostředky, například `Icons.16x16.FindIcon`. Kde to jde, používejte `CommandPlacement.KnownPlacements` a `ImageMoniker.KnownValues`.

### Experimentální rozhraní API {#experimental-api}

Některé typy a členy nenesou žádný slib kompatibility. Když je použijete, kompilátor ohlásí chybu a [referenční dokumentace rozhraní API](../../extensibility/reference/README.md) je uvádí s označením **Experimental**:

| Chyba | Co označuje |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, které přidává vizuální návrháře. Používají ho jen vlastní návrháři OpenDevelopu, protože jeho podoba se stále mění. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` a několik dalších členů, které implementuje a volá samo IDE. Rozšíření je nepotřebují. |
| `ODEXT003` | Rozhraní API vlastní OpenDevelopu, pro které VisualStudio.Extensibility nemá nic podobného. Jeho podoba ještě není ustálená. |

Mohou se změnit nebo zmizet v každé verzi, i ve vedlejší. Pokud chcete dodávat návrháře, [založte prosím issue](https://github.com/lextudio/OpenDevelop/issues) a napište nám, co potřebujete.
