# Tłumaczenie plików .resx

Tłumacz edytuje tłumaczenia aplikacji. Otwiera plik kultury, taki jak `Text.fr.resx`, który leży obok pliku z tekstami oryginalnymi, `Text.resx`. Wybierz kartę **Tłumacz** pliku. Edytuje też pliki `.po` systemu gettext.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Przetłumacz program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Co pokazuje {#what-it-shows}

Każdy wiersz to jeden tekst z oryginałem, Twoim tłumaczeniem i stanem. Tekst bez tłumaczenia ma stan **Nieprzetłumaczone**.

Tłumacz sprawdza też tłumaczenia: uszkodzone symbole zastępcze, takie jak utracony `{0}`, słowa ze słownika i tłumaczenia różniące się od siebie. Przechowuje stan weryfikacji, zamienia tekst po podglądzie, pokazuje inny język obok oryginału dla porównania i potrafi przetłumaczyć brakujące pozycje za pomocą agenta wybranego w [Czacie](chat.md). Tłumaczenie wysyła teksty do usługi tego agenta. Przeczytaj tłumaczenia maszynowe przed ich wydaniem.

## Co wypróbowano {#what-was-tried}

W systemie macOS z procesorem Apple silicon, z testową wersją 6.0.0, przez automatyzację środowiska IDE: francuski plik z jednym z dwóch przetłumaczonych tekstów został tak policzony, utracony `{0}` został zgłoszony, a Tłumacz zaplanował tłumaczenie brakującego tekstu. Nie uruchomiłem tłumaczenia. Funkcji słownika, weryfikacji, zamiany i języka odniesienia nie wypróbowano, podobnie jak Windows i Linux.
