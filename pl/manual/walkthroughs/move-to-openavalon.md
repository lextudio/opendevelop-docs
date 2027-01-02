<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Uruchom program WPF lub Windows Forms w każdym systemie

Przenieś program z WPF lub Windows Forms firmy Microsoft do OpenAvalon. W wielu programach wystarczy zmienić jeden wiersz.

To jest przewodnik **Uruchom program WPF lub Windows Forms w każdym systemie** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Przygotuj program {#prepare}

Utwórz commit ze swoją pracą, aby móc wrócić do tego stanu. Projekt musi być w stylu SDK i przeznaczony dla .NET 10 lub .NET 11. Starszy program najpierw zaktualizuj w systemie Windows i sprawdź, czy nadal działa. Następnie oznacz ten krok jako wykonany.

## 2. Zmień jeden wiersz {#line}

Otwórz rozwiązanie. W panelu „Projekty” kliknij projekt prawym przyciskiem myszy i wybierz „Edytuj plik projektu”. Zastąp pierwszy wiersz tym wierszem, nie zmieniaj niczego więcej i zapisz plik:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.247">
```

## 3. Zbuduj go {#build}

Naciśnij Ctrl+Shift+B. Pierwsze budowanie pobiera OpenAvalon. Twój XAML i kod pozostają bez zmian. Jeśli podczas budowania pojawi się błąd, poszukaj go w przewodniku z ostatniego kroku. Następnie oznacz ten krok jako wykonany.

## 4. Obejrzyj wygląd okien {#design}

Otwórz okno lub formularz. Widok projektanta pokaże je także w systemach macOS i Linux. Następnie oznacz ten krok jako wykonany.

## 5. Uruchom program {#run}

Naciśnij F5 i wypróbuj każde okno. Jeśli możesz, wypróbuj program także w drugim systemie.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 6. Co dalej {#more}

Przewodnik wymienia to, co wymaga więcej pracy, na przykład bezpośrednie wywołania systemu Windows i kontrolki innych firm.

[Otwórz przewodnik](../../ui-framework/migrating.md)

## Więcej informacji {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
