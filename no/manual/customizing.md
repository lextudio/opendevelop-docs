# Menyer og verktøylinjer

Du kan vise og skjule verktøylinjene, lage dine egne og endre det som står i menyene, på verktøylinjene og i hurtigmenyene. Dette er nytt i OpenDevelop 6.0.1. Det gjelder skrivebordsversjonen; web-, Android- og iPad-versjonen har det ikke.

## Åpne Tilpass-vinduet {#open}

Det er tre måter:

- Velg **Verktøy > Tilpass**.
- Høyreklikk på en verktøylinje eller menyraden og velg **Tilpass**.
- Klikk på pilen i enden av en verktøylinje i hovedvinduet, velg **Legg til eller fjern knapper** og deretter **Tilpass**.

Med tastaturet trykker du Alt for å gå til menylinjen, og deretter Shift+F10 eller hurtigmenytasten. Da åpnes listen over verktøylinjene.

En endring utføres med en gang, så det finnes ikke noe **Avbryt**. Lukk vinduet med **Lukk**.

## Vise, skjule og legge til verktøylinjer {#toolbars}

Fanen **Verktøylinjer** lister opp verktøylinjene. Avmerkingsboksen til en verktøylinje viser eller skjuler den.

- **Ny** lager en egen verktøylinje.
- **Gi nytt navn** og **Slett** er for dine egne verktøylinjer.
- **Tilbakestill** henter tilbake en verktøylinje i IDE-en som du har endret. Den spør først.

Verktøylinjene i panelene er ikke i denne listen, og du kan ikke endre dem.

## Endre menyer og verktøylinjer {#commands}

På fanen **Kommandoer** velger du hva du vil endre: **Menylinje** med menylinjen eller en av undermenyene i den, **Verktøylinje** med en verktøylinje, eller **Hurtigmeny** med en hurtigmeny. Listen viser hva den inneholder.

| Knapp | Hva den gjør |
|---|---|
| **Legg til kommando** | Setter inn en kommando foran den merkede oppføringen. Velg den fra en kategori, eller søk etter den. |
| **Slett** | Tar bort den merkede oppføringen. |
| **Flytt opp**, **Flytt ned** | Flytter den merkede oppføringen. |
| **Start en gruppe** | Setter en skillelinje foran den merkede oppføringen, eller tar den bort. |
| **Endre utvalg** | Endrer navnet eller utseendet til den merkede oppføringen. Se [nedenfor](#modify). |
| **Tilbakestill alle** | Henter tilbake alle menyer og verktøylinjer og sletter dine egne verktøylinjer. Den spør først. |

Delete-tasten tar også bort den merkede oppføringen, og Alt sammen med pil opp eller pil ned flytter den.

Du kan legge til kommandoene fra hovedmenyen, fra verktøylinjene i hovedvinduet og fra verktøyvinduene. En kommando som bare finnes i en hurtigmeny, kan bare legges til i den menyen.

En undermeny eller en liste som du tar bort, får du bare tilbake med **Tilbakestill alle**.

En kommando som du tar bort fra en meny eller verktøylinje, beholder hurtigtasten sin. For å endre hurtigtaster velger du **Tastatur**, som åpner **Verktøy > Alternativer > Tastatur**. Se [Hurtigtaster](shortcuts.md).

### Hurtigmenyer {#context-menus}

Listen over hurtigmenyer inneholder menyene til tekstredigereren, til fanene for dokumentene, til typene oppføringer i panelet **Prosjekter**, til panelet **Utdata**, **Feilliste** og andre paneler, med undermenyene deres. Du kan legge til, fjerne, flytte og gruppere oppføringer på samme måte som i menylinjen. Hurtigmenyene til panelet **Tråder**, til verktøytipsene i feilsøkeren og til Windows Forms-designeren er ikke i listen.

Et annet vindu i IDE-en som er åpent, viser en endring etter en omstart, eller når du neste gang endrer noe der.

### Navn og utseende {#modify}

Merk en oppføring og trykk på **Endre utvalg**:

- **Navn...** gir oppføringen et annet navn. Et `&` i navnet markerer bokstaven som er tilgangstasten.
- **Standardstil**, **Bare tekst (alltid)**, **Bare tekst (i menyer)** og **Bilde og tekst** velger hva som vises. En meny har bare et navn.
- **Tilbakestill** henter tilbake navnet og utseendet.

Du kan ikke endre bildet til en oppføring.

## Knappene på én verktøylinje {#add-or-remove-buttons}

For å endre én verktøylinje raskt klikker du på pilen i enden av den og velger **Legg til eller fjern knapper**. Et hakemerke viser hva som er på verktøylinjen. Listen blir stående åpen, så du kan endre flere knapper.

## Flytte en verktøylinje {#move}

Dra en verktøylinje etter håndtaket i venstre ende. Du kan sette den hvor som helst i en rad, også først, eller i en egen rad.

## Hvis alt er skjult {#get-back}

Høyreklikk på raden med menylinjen og velg **Tilpass**. Dette virker også når alle verktøylinjer er skjult og alle menyer er tomme.

## Hvor endringene lagres {#where}

Endringene dine ligger i filen `CommandBars.xml` i [innstillingsmappen](windows.md#where-layouts-are-stored). Den inneholder bare det som avviker fra IDE-en slik den er, så en senere versjon kan legge til egne kommandoer.
