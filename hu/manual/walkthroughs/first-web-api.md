<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Webes API írása

Válaszoljon JSON-nal más programok kéréseire, és keressen hibát egy kérésben.

Ez az IDE **Webes API írása** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Webes API létrehozása {#create}

Válassza az „ASP.NET Core Web API” sablont, adjon meg egy nevet, és hozza létre a megoldást.

Gomb az IDE-ben: **Új megoldás**

## 2. Cím hozzáadása {#write}

Nyissa meg a Program.cs fájlt a „Projektek” panelről, és írja be ezt a sort az app.Run fölé:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

A kapcsos zárójelben lévő rész a címből származik, és amit visszaad, abból JSON lesz.

## 3. Kipróbálás {#run}

Nyomja le az F5 billentyűt. A „Terminál” panel mutatja a kiszolgáló címét, például: `http://localhost:5241`. Nyissa meg a böngészőben úgy, hogy a végén ez áll: /hello/Ada. A válaszban egy üdvözlés és az idő szerepel.

Gomb az IDE-ben: **Hibakeresés indítása**

## 4. Hibakeresés egy kérésben {#breakpoint}

Hagyja futni a programot. A saját sorában kattintson a new szóra, és állítson be ott töréspontot az F7 billentyűvel. Töltse be újra a címet a böngészőben: a program megáll, és a „Helyi változók” panel mutatja a nevet. Az F5 elküldi a választ.

## 5. Az API leírása mások számára {#openapi}

Amíg a program fut, nyissa meg a böngészőben ezt: /openapi/v1.json. Ez a dokumentum felsorolja az összes címet a paramétereikkel együtt, és más eszközök is el tudják olvasni. A .http végződésű fájl mintakéréseket tartalmaz.

Ezután jelölje késznek ezt a lépést.

## További információ {#read-more}

- [Web projects](../../../manual/web-projects.md)
