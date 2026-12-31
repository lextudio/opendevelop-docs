# Menyer och verktygsfält

Du kan visa och dölja verktygsfälten, skapa egna och ändra vad som finns på menyerna, verktygsfälten och i snabbmenyerna. Detta är nytt i OpenDevelop 6.0.1. Det gäller datorversionen; webb-, Android- och iPad-versionerna har det inte.

## Öppna fönstret Anpassa {#open}

Det finns tre sätt:

- Välj **Verktyg > Anpassa...**.
- Högerklicka på ett verktygsfält eller menyraden och välj **Anpassa...**.
- Klicka på pilen i slutet av ett verktygsfält i huvudfönstret, välj **Lägg till eller ta bort knappar** och sedan **Anpassa...**.

Med tangentbordet trycker du på Alt för att gå till menyraden och sedan på Shift+F10 eller snabbmenytangenten. Då öppnas listan över verktygsfälten.

En ändring görs direkt, så det finns ingen **Avbryt**. Stäng fönstret med **Stäng**.

## Visa, dölj och lägg till verktygsfält {#toolbars}

Fliken **Verktygsfält** listar verktygsfälten. Kryssrutan för ett verktygsfält visar eller döljer det.

- **Nytt...** skapar ett eget verktygsfält.
- **Byt namn...** och **Ta bort** är till för dina egna verktygsfält.
- **Återställ** tar tillbaka ett av utvecklingsmiljöns verktygsfält som du har ändrat. Det frågar först.

Verktygsfälten i panelerna finns inte i den här listan, och du kan inte ändra dem.

## Ändra menyer och verktygsfält {#commands}

På fliken **Kommandon** väljer du vad du vill ändra: **Menyrad** med menyraden eller en av dess undermenyer, **Verktygsfält** med ett verktygsfält, eller **Snabbmeny** med en snabbmeny. Listan visar vad som finns i den.

| Knapp | Vad den gör |
|---|---|
| **Lägg till kommando...** | Lägger ett kommando framför den markerade posten. Välj det ur en kategori eller sök efter det. |
| **Ta bort** | Tar bort den markerade posten. |
| **Flytta upp**, **Flytta ned** | Flyttar den markerade posten. |
| **Börja en grupp** | Lägger en avgränsningslinje framför den markerade posten, eller tar bort den. |
| **Ändra markering** | Ändrar namnet eller utseendet på den markerade posten. Se [nedan](#modify). |
| **Återställ alla** | Tar tillbaka alla menyer och verktygsfält och tar bort dina egna verktygsfält. Det frågar först. |

Tangenten Delete tar också bort den markerade posten, och Alt med upp- eller nedpilen flyttar den.

Du kan lägga till kommandona från huvudmenyn, från huvudfönstrets verktygsfält och från verktygsfönstren. Ett kommando som bara finns i en snabbmeny kan bara läggas till i den menyn.

En undermeny eller en lista som du tar bort kommer bara tillbaka med **Återställ alla**.

Ett kommando som du tar bort från en meny eller ett verktygsfält behåller sitt kortkommando. För att ändra kortkommandon väljer du **Tangentbord...**, som öppnar **Verktyg > Inställningar > Tangentbord**. Se [Kortkommandon](shortcuts.md).

### Snabbmenyer {#context-menus}

Listan över snabbmenyer innehåller de för textredigeraren, för dokumentens flikar, för de olika slagen av poster i panelen **Projekt**, för panelen **Utdata**, **Fellista** och andra paneler, med deras undermenyer. Du kan lägga till, ta bort, flytta och gruppera poster som på menyraden. Snabbmenyerna för panelen **Trådar**, för felsökarens knappbeskrivningar och för Windows Forms-designern finns inte i listan.

Ett annat fönster i utvecklingsmiljön som är öppet visar en ändring efter en omstart, eller efter att du nästa gång ändrar något där.

### Namn och utseende {#modify}

Markera en post och tryck på **Ändra markering**:

- **Namn...** ger posten ett annat namn. Ett `&` i namnet markerar bokstaven som är dess åtkomsttangent.
- **Standardformat**, **Endast text (alltid)**, **Endast text (i menyer)** och **Bild och text** bestämmer vad som visas. En meny har bara ett namn.
- **Återställ** tar tillbaka namnet och utseendet.

Du kan inte ändra bilden för en post.

## Knapparna på ett verktygsfält {#add-or-remove-buttons}

För att snabbt ändra ett verktygsfält klickar du på pilen i dess slut och väljer **Lägg till eller ta bort knappar**. En bock visar vad som finns på verktygsfältet. Listan förblir öppen, så du kan ändra flera knappar.

## Flytta ett verktygsfält {#move}

Dra ett verktygsfält i greppet i dess vänstra ände. Du kan lägga det var som helst på en rad, även först, eller på en egen rad.

## Om allt är dolt {#get-back}

Högerklicka på menyradens rad och välj **Anpassa...**. Det fungerar även när alla verktygsfält är dolda och alla menyer är tomma.

## Var ändringarna sparas {#where}

Dina ändringar finns i filen `CommandBars.xml` i [inställningsmappen](windows.md#where-layouts-are-stored). Den innehåller bara det som skiljer sig från utvecklingsmiljön som den är, så en senare version kan lägga till egna kommandon.
