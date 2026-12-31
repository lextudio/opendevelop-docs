# Rozszerzalność

Dokumentacja i przykłady dla `OpenDevelop.Extensibility`, interfejsu API do pisania dodatków dla [OpenDevelop](https://github.com/lextudio/OpenDevelop).

Interfejs API jest w całości asynchroniczny, a rozszerzenie działa domyślnie we własnym procesie, więc nie może spowodować awarii ani zawiesić środowiska IDE. Jego projekt jest zgodny z modelem VisualStudio.Extensibility firmy Microsoft, ale to osobny interfejs API: różnice wyjaśnia strona [Przejście z Visual Studio](from-visual-studio.md).

Interfejs API jest dostępny od OpenDevelop 6.0.0. Ta wersja oznacza też jako przestarzały interfejs API drzewa dodatków odziedziczony po SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` i inne). Jeśli masz taki dodatek, przeczytaj [Przejście z interfejsu API drzewa dodatków](from-addin-tree.md).

## Przewodniki {#guides}

### Samouczek {#tutorial}

- [Pierwsze kroki](getting-started.md): utwórz, uruchom i debuguj swoje pierwsze rozszerzenie.

### Poradniki {#how-to-guides}

- [Polecenia](commands.md): menu, paski narzędzi, skróty i kontekst.
- [Rozwiązanie i jego projekty](projects.md): odczytywanie i zmienianie rozwiązania, budowanie i uruchamianie.
- [Edytor i dokumenty](editor.md): odczytywanie i zmienianie tekstu.
- [Okna narzędzi i okna dialogowe](tool-windows.md): pokazywanie własnego interfejsu użytkownika.
- [Ustawienia](settings.md): opcje, które OpenDevelop przechowuje i pokazuje za Ciebie.
- [Pakowanie i publikowanie](publishing.md): wydawanie pakietu `.odaddin`.
- [Przejście z interfejsu API drzewa dodatków](from-addin-tree.md): przenoszenie istniejącego dodatku SharpDevelop lub OpenDevelop.
- [Przejście z Visual Studio](from-visual-studio.md): nazwy i różnice.

### Objaśnienia {#explanation}

- [Jak działają rozszerzenia](concepts.md): wkłady, procesy, migawki i ograniczenia.

### Dokumentacja {#reference}

[Dokumentacja interfejsu API](../../extensibility/reference/README.md) wymienia wszystkie typy publiczne. Obejmuje także obszary, które nie mają jeszcze przewodnika, takie jak serwery językowe, wizualizatory debugera, marginesy edytora, soczewki kodu, edytory niestandardowe i zapytania o projekty.

## Przykłady {#samples}

| Przykład | Pokazuje |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Polecenie w menu Narzędzia, monit i ustawienie |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Edytowanie aktywnego dokumentu, skrót i ograniczenie włączające |
| [WordCount](../../extensibility/samples/WordCount) | Okno narzędzi z kontekstem danych i przyciskiem |

Zbuduj je z zainstalowanym OpenDevelop za pomocą zestawu .NET 11 SDK:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Jeśli OpenDevelop nie znajduje się w domyślnej lokalizacji, najpierw ustaw `OPENDEVELOP_APP_PATH` na jego plik wykonywalny.
