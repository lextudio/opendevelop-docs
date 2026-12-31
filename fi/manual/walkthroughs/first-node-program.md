<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Kirjoita TypeScript-ohjelma

Luo ohjelma Node.js:lle, suorita se ja tutki sitä virheenkorjaimella. Node.js:n on oltava asennettuna.

Tämä on IDE:n opastus **Kirjoita TypeScript-ohjelma**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo ohjelma {#create}

Valitse Tiedosto > Uusi > Ratkaisu. Valitse ikkunassa "Node Project", aseta kieleksi TypeScript, anna nimi ja luo ratkaisu.

## 2. Kirjoita ohjelma {#write}

Avaa src-kansion tiedosto index.ts ja korvaa sen teksti näillä riveillä:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Nimien täydennys ja virhemerkinnät tulevat TypeScriptin kielipalvelimelta, jonka asennat kerran. Tallenna tiedosto, avaa Terminaali-paneeli, suorita tämä rivi ja käynnistä OpenDevelop uudelleen:

```bash
npm install -g typescript
```

Ilman palvelinta editori vain värittää tekstin. Ohita silloin seuraava vaihe.

## 3. Anna kääntäjän löytää virhe {#type}

Lisää luku 7 luetteloon words. Editori merkitsee virheen kohtaan, jossa words annetaan longest-funktiolle, koska funktio hyväksyy vain tekstejä. Poista luku.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Suorita ohjelma {#run}

Paina F5. Ensimmäinen koonti lataa TypeScript-kääntäjän npm:llä, joten se kestää kauemmin. Ohjelma tulostaa sanan apple Tuloste-paneeliin.

## 5. Pysähdy keskeytyskohtaan {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia return-rivin vasemmalla puolella ja paina F5. Ohjelma pysähtyy siihen, ja Paikalliset muuttujat -paneeli (Näytä > Virheenkorjaus > Paikalliset muuttujat) näyttää muuttujan list. F5 jatkaa.

## Lue lisää {#read-more}

- [Projektit ja ratkaisut](../projects.md#node-projects)
- [Virheenkorjaus](../debugging.md)
