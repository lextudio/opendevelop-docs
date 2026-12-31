<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Een TypeScript-programma schrijven

Maak een programma voor Node.js, voer het uit en spoor fouten op. Node.js moet geïnstalleerd zijn.

Dit is de rondleiding **Een TypeScript-programma schrijven** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een programma maken {#create}

Kies "Bestand > Nieuw > Oplossing". Kies in het venster "Node Project", stel de taal in op TypeScript, voer een naam in en maak de oplossing.

## 2. Schrijf het programma {#write}

Open index.ts in de map src en vervang de tekst door deze regels:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Het aanvullen van namen en de foutmarkeringen komen van de TypeScript-taalserver, die u één keer installeert. Sla het bestand op, open het venster "Terminal", voer deze regel uit en start OpenDevelop opnieuw:

```bash
npm install -g typescript
```

Zonder de server kleurt de editor alleen de tekst. Sla de volgende stap dan over.

## 3. De compiler een fout laten vinden {#type}

Voeg het getal 7 toe aan de lijst words. De editor markeert een fout op de plaats waar words aan longest wordt doorgegeven, omdat de functie alleen teksten accepteert. Verwijder het getal weer.

Markeer deze stap daarna als voltooid.

## 4. Het programma uitvoeren {#run}

Druk op F5. Bij de eerste build wordt de TypeScript-compiler met npm gedownload, dus die duurt langer. Het programma toont apple in het venster "Uitvoer".

## 5. Stoppen bij een onderbrekingspunt {#breakpoint}

Klik in de marge links van de regel met return om een onderbrekingspunt in te stellen en druk op F5. Het programma stopt daar en het venster "Lokale variabelen" ("Weergave > Foutopsporing > Lokale variabelen") toont list. F5 gaat door.

## Meer lezen {#read-more}

- [Projecten en oplossingen](../projects.md#node-projects)
- [Foutopsporing](../debugging.md)
