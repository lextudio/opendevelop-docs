<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Napisz internetowy interfejs API

Odpowiadaj na żądania innych programów w formacie JSON i debuguj żądanie.

To jest przewodnik **Napisz internetowy interfejs API** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz internetowy interfejs API {#create}

Wybierz „Internetowy interfejs API platformy ASP.NET Core” (ASP.NET Core Web API), podaj nazwę i utwórz rozwiązanie.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Dodaj adres {#write}

Otwórz Program.cs z panelu „Projekty” i dodaj ten wiersz nad app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Część w nawiasach klamrowych jest pobierana z adresu, a to, co zwracasz, staje się JSON-em.

## 3. Wypróbuj go {#run}

Naciśnij F5. Panel „Terminal” pokazuje adres serwera, na przykład `http://localhost:5241`. Otwórz go w przeglądarce, dopisując na końcu /hello/Ada. Odpowiedź zawiera powitanie i godzinę.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 4. Debuguj żądanie {#breakpoint}

Pozostaw program uruchomiony. Kliknij new w swoim wierszu i naciśnij F7, aby ustawić tam punkt przerwania. Ponownie wczytaj adres w przeglądarce: program zatrzyma się, a panel „Zmienne lokalne” pokaże imię. F5 wysyła odpowiedź.

## 5. Opisz interfejs API innym {#openapi}

Gdy program działa, otwórz w przeglądarce /openapi/v1.json. Ten dokument wymienia wszystkie adresy z ich parametrami i mogą go odczytać inne narzędzia. Plik z końcówką .http zawiera przykładowe żądania.

Następnie oznacz ten krok jako wykonany.

## Więcej informacji {#read-more}

- [Web projects](../../../manual/web-projects.md)
