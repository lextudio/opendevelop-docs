<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Skriv et TypeScript-program

Opprett, kjør og feilsøk et program for Node.js. Node.js må være installert.

Dette er gjennomgangen **Skriv et TypeScript-program** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et program {#create}

Velg "Fil > Ny > Løsning". I vinduet velger du "Node Project", setter språket til TypeScript, skriver inn et navn og oppretter løsningen.

## 2. Skriv programmet {#write}

Åpne index.ts i mappen src og erstatt teksten med disse linjene:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Fullføring av navn og feilmerking kommer fra språkserveren for TypeScript, som du installerer én gang. Lagre filen, åpne panelet "Terminal", kjør denne linjen og start OpenDevelop på nytt:

```bash
npm install -g typescript
```

Uten serveren fargelegger redigeringsprogrammet bare teksten. Hopp da over neste trinn.

## 3. La kompilatoren finne en feil {#type}

Legg til tallet 7 i listen words. Redigeringsprogrammet markerer en feil der words sendes til longest, fordi funksjonen bare tar imot tekster. Fjern tallet igjen.

Merk deretter trinnet som fullført.

## 4. Kjør programmet {#run}

Trykk på F5. Den første byggingen laster ned TypeScript-kompilatoren med npm, så den tar lengre tid. Programmet skriver ut apple i panelet "Utdata".

## 5. Stopp ved et stoppunkt {#breakpoint}

Klikk i margen til venstre for linjen med return for å sette et stoppunkt, og trykk på F5. Programmet stopper der, og panelet "Lokale variabler" ("Vis > Feilsøking > Lokale variabler") viser list. F5 fortsetter.

## Les mer {#read-more}

- [Prosjekter og løsninger](../projects.md#node-projects)
- [Feilsøking](../debugging.md)
