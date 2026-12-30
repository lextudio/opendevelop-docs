<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Twoja pierwsza strona internetowa

Napisz mały serwer internetowy i otwórz jego stronę w przeglądarce.

To jest przewodnik **Twoja pierwsza strona internetowa** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz projekt internetowy {#create}

Wybierz „ASP.NET Core Empty”, podaj nazwę i utwórz rozwiązanie.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Napisz stronę {#write}

Otwórz Program.cs z panelu „Projekty”. Zastąp wiersz z app.MapGet tym:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Uruchom program {#run}

Naciśnij F5. Serwer internetowy uruchomi się, a Twoja strona otworzy się w przeglądarce.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 4. Dodaj drugi adres {#address}

Zatrzymaj program klawiszami Shift+F5 i dodaj ten wiersz nad app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Ponownie naciśnij F5 i dopisz /time do adresu w przeglądarce. Przy każdym wczytaniu strona pokazuje nowy czas. Następnie oznacz ten krok jako wykonany.

## Więcej informacji {#read-more}

- [Web projects](../../../manual/web-projects.md)
