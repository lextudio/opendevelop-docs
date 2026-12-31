# Cum funcționează extensiile

Cinci idei explică cea mai mare parte a API-ului.

## 1. Contribuțiile se declară, nu se înregistrează {#1-contributions-are-declared-not-registered}

O extensie constă din clase și proprietăți statice marcate cu `[Contribution]`: comenzi, ferestre de instrumente, setări și așa mai departe. Exact o clasă derivă din `Extension` și descrie extensia în ansamblu:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Primul argument este identitatea extensiei. Păstrați-o aceeași în fiecare versiune, deoarece OpenDevelop o folosește pentru a recunoaște actualizările.

Compilarea citește configurațiile și le scrie în manifestul `.addin`. OpenDevelop poate astfel să vă arate elementele de meniu fără să vă încarce codul. Aceasta are o consecință: o configurație este evaluată la compilare, așa că nu trebuie să depindă de nimic cunoscut numai la rulare.

## 2. O extensie rulează în propriul proces {#2-an-extension-runs-in-its-own-process}

Implicit, OpenDevelop pornește extensia într-un proces separat, când una dintre contribuțiile ei este folosită pentru prima dată. Dacă extensia se blochează, IDE-ul continuă să ruleze.

Setați `RequiresInProcessHosting = true` în `ExtensionConfiguration` numai dacă aveți nevoie de ceva care funcționează doar în procesul IDE-ului, cum ar fi un tip de proiect sau o vizualizare de designer. Renunțați astfel la acea protecție.

API-ul este același în ambele cazuri.

## 3. Totul este asincron {#3-everything-is-asynchronous}

Fiecare apel către IDE returnează un `Task` și primește un `CancellationToken` ca ultim parametru. Codul dumneavoastră rulează pe un fir de execuție din fundal și niciodată pe firul de execuție al interfeței IDE-ului.

- Transmiteți mai departe token-ul primit.
- Nu blocați cu `.Result` sau `.Wait()`.

## 4. Primiți instantanee și modificați lucrurile în loturi {#4-you-get-snapshots-and-you-change-things-in-batches}

API-ul nu vă dă niciodată un obiect viu al IDE-ului. Citiți un *instantaneu*, o copie neschimbătoare a unui document sau a unui proiect la un moment dat. Pentru a modifica ceva, trimiteți un *lot* care se referă la instantaneu:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Dacă utilizatorul a tastat ceva după ce ați luat instantaneul, lotul eșuează în întregime și nu modifică nimic. Verificați `response.Succeeded`, luați un instantaneu nou și încercați din nou, dacă are sens.

## 5. Constrângerile sunt date {#5-constraints-are-data}

`EnabledWhen` și `VisibleWhen` decid când este disponibilă o comandă. Sunt descrieri pe care IDE-ul le evaluează singur, nu cod al dumneavoastră, așa că extensia nu trebuie să fie încărcată:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Combinați constrângerile cu `&`, `|` și `!`. `ClientContextKey` listează valorile pe care le puteți testa.

## Zonele API-ului {#the-areas-of-the-api}

În interiorul unei contribuții, `Extensibility` duce la aceste zone:

| Zonă | La ce se folosește |
|---|---|
| `Shell()` | Solicitări, casete de dialog, selectoare de fișiere, progres, clipboard, ferestre de instrumente |
| `Documents()` | Deschiderea, salvarea și închiderea fișierelor și evenimentele de document |
| `Editor()` | Textul, selecția și opțiunile editorelor deschise și editările |
| `Workspaces()` | [Soluția și proiectele ei](projects.md) |
| `Views()` | Canalele panoului Ieșire |
| `Languages()` | Diagnostice și servere de limbaj |
| `Settings()` | Citirea și scrierea setărilor |
| `Configuration()` | Date pe care extensia le stochează pentru sine |

## Propriile servicii {#your-own-services}

Suprascrieți `InitializeServices` în clasa `Extension` pentru a înregistra servicii. Contribuțiile le primesc prin constructorii lor:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versiuni {#versions}

API-ul are propria versiune, *versiunea contractului*, care este independentă de versiunea OpenDevelop. O versiune minoră nouă doar adaugă la API. O versiune majoră nouă poate elimina sau modifica părți din el. O extensie rulează pe orice OpenDevelop cu aceeași versiune majoră și cu cel puțin versiunea minoră cu care a fost compilată. Altfel, OpenDevelop o dezactivează și îi spune utilizatorului de ce. Așadar, compilați pentru cel mai vechi OpenDevelop pe care doriți să îl acceptați.

Această promisiune nu acoperă:

- [API-ul experimental](#experimental-api) de mai jos
- clasele proprii ale IDE-ului, cum ar fi cea pe care o numește un `HostContribution`. Ele sunt pentru extensiile cu `RequiresInProcessHosting` și se pot schimba în orice versiune OpenDevelop.
- numele pe care le scrieți ca text: căile din `CommandPlacement.AtPath` și resursele de imagine precum `Icons.16x16.FindIcon`. Folosiți `CommandPlacement.KnownPlacements` și `ImageMoniker.KnownValues` acolo unde puteți.

### API experimental {#experimental-api}

Unele tipuri și unii membri nu au nicio promisiune de compatibilitate. Compilatorul raportează o eroare când le folosiți, iar [referința API](../../extensibility/reference/README.md) le listează cu marcajul **Experimental**:

| Eroare | Ce marchează |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, care adaugă designere vizuale. Numai designerele proprii ale OpenDevelop îl folosesc, deoarece forma lui încă se schimbă. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` și alți câțiva membri, pe care IDE-ul îi implementează și îi apelează el însuși. Extensiile nu au nevoie de ei. |
| `ODEXT003` | API propriu al OpenDevelop, pentru care VisualStudio.Extensibility nu are nimic similar. Forma lui nu este încă stabilită. |

Ele se pot schimba sau pot dispărea în orice versiune, inclusiv în cele minore. Dacă doriți să distribuiți un designer, vă rugăm să [deschideți o problemă (issue)](https://github.com/lextudio/OpenDevelop/issues) și să ne spuneți de ce aveți nevoie.
