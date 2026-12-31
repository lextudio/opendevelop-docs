# Bővíthetőség

Dokumentáció és minták az `OpenDevelop.Extensibility` API-hoz, amellyel [OpenDevelop](https://github.com/lextudio/OpenDevelop)-kiegészítők írhatók.

Az API mindenhol aszinkron, és alapértelmezés szerint a bővítmény a saját folyamatában fut, így nem okozhatja az IDE összeomlását vagy lefagyását. Felépítése a Microsoft VisualStudio.Extensibility modelljét követi, de külön API: a különbségeket az [Áttérés a Visual Studióról](from-visual-studio.md) című lap ismerteti.

Az API az OpenDevelop 6.0.0-tól érhető el. Ez a verzió elavulttá nyilvánítja a SharpDevelopból örökölt AddIn-fa API-t is (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` és mások). Ha ilyen kiegészítője van, olvassa el az [Áttérés az AddIn-fa API-járól](from-addin-tree.md) című lapot.

## Útmutatók {#guides}

### Oktatóanyag {#tutorial}

- [Első lépések](getting-started.md): hozza létre, futtassa és vizsgálja hibakereséssel az első bővítményét.

### Gyakorlati útmutatók {#how-to-guides}

- [Parancsok](commands.md): menük, eszköztárak, billentyűparancsok és környezet.
- [A megoldás és a projektjei](projects.md): a megoldás olvasása és módosítása, összeállítás és futtatás.
- [Szerkesztő és dokumentumok](editor.md): szöveg olvasása és módosítása.
- [Eszközablakok és párbeszédpanelek](tool-windows.md): saját felhasználói felület megjelenítése.
- [Beállítások](settings.md): lehetőségek, amelyeket az OpenDevelop tárol és jelenít meg Ön helyett.
- [Csomagolás és közzététel](publishing.md): `.odaddin` csomag kiadása.
- [Áttérés az AddIn-fa API-járól](from-addin-tree.md): meglévő SharpDevelop- vagy OpenDevelop-kiegészítő átültetése.
- [Áttérés a Visual Studióról](from-visual-studio.md): nevek és különbségek.

### Magyarázat {#explanation}

- [A bővítmények működése](concepts.md): hozzájárulások, folyamatok, pillanatképek és megszorítások.

### Referencia {#reference}

Az [API-referencia](../../extensibility/reference/README.md) felsorol minden nyilvános típust. Lefed olyan területeket is, amelyekhez még nincs útmutató, például a nyelvi kiszolgálókat, a hibakeresési vizualizálókat, a szerkesztőmargókat, a kódlencséket, az egyéni szerkesztőket és a projektlekérdezéseket.

## Minták {#samples}

| Minta | Mit mutat be |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Parancs az Eszközök menüben, kérdés és beállítás |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Az aktív dokumentum szerkesztése, billentyűparancs és engedélyező megszorítás |
| [WordCount](../../extensibility/samples/WordCount) | Eszközablak adatkörnyezettel és gombbal |

Állítsa össze őket egy telepített OpenDevelop ellenében a .NET 11 SDK-val:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Ha az OpenDevelop nem az alapértelmezett helyen van, előbb állítsa az `OPENDEVELOP_APP_PATH` változót a végrehajtható fájljára.
