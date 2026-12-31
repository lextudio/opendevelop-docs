<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Írjon egyszerű kiegészítőt

Adjon saját parancsot az OpenDevelop Eszközök menüjéhez.

Ez az IDE **Írjon egyszerű kiegészítőt** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Hozza létre a kiegészítőprojektet {#create}

Válassza az „OpenDevelop Extension” sablont, adjon meg egy nevet, és hozza létre a megoldást.

Gomb az IDE-ben: **Új megoldás**

## 2. Nézze meg a parancsot {#look}

Nyissa meg a HelloCommand.cs fájlt a „Projektek” panelről. A \[Contribution\] jelzi az összeállításnak, hogy az osztály hozzáad valamit az IDE-hez. A CommandConfiguration tartalmazza a parancs nevét és menüjét. Az ExecuteCommandAsync akkor fut, amikor a felhasználó kiválasztja.

## 3. Módosítsa az üzenetet {#change}

Az ExecuteCommandAsync metódusban cserélje le a "Hello from" szöveget egy sajátra.

## 4. Próbálja ki a kiegészítőt {#run}

Indítsa el a kiegészítőt (F5). Elindul egy második OpenDevelop a kiegészítőjével és saját beállításokkal. Válassza ki a parancsát annak Eszközök menüjében.

Gomb az IDE-ben: **Hibakeresés indítása**

## 5. Végezzen hibakeresést a kiegészítőben {#breakpoint}

Kattintson a margóra a "string document" kezdetű sortól balra, hogy töréspontot állítson be, majd válassza ki újra a parancsát a második OpenDevelopban. Az első megmutatja, hol állt meg.

## 6. Hogyan tovább {#more}

Az útmutató bemutatja, hogyan adhat hozzá eszközablakokat, beállításokat, szerkesztőfunkciókat és többnyelvű szövegeket, és hogyan teheti közzé a kiegészítőt.

[Útmutató megnyitása](../../extensibility/getting-started.md)
