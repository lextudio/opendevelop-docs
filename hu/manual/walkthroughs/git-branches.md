<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Ágak egyesítése a Gitben

Dolgozzon két ágon, egyesítse őket, és oldjon fel egy ütközést.

Ez az IDE **Ágak egyesítése a Gitben** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Tárház megnyitása gyakorláshoz {#open}

Nyisson meg egy megoldást egy olyan Git-tárházban, amelyben kísérletezhet, és amelyben mindenről van commit. A „Verziók kezelése Gittel” útmutató bemutatja, hogyan hozhat létre egyet.

## 2. Ág létrehozása {#branch}

Kattintson a jobb gombbal a legújabb commitra, válassza az „Ág létrehozása” parancsot, és adja az ágnak az idea nevet. Az OpenDevelop a grafikonon mutatja, melyik ágon van.

Gomb az IDE-ben: **A Git Workbench megnyitása**

## 3. Commit az ágon {#first}

Győződjön meg róla, hogy az idea az aktuális ág: ha nem az, kattintson duplán a nevére a grafikonon. Módosítsa egy fájl egyik sorát, mentse a fájlt, és készítsen commitot a „Git-módosítások” panelen.

Ezután jelölje késznek ezt a lépést.

## 4. Ugyanannak a sornak a módosítása a fő ágon {#second}

Kattintson duplán a fő ág nevére a grafikonon. A fájlban újra a régi szöveg van. Módosítsa ugyanazt a sort másképp, mentse, és készítsen commitot.

Ezután jelölje késznek ezt a lépést.

## 5. Egyesítés {#merge}

Kattintson a jobb gombbal az idea ágra a grafikonon, és válassza az „Egyesítés az aktuális ágba” parancsot. Mindkét ág ugyanazt a sort módosította, ezért a Git nem tud dönteni, és a „Git-módosítások” panel ütközést mutat. A „Megszakítás” visszavinné a korábbi állapotba.

Ezután jelölje késznek ezt a lépést.

## 6. Az ütközés feloldása {#resolve}

Kattintson duplán a fájlra a „Git-módosítások” panelen. Felül van a két változat, alul az eredmény. Válassza a „Bal”, a „Jobb” vagy a „Mindkettő” gombot, vagy írja meg a sort saját maga. Ezután válassza a „Megjelölés feloldottként”, majd a „Git-módosítások” panelen a „Folytatás” gombot.

Ezután jelölje késznek ezt a lépést.

## 7. Az eredmény megtekintése {#look}

A grafikon mutatja, hogyan találkozik a két ág. Az idea ágra már nincs szüksége: a nevére a jobb gombbal kattintva törölheti. A commitjai megmaradnak.

Gomb az IDE-ben: **A Git Workbench megnyitása**

## További információ {#read-more}

- [Git](../../../manual/git.md)
