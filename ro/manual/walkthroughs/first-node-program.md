<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Scrieți un program în TypeScript

Creați, rulați și depanați un program pentru Node.js. Node.js trebuie să fie instalat.

Acesta este ghidul pas cu pas **Scrieți un program în TypeScript** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creează un program {#create}

Alegeți „Fișier > Nou > Soluție”. În fereastră, alegeți „Node Project”, setați limbajul la TypeScript, introduceți un nume și creați soluția.

## 2. Scrieți programul {#write}

Deschideți index.ts din folderul src și înlocuiți textul cu aceste linii:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Completarea numelor și marcarea erorilor vin de la serverul de limbaj TypeScript, pe care îl instalați o singură dată. Salvați fișierul, deschideți panoul „Terminal”, rulați această linie și reporniți OpenDevelop:

```bash
npm install -g typescript
```

Fără server, editorul doar colorează textul. În acest caz, omiteți pasul următor.

## 3. Lăsați compilatorul să găsească o greșeală {#type}

Adăugați numărul 7 în lista words. Editorul marchează o greșeală acolo unde words este transmis funcției longest, pentru că funcția acceptă numai texte. Ștergeți din nou numărul.

Apoi marcați acest pas ca terminat.

## 4. Rulați programul {#run}

Apăsați F5. Prima compilare descarcă compilatorul TypeScript cu npm, așa că durează mai mult. Programul afișează apple în panoul „Ieșire”.

## 5. Opriți-vă la un punct de întrerupere {#breakpoint}

Faceți clic pe marginea din stânga liniei cu return pentru a pune un punct de întrerupere și apăsați F5. Programul se oprește acolo, iar panoul „Variabile locale” („Vizualizare > Depanare > Variabile locale”) arată list. F5 continuă.

## Mai multe informații {#read-more}

- [Proiecte și soluții](../projects.md#node-projects)
- [Depanarea](../debugging.md)
