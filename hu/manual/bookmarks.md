# Könyvjelzők

A könyvjelző megjelöl egy sort, amelyhez vissza szeretne térni. A **Könyvjelzők** panel mindet felsorolja, és a gombjaival egyikről a másikra ugorhat.

Ezeket a lépéseket macOS-en, az OpenDevelop 5.9.8-ban próbáltuk ki [Az első OpenAvalon-program](../ui-framework/first-program.md) TipCalculator mintájával. Ahol a szöveg 6.0-t ír, ott a 6.0.0 egyik tesztverziójában újra kipróbáltam.

## Könyvjelző elhelyezése {#set-a-bookmark}

Vigye a kurzort egy sorra, és nyomja le a Ctrl+M billentyűkombinációt, vagy válassza a **Keresés > Könyvjelző elhelyezése/törlése** parancsot. A sorszámtól balra, a margón egy könyvjelzőikon jelenik meg. Ugyanazon a soron a Ctrl+M újbóli lenyomásával eltávolíthatja.

![Két könyvjelző a Tip.cs fájlban és a Könyvjelzők panel](../../manual/images/bookmarks.png)

A tesztben a `Tip.cs` 10. és 21. sorára helyeztünk könyvjelzőt a Ctrl+M billentyűkombinációval. A 10. soron megjelent az ikon, a **Könyvjelzők** panel pedig a `Tip.cs @line 10` és a `Tip.cs @line 21` bejegyzést sorolta fel.

## A Könyvjelzők panel {#the-bookmarks-pad}

A panel az Ablak menü **Eszközök** eleméből nyílik meg. Az eszköztárán öt gomb van, balról jobbra:

| Gomb | Mit tesz |
|---|---|
| Könyvjelző elhelyezése/törlése az aktuális sorban | Ugyanaz, mint a Ctrl+M. |
| Előző könyvjelzőre ugrás | A kurzort az előző könyvjelzőre viszi. |
| Következő könyvjelzőre ugrás | A kurzort a következő könyvjelzőre viszi. |
| Könyvjelző törlése | Eltávolítja a kijelölt könyvjelzőt. |
| Delete all bookmarks in all buffers (minden könyvjelző törlése minden pufferben) | Minden megnyitott fájlban eltávolítja az összes könyvjelzőt. |

Amikor a kurzor az 1. soron volt, a **Következő könyvjelzőre ugrás** a 10., majd a 21. sorra vitte, az **Előző könyvjelzőre ugrás** pedig vissza a 10. sorra. Az állapotsor mutatta a sort. A **Könyvjelző törlése** eltávolította a kijelölt könyvjelzőt, a másikat megtartotta. A **Delete all bookmarks in all buffers** kiürítette a listát. A Ctrl+M egy már könyvjelzővel ellátott soron eltávolította azt.

Amikor a 6.0-ban három sort szúrtam be a fájl elejére, a margón lévő ikon a sorával együtt lejjebb került. A **Könyvjelzők** panel követte: a 12. és a 21. soron lévő könyvjelzők a módosítás után `@line 15` és `@line 24` néven szerepeltek. Az 5.9.8-ban a panel megtartotta a régi sorszámokat. A tesztben a panel a későbbi sort sorolta fel előbb: a `@line 21` a `@line 12` előtt, a `@line 24` a `@line 15` előtt. Ilyen módosítás után a panel egy bejegyzésére való dupla kattintást nem próbáltuk ki.

A **Keresés** menüben ugyanezek a parancsok szerepelnek: **Könyvjelző elhelyezése/törlése**, **Előző könyvjelző**, **Következő könyvjelző** és **Minden könyvjelző törlése**. A menü a Ctrl+vessző és a Ctrl+pont billentyűkombinációt mutatja az előző és a következő könyvjelzőhöz. A 6.0-ban egy teszteszközből billentyűleütésként kétszer küldtem Ctrl+pontot és egyszer Ctrl+vesszőt úgy, hogy a kurzor egy könyvjelzős soron állt, alatta pedig volt egy másik könyvjelző. A kurzor nem ugrott a másik könyvjelzőre; a `.` és a `,` karakter beíródott a fájlba. Nem tudom megmondani, hogy a billentyűk működnek-e valódi billentyűzeten, mert lehet, hogy a teszteszköz nem úgy küldi őket, ahogyan egy billentyűzet.
