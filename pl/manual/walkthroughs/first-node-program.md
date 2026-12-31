<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Napisz program w TypeScript

Utwórz, uruchom i debuguj program dla Node.js. Node.js musi być zainstalowany.

To jest przewodnik **Napisz program w TypeScript** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz program {#create}

Wybierz Plik > Nowy > Rozwiązanie. W oknie wybierz „Node Project”, ustaw język TypeScript, podaj nazwę i utwórz rozwiązanie.

## 2. Napisz program {#write}

Otwórz index.ts w folderze src i zastąp jego tekst tymi wierszami:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Uzupełnianie nazw i oznaczanie błędów zapewnia serwer języka TypeScript, który instaluje się raz. Zapisz plik, otwórz panel „Terminal”, wykonaj ten wiersz i uruchom ponownie OpenDevelop:

```bash
npm install -g typescript
```

Bez serwera edytor tylko koloruje tekst. Pomiń wtedy następny krok.

## 3. Pozwól kompilatorowi znaleźć błąd {#type}

Dodaj liczbę 7 do listy words. Edytor oznaczy błąd w miejscu, w którym words jest przekazywane do longest, ponieważ funkcja przyjmuje tylko teksty. Usuń tę liczbę.

Następnie oznacz ten krok jako wykonany.

## 4. Uruchom program {#run}

Naciśnij F5. Pierwsze budowanie pobiera kompilator TypeScript za pomocą npm, więc trwa dłużej. Program wypisuje apple w panelu „Dane wyjściowe”.

## 5. Zatrzymaj się na punkcie przerwania {#breakpoint}

Kliknij margines po lewej stronie wiersza z return, aby ustawić punkt przerwania, i naciśnij F5. Program zatrzyma się w tym miejscu, a panel „Zmienne lokalne” (Widok > Debugowanie > Zmienne lokalne) pokaże list. F5 kontynuuje.

## Więcej informacji {#read-more}

- [Projekty i rozwiązania](../projects.md#node-projects)
- [Debugowanie](../debugging.md)
