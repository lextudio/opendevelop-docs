<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Verziók kezelése Gittel

Nézze meg, mit módosított, készítsen belőle commitot, és találja meg újra az előzményekben.

Ez az IDE **Verziók kezelése Gittel** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. Tárház megnyitása {#open}

Nyisson meg egy megoldást, amelynek mappája Git-tárház. Új megoldásnál előbb futtassa ezeket a parancsokat a „Terminál” panelen:

```bash
git init
dotnet new gitignore
```

## 2. Fájl módosítása {#change}

Módosítson néhány sort a szerkesztőben, és mentse a fájlt. A margó mutatja, mely sorok újak vagy módosultak.

## 3. A módosítások megtekintése {#changes}

A „Git-módosítások” panel felsorolja a módosított fájlokat. Kattintson duplán egy fájlra, hogy összehasonlítsa a legutóbbi committal.

Gomb az IDE-ben: **Git-módosítások megjelenítése**

## 4. Commit készítése {#commit}

A „Git-módosítások” panelen a plusz gombbal készítse elő az összetartozó fájlokat. Írja le röviden, mit végzett, és válassza a „Commit” gombot. Ezután jelölje késznek ezt a lépést.

## 5. Az előzmények megtekintése {#history}

A Git Workbench minden commitot és ágat megjelenít. Jelöljön ki egy commitot, hogy lássa, mit módosított.

Gomb az IDE-ben: **A Git Workbench megnyitása**

## 6. Munka egy ágon {#branch}

Egy ágon a fő verzió érintése nélkül próbálhat ki valamit. A Git Workbenchben kattintson jobb gombbal a legújabb commitra, és hozzon létre egy ágat. Másik ághoz a nevére duplán kattintva térhet vissza. Ezután jelölje késznek ezt a lépést.

## További információ {#read-more}

- [Git](../../../manual/git.md)
