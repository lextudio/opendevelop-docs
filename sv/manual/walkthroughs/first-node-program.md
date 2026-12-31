<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Skriv ett TypeScript-program

Skapa, kör och felsök ett program för Node.js. Node.js måste vara installerat.

Det här är genomgången **Skriv ett TypeScript-program** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett program {#create}

Välj "Arkiv > Nytt > Lösning". Välj "Node Project" i fönstret, ställ in språket på TypeScript, ange ett namn och skapa lösningen.

## 2. Skriv programmet {#write}

Öppna index.ts i mappen src och ersätt texten med de här raderna:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Namnkompletteringen och felmarkeringarna kommer från språkservern för TypeScript, som du installerar en gång. Spara filen, öppna panelen "Terminal", kör den här raden och starta om OpenDevelop:

```bash
npm install -g typescript
```

Utan servern färgar redigeraren bara texten. Hoppa då över nästa steg.

## 3. Låt kompilatorn hitta ett fel {#type}

Lägg till talet 7 i listan words. Redigeraren markerar ett fel där words skickas till longest, eftersom funktionen bara tar emot texter. Ta bort talet igen.

Markera sedan steget som klart.

## 4. Kör programmet {#run}

Tryck på F5. Det första bygget laddar ned TypeScript-kompilatorn med npm, så det tar längre tid. Programmet skriver ut apple i panelen "Utdata".

## 5. Stanna vid en brytpunkt {#breakpoint}

Klicka i marginalen till vänster om raden med return för att sätta en brytpunkt och tryck på F5. Programmet stannar där, och panelen "Lokala variabler" ("Visa > Felsök > Lokala variabler") visar list. F5 fortsätter.

## Läs mer {#read-more}

- [Projekt och lösningar](../projects.md#node-projects)
- [Felsökning](../debugging.md)
