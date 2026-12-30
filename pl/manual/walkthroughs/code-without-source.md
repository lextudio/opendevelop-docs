<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Zajrzyj do kodu bez jego źródeł

Zobacz, jak działa biblioteka, i wejdź do niej debugerem.

To jest przewodnik **Zajrzyj do kodu bez jego źródeł** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz program {#create}

Utwórz program konsolowy i zastąp tekst pliku Program.cs (Program.vb) tymi wierszami:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Otwórz kod biblioteki {#open}

Przytrzymaj Ctrl i kliknij Join. OpenDevelop zamieni skompilowaną bibliotekę .NET z powrotem na C# i otworzy metodę. Na karcie jest kłódka: możesz czytać ten kod, ale nie możesz go zmieniać. Biblioteka jest duża, więc za pierwszym razem trwa to chwilę.

Następnie oznacz ten krok jako wykonany.

## 3. Rozejrzyj się w niej {#browse}

Panel „Projekty” pokazuje bibliotekę jako projekt tylko do odczytu, z jej przestrzeniami nazw i typami. „Przejdź do definicji” i „Znajdź referencje” działają w niej tak samo jak w Twoim kodzie. Kliknij metodę prawym przyciskiem myszy i wybierz „Pokaż IL”, aby zobaczyć, co wykonuje komputer.

Następnie oznacz ten krok jako wykonany.

## 4. Zezwól na wchodzenie do bibliotek {#justmycode}

Otwórz Narzędzia > Opcje > Debugowanie i wyłącz opcję „Używaj funkcji "Tylko mój kod" podczas krokowania”. Dzięki niej debuger pozostaje w Twoim kodzie, więc potem włącz ją z powrotem.

Następnie oznacz ten krok jako wykonany.

## 5. Wejdź do biblioteki {#step}

Kliknij margines po lewej stronie wiersza z Join, aby ustawić punkt przerwania, i naciśnij F5. Gdy program się zatrzyma, F11 wchodzi do biblioteki, a Shift+F11 wychodzi z niej. Pierwsze wejście do biblioteki może potrwać minutę lub dłużej.

## 6. Otwórz dowolny plik .NET {#assembly}

Wybierz plik .dll, .exe lub pakiet NuGet. Rozwiązanie nie jest potrzebne. „Zapisz jako projekt C#” w menu kontekstowym zapisuje cały kod w folderze.

Przycisk w środowisku IDE: **Otwórz zestaw**

## Więcej informacji {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Debugowanie](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
