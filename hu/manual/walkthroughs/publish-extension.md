<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Kiegészítő közzététele

Csomagolja be a kiegészítőjét, tesztelje a csomagot, és tegye lehetővé, hogy mások a GitHubról telepítsék.

Ez az IDE **Kiegészítő közzététele** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. A kiegészítő megnyitása {#open}

Nyissa meg egy működő kiegészítő megoldását. Az „Írjon egyszerű kiegészítőt” útmutató bemutatja, hogyan írhat egyet.

## 2. Csomagolás {#pack}

Kattintson a jobb gombbal a projektre, válassza a „Megnyitás a Terminálban” parancsot, és írja be ezt a parancsot:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

A bin/odaddin mappában most van egy fájl a projekt nevével és .odaddin végződéssel.

Ezután jelölje késznek ezt a lépést.

## 3. A csomag tesztelése {#test}

Nyissa meg az Eszközök > Kiegészítőkezelő ablakot, válassza a „Telepítés archívumból” parancsot, és jelölje ki a fájlt. Indítsa újra az OpenDevelopot, és próbálja ki a kiegészítőt úgy, ahogy a felhasználói fogják.

Ezután jelölje késznek ezt a lépést.

## 4. Közzététel a GitHubon {#release}

Tegye a kódot egy nyilvános GitHub-tárházba. Hozzon létre ott egy kiadást v1.0.0 címkével, és csatolja a fájlt a webhelyen vagy a GitHub CLI segítségével:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

A címkének egyeznie kell a csomag verziójával.

Ezután jelölje késznek ezt a lépést.

## 5. Mondja el másoknak, hogyan telepíthetik {#users}

A felhasználók owner/name alakban írják be a tárházát itt: Eszközök > Beállítások > Kiegészítők > Megbízható tárházak. A Kiegészítőkezelő ezután felkínálja a kiegészítőjét és a frissítéseit. A kiegészítő a felhasználója minden jogával rendelkezik, ezért írja meg, kicsoda Ön.

Ezután jelölje késznek ezt a lépést.

## 6. További tanulás {#more}

Az útmutató felsorolja a verziókra vonatkozó szabályokat és a közzététel más módjait.

[Útmutató megnyitása](../../../extensibility/publishing.md)

## További információ {#read-more}

- [AddIns](../../../manual/addins.md)
