# Extensibilitate

Documentație și exemple pentru `OpenDevelop.Extensibility`, API-ul pentru scrierea de suplimente pentru [OpenDevelop](https://github.com/lextudio/OpenDevelop).

API-ul este asincron în întregime, iar implicit o extensie rulează în propriul proces, așa că nu poate bloca sau îngheța IDE-ul. Designul său urmează modelul VisualStudio.Extensibility de la Microsoft, dar este un API separat: [Dacă veniți de la Visual Studio](from-visual-studio.md) explică diferențele.

API-ul este disponibil începând cu OpenDevelop 6.0.0. Această versiune depreciază și API-ul arborelui AddIn moștenit de la SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` și altele). Dacă aveți un astfel de supliment, citiți [Trecerea de la API-ul arborelui AddIn](from-addin-tree.md).

## Ghiduri {#guides}

### Tutorial {#tutorial}

- [Primii pași](getting-started.md): creați, rulați și depanați prima dumneavoastră extensie.

### Ghiduri practice {#how-to-guides}

- [Comenzi](commands.md): meniuri, bare de instrumente, comenzi rapide și context.
- [Soluția și proiectele ei](projects.md): citiți și modificați soluția, compilați și rulați.
- [Editorul și documentele](editor.md): citiți și modificați text.
- [Ferestre de instrumente și casete de dialog](tool-windows.md): afișați propria interfață.
- [Setări](settings.md): opțiuni pe care OpenDevelop le stochează și le arată pentru dumneavoastră.
- [Împachetare și publicare](publishing.md): lansați un pachet `.odaddin`.
- [Trecerea de la API-ul arborelui AddIn](from-addin-tree.md): portați un supliment SharpDevelop sau OpenDevelop existent.
- [Dacă veniți de la Visual Studio](from-visual-studio.md): nume și diferențe.

### Explicații {#explanation}

- [Cum funcționează extensiile](concepts.md): contribuții, procese, instantanee și constrângeri.

### Referință {#reference}

[Referința API](../../extensibility/reference/README.md) listează fiecare tip public. Acoperă și zone care nu au încă un ghid, cum ar fi serverele de limbaj, vizualizatoarele pentru depanator, marginile editorului, CodeLens, editoarele personalizate și interogările de proiect.

## Exemple {#samples}

| Exemplu | Arată |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | O comandă în meniul Instrumente, o solicitare și o setare |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Editarea documentului activ, o comandă rapidă și o constrângere de activare |
| [WordCount](../../extensibility/samples/WordCount) | O fereastră de instrumente cu un context de date și un buton |

Compilați-le față de un OpenDevelop instalat, cu SDK-ul .NET 11:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Dacă OpenDevelop nu se află în locația implicită, setați mai întâi `OPENDEVELOP_APP_PATH` la executabilul său.
