<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Az első weblap

Írjon egy kis webkiszolgálót, és nyissa meg az oldalát a böngészőben.

Ez az IDE **Az első weblap** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Webes projekt létrehozása {#create}

Válassza az „ASP.NET Core Empty” sablont, adjon meg egy nevet, és hozza létre a megoldást.

Gomb az IDE-ben: **Új megoldás**

## 2. Az oldal megírása {#write}

Nyissa meg a Program.cs fájlt a „Projektek” panelről. Cserélje le az app.MapGet sorát erre:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. A program futtatása {#run}

Nyomja le az F5 billentyűt. A webkiszolgáló elindul, és az oldal megnyílik a böngészőben.

Gomb az IDE-ben: **Hibakeresés indítása**

## 4. Második cím hozzáadása {#address}

Állítsa le a programot a Shift+F5 billentyűkkel, és írja be ezt a sort az app.Run fölé:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Nyomja le újra az F5 billentyűt, és írja a böngészőben a cím végére: /time. Az oldal minden betöltéskor az új időt mutatja. Ezután jelölje késznek ezt a lépést.

## További információ {#read-more}

- [Web projects](../../../manual/web-projects.md)
