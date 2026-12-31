# Keystone Shell: produse construite pe gazda OpenDevelop {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell este un experiment care reduce OpenDevelop la produse de sine stătătoare. Un produs este fereastra OpenDevelop și încărcătorul de suplimente, cu nume și pictogramă proprii, numai cu părțile IDE-ului de care are nevoie și cu una sau mai multe extensii. Visual Studio a avut aceeași idee în shell-ul său izolat. „Keystone Shell” este un nume de cod, ca și Keystone.

Această pagină explică cum funcționează și de ce. Nu spune cum se construiește un produs, deoarece nu există încă un SDK pentru aceasta.

::: warning Stadiu
Standardul este o ciornă și este experimental pe durata versiunilor 6.x. Există trei produse ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) și [OpenProbe](../tools/openprobe.md)), iar eu le-am construit și încercat numai local, pe macOS cu Apple silicon. Nimic nu se poate descărca, iar Windows și Linux nu au fost încercate.
:::

## Ideea {#the-idea}

O parte din ceea ce face OpenDevelop este utilă și fără un IDE în jur: gestionarea containerelor, citirea unei biblioteci compilate, profilarea unui program. În loc de a scrie câte o a doua aplicație pentru fiecare, extensia care face treaba este aceeași pe care o încarcă IDE-ul. Produsul adaugă doar un nume, o pictogramă și o listă.

De aici decurg patru reguli:

- **O extensie, două case.** Un produs nu conține cod de funcționalități. Funcțiile lui se află în extensii care se încarcă și în IDE, neschimbate, iar o extensie nu întreabă niciodată în ce produs rulează. Întreabă dacă există o anumită capabilitate.
- **Numai Keystone.** Extensiile dintr-un produs folosesc numai [API-ul Keystone](concepts.md). Vechiul sistem de suplimente expune elementele interne ale gazdei, iar un standard construit pe el le-ar îngheța.
- **Părți opționale.** Un produs arată ferestrele gazdei pe care le listează și nimic altceva. O parte pe care o gazdă ulterioară o adaugă este dezactivată în produsele existente, așa că actualizarea gazdei nu le adaugă niciodată un meniu.
- **Fără stare partajată.** Un produs are propriul folder de setări, propria identitate de instanță unică, propriul folder temporar și propriul identificator de pachet macOS. Nu citește și nu scrie niciodată setările OpenDevelop, așa că ambele pot rula alături.

## Ce este un produs {#what-a-product-is}

Un produs este un folder cu un fișier `product.json` în rădăcina aplicației. Gazda îl citește înaintea oricărui alt lucru, inclusiv a ecranului de pornire. Fără el, gazda este OpenDevelop.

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

- `id` este un nume DNS inversat. Folderul de setări, identitatea de instanță unică și identificatorul de pachet derivă din el, așa că nu se schimbă niciodată.
- `name`, `version`, `publisher` și `icon` sunt folosite în bara de titlu, în meniul macOS, în casetele de mesaje și în fereastra Despre. Nu există un nume de rezervă: un produs fără nume nu se compilează.
- `extensions` listează exact extensiile care se încarcă. Orice altceva din folder este ignorat.
- `workspace` este cel mai mare spațiu de lucru pe care îl poate deschide produsul: `none`, `folder` sau `solution`. Gazda nu acceptă încă `solution`.
- `updates` este opțional. Fără el, produsul nu verifică niciodată actualizările și nu folosește niciodată fluxul OpenDevelop.

## Părți {#parts}

O parte este o bucată cu nume din ferestrele proprii ale gazdei. Un produs numește părți, niciodată căi de meniu sau nume de clase, așa că gazda își poate muta liber meniurile și panourile. Prima versiune are următoarele:

