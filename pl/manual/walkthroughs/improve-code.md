<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Czytaj i ulepszaj kod

Odnajduj się w kodzie, zmień nazwę metody wszędzie i pozwól edytorowi zmieniać kod za Ciebie.

To jest przewodnik **Czytaj i ulepszaj kod** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano.

## 1. Utwórz program {#create}

Utwórz program konsolowy w C# i zastąp tekst pliku Program.cs tymi wierszami:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Przejdź do definicji {#definition}

Przytrzymaj Ctrl i kliknij Sum w wierszu zaczynającym się od Console. Kursor przejdzie do metody. Ctrl+Enter robi to samo.

Następnie oznacz ten krok jako wykonany.

## 3. Znajdź miejsca użycia {#references}

Ustaw kursor na items i naciśnij F12. Panel „Wyniki wyszukiwania” wymienia każde użycie w rozwiązaniu. Dwukrotne kliknięcie prowadzi do danego miejsca.

Następnie oznacz ten krok jako wykonany.

## 4. Zmień nazwę metody {#rename}

Ustaw kursor na Sum, naciśnij Ctrl+R i wpisz Total. Wywołanie też się zmieni, w każdym pliku rozwiązania.

Następnie oznacz ten krok jako wykonany.

## 5. Użyj żarówki {#bulb}

Ustaw kursor na foreach. Pojawi się żarówka; kliknij ją, aby zobaczyć, co edytor może zmienić za Ciebie, na przykład zamienić pętlę na pętlę for. Ctrl+Z cofa zmianę.

Następnie oznacz ten krok jako wykonany.

## 6. Uporządkuj kod {#format}

Usuń kilka spacji na początku wierszy i naciśnij Ctrl+Shift+I. Edytor wstawi je z powrotem. W Narzędzia > Opcje > Edytor Tekstu > Zachowanie możesz ustawić, aby działo się to przy każdym zapisie.

Następnie oznacz ten krok jako wykonany.

## Więcej informacji {#read-more}

- [Editing code](../../../manual/editor.md)
