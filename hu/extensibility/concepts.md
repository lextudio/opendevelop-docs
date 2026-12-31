# A bővítmények működése

Öt alapelv megmagyarázza az API nagy részét.

## 1. A hozzájárulásokat deklarálni kell, nem regisztrálni {#1-contributions-are-declared-not-registered}

Egy bővítmény `[Contribution]` attribútummal megjelölt osztályokból és statikus tulajdonságokból áll: parancsokból, eszközablakokból, beállításokból és így tovább. Pontosan egy osztály származik az `Extension` osztályból, és az írja le a bővítmény egészét:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Az első argumentum a bővítmény azonosítója. Minden verzióban tartsa meg ugyanazt, mert az OpenDevelop ebből ismeri fel a frissítéseket.

Az összeállítás beolvassa a konfigurációkat, és beírja őket az `.addin` jegyzékfájlba. Az OpenDevelop ezért a kód betöltése nélkül is meg tudja jeleníteni a menüelemeit. Ennek egy következménye van: a konfiguráció összeállításkor értékelődik ki, ezért nem függhet semmitől, ami csak futásidőben ismert.

## 2. A bővítmény a saját folyamatában fut {#2-an-extension-runs-in-its-own-process}

Alapértelmezés szerint az OpenDevelop külön folyamatban indítja el a bővítményt, amikor először használják valamelyik hozzájárulását. Ha a bővítmény összeomlik, az IDE tovább fut.

Csak akkor állítsa be a `RequiresInProcessHosting = true` értéket az `ExtensionConfiguration` példányban, ha olyasmire van szüksége, ami kizárólag az IDE folyamatában működik, például egy projekttípusra vagy egy tervezőnézetre. Ezzel lemond erről a védelemről.

Az API mindkét esetben ugyanaz.

## 3. Minden aszinkron {#3-everything-is-asynchronous}

Az IDE minden hívása `Task` értéket ad vissza, és utolsó paraméterként egy `CancellationToken` objektumot vár. Az Ön kódja háttérszálon fut, sosem az IDE felhasználói felületének szálán.

- Adja tovább a kapott tokent.
- Ne blokkoljon a `.Result` vagy a `.Wait()` használatával.

## 4. Pillanatképeket kap, és kötegekben módosít {#4-you-get-snapshots-and-you-change-things-in-batches}

Az API sosem adja át az IDE élő objektumát. Egy *pillanatképet* olvas, vagyis egy dokumentum vagy projekt egy adott pillanatban rögzített, nem változó másolatát. Ha módosítani szeretne valamit, egy a pillanatképre hivatkozó *köteget* küld:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Ha a felhasználó a pillanatkép elkészítése után begépelt valamit, a köteg egészében meghiúsul, és semmit sem módosít. Ellenőrizze a `response.Succeeded` értéket, készítsen új pillanatképet, és próbálkozzon újra, ha ennek van értelme.

## 5. A megszorítások adatok {#5-constraints-are-data}

Az `EnabledWhen` és a `VisibleWhen` dönti el, mikor érhető el egy parancs. Ezek leírások, amelyeket az IDE maga értékel ki, nem az Ön kódja, ezért a bővítményt nem kell hozzá betölteni:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

A megszorításokat az `&`, a `|` és a `!` operátorral kombinálhatja. A vizsgálható értékeket a `ClientContextKey` sorolja fel.

## Az API területei {#the-areas-of-the-api}

Egy hozzájáruláson belül az `Extensibility` a következő területekhez vezet:

| Terület | Mire használható |
|---|---|
| `Shell()` | Kérdések, párbeszédpanelek, fájlválasztók, előrehaladás, a vágólap, eszközablakok |
| `Documents()` | Fájlok megnyitása, mentése és bezárása, valamint dokumentumesemények |
| `Editor()` | A megnyitott szerkesztők szövege, kijelölése és beállításai, valamint módosítások |
| `Workspaces()` | [A megoldás és a projektjei](projects.md) |
| `Views()` | A Kimenet panel csatornái |
| `Languages()` | Diagnosztikák és nyelvi kiszolgálók |
| `Settings()` | Beállítások olvasása és írása |
| `Configuration()` | A bővítmény által saját maga számára tárolt adatok |

## Saját szolgáltatások {#your-own-services}

Az `Extension` osztályban írja felül az `InitializeServices` metódust a szolgáltatások regisztrálásához. A hozzájárulások a konstruktorukon keresztül kapják meg őket:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Verziók {#versions}

Az API-nak saját verziója van, a *szerződésverzió*, amely független az OpenDevelop verziójától. Egy új alverzió csak bővíti az API-t. Egy új főverzió eltávolíthatja vagy módosíthatja egyes részeit. Egy bővítmény minden olyan OpenDevelopon fut, amelynek azonos a főverziója, az alverziója pedig legalább akkora, mint amellyel a bővítményt összeállították. Ellenkező esetben az OpenDevelop letiltja, és megmondja a felhasználónak, miért. Ezért a legrégebbi támogatni kívánt OpenDevelopra állítsa össze.

Ez az ígéret nem vonatkozik a következőkre:

- az alábbi [kísérleti API](#experimental-api)
- az IDE saját osztályai, például az, amelyet egy `HostContribution` megnevez. Ezek a `RequiresInProcessHosting` beállítású bővítményeknek szólnak, és minden OpenDevelop-verzióban változhatnak.
- szövegként beírt nevek: a `CommandPlacement.AtPath` útvonalai, valamint a képerőforrások, például az `Icons.16x16.FindIcon`. Ahol csak lehet, használja a `CommandPlacement.KnownPlacements` és az `ImageMoniker.KnownValues` értékeit.

### Kísérleti API {#experimental-api}

Egyes típusokra és tagokra nem vonatkozik kompatibilitási ígéret. Használatukkor a fordító hibát jelez, az [API-referencia](../../extensibility/reference/README.md) pedig **Kísérleti** jelöléssel sorolja fel őket:

| Hiba | Mit jelöl |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, amely vizuális tervezőket ad hozzá. Csak az OpenDevelop saját tervezői használják, mert az alakja még változik. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` és néhány további tag, amelyeket maga az IDE valósít meg és hív meg. A bővítményeknek nincs szükségük rájuk. |
| `ODEXT003` | Az OpenDevelop saját API-ja, amelyhez a VisualStudio.Extensibility nem kínál hasonlót. Az alakja még nem végleges. |

Ezek bármelyik verzióban, az alverziókban is változhatnak vagy eltűnhetnek. Ha tervezőt szeretne kiadni, [nyisson egy hibajegyet](https://github.com/lextudio/OpenDevelop/issues), és írja meg, mire van szüksége.