| Parte | Ce adaugă |
|---|---|
| (întotdeauna) | Fereastra, bara de stare și meniurile Fișier > Ieșire, Vizualizare, Ferestre și Ajutor > Despre |
| `options` | Instrumente > Opțiuni |
| `themes` | Alegerea temei. Fără ea, produsul urmează sistemul |
| `terminal` | Panoul Terminal |
| `output` | Panoul Ieșire |
| `editor` | Documente text și meniurile Editare, Format și Căutare |
| `folders` | Deschide folderul, Vizualizare folder și Încredere în spațiul de lucru. Are nevoie de `editor` |
| `decompiler` | Browserul de ansambluri și decompilatorul din suplimentul ILSpy, cu elementele de meniu proprii ale ILSpy. Are nevoie de `editor` |

`properties`, `errors`, `projects` și `debugger` sunt și ele numite în standard, dar gazda nu le implementează încă. Un nume pe care gazda nu îl cunoaște oprește pornirea cu un mesaj.

Un meniu fără elemente nu este afișat. Un meniu la care o extensie listată adaugă elemente este afișat, chiar dacă este un meniu al gazdei pe care produsul nu l-ar avea altfel, cum ar fi Analiză în OpenProbe.

## Ce încarcă gazda {#what-the-host-loads}

Gazda încarcă numai suplimentele din spatele părților listate și extensiile listate. Cele trei suplimente care aparțin gazdei însăși sunt filtrate după parte. Ce adaugă o extensie este treaba ei.

O extensie poate depinde de un supliment care aparține unei părți pe care produsul o omite. Profiler-ul, de exemplu, depinde de suplimentul de testare unitară pentru comanda sa **Profile Selected Tests**. Gazda încarcă atunci extensia fără acel supliment și omite referințele la el. Aceasta se numește dependență la care s-a renunțat. Comenzile care au nevoie de partea lipsă trebuie ascunse.

## Solicitarea unei părți {#asking-for-a-part}

O extensie care folosește o parte absentă primește o excepție `ExtensibilityUnavailableException` care numește partea. Nu se întâmplă niciodată să nu primească nimic, în tăcere. Pentru a ascunde o comandă într-un produs căruia îi lipsește o parte, folosiți constrângerea de activare:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Aceasta citește valoarea de context `Shell.AbsentParts`, care listează părțile pe care un produs le omite. În IDE există fiecare parte, așa că comanda apare ca înainte. `ShellPart` este API propriu al OpenDevelop, fără echivalent în modelul de extensibilitate al Visual Studio, așa că este experimental și poartă diagnosticul `ODEXT003`.

## De ce sunt mari {#why-they-are-big}

Un produs construit până acum are între 180 și 200 MB despachetat și aproximativ 50 MB împachetat. Aproximativ 24 MB din aceștia sunt runtime-ul .NET pe care produsul îl include. OpenDevelop însuși are 922 MB.

| Aplicație | Părți | Despachetat | Împachetat |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` și Profiler-ul | 180 MB | 48 MB |

Acestea sunt compilări pentru macOS Apple silicon dintr-o compilare Debug a gazdei. Cea mai mare parte a economiei vine din ceea ce nu se încarcă niciodată: .NET încarcă un ansamblu numai atunci când se compilează o metodă care îl folosește, așa că o gazdă fără proiecte nu are nevoie de Roslyn, MSBuild sau NuGet, atât timp cât nicio cale de pornire nu le atinge. Nimic din interiorul unui ansamblu nu este tăiat. Gazda găsește tipurile după nume, din manifeste și XAML, așa că IL linker și Native AOT nu se aplică.

## Ce nu este făcut {#what-is-not-done}

- Windows și Linux. Scriptul de împachetare este scris pentru ele și nu a fost rulat acolo.
- Un SDK pentru produse: un tip de proiect cu verificări la compilare, F5, împachetare și o verificare de conformitate. Astăzi un produs este împachetat cu un script din depozitul OpenDevelop.
- Părțile care sunt doar numite în standard.
- Nicio lansare nu construiește un produs, iar schema nu este înghețată. Va fi după ce se va construi pe ea un al doilea produs, diferit.

## Vedeți și {#see-also}

- [Cum funcționează extensiile](concepts.md)
- [Instrumente de sine stătătoare](../tools/README.md): ce fac cele trei produse.
- Nota de design [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) din depozitul OpenDevelop, care este textul de referință.
