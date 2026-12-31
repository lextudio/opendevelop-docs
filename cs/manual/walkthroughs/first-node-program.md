<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Napište program v TypeScriptu

Vytvořte, spusťte a laďte program pro Node.js. Node.js musí být nainstalovaný.

Toto je průvodce **Napište program v TypeScriptu** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte program {#create}

Vyberte Soubor > Nový > Řešení. V okně vyberte „Node Project“, nastavte jazyk na TypeScript, zadejte název a vytvořte řešení.

## 2. Napište program {#write}

Otevřete index.ts ve složce src a nahraďte jeho text těmito řádky:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Doplňování názvů a označování chyb zajišťuje jazykový server TypeScriptu, který si jednou nainstalujete. Uložte soubor, otevřete panel „Terminál“, spusťte tento řádek a restartujte OpenDevelop:

```bash
npm install -g typescript
```

Bez serveru editor text jen obarví. V tom případě následující krok vynechejte.

## 3. Nechte kompilátor najít chybu {#type}

Přidejte do seznamu words číslo 7. Editor označí chybu tam, kde se words předává funkci longest, protože funkce přijímá jen texty. Číslo zase odeberte.

Potom tento krok označte jako hotový.

## 4. Spusťte program {#run}

Stiskněte F5. První sestavení stáhne kompilátor TypeScriptu pomocí npm, takže trvá déle. Program vypíše apple v panelu „Výstup“.

## 5. Zastavte se na zarážce {#breakpoint}

Kliknutím na okraj vlevo od řádku s return nastavte zarážku a stiskněte F5. Program se tam zastaví a panel „Lokální proměnné“ (Zobrazení > Ladění > Lokální proměnné) ukáže list. F5 pokračuje.

## Další informace {#read-more}

- [Projekty a řešení](../projects.md#node-projects)
- [Ladění](../debugging.md)
