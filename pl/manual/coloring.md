# Skąd kod ma kolory

Ta strona wyjaśnia, skąd biorą się kolory w edytorze. Aby je zmienić, zobacz [Czcionki, kolory i motywy](appearance.md#colors-of-the-code).

## Dwie warstwy {#two-layers}

Kolory pliku pochodzą z dwóch warstw nałożonych jedna na drugą.

**Gramatyka.** Każdy język, który ma kolory, w tym C#, jest kolorowany przez gramatykę TextMate: ten sam rodzaj gramatyki, którego używa VS Code. Gramatyka odczytuje tekst i nadaje słowom kluczowym, ciągom, komentarzom i innym częściom ich rodzaje. Wybrany motyw składni zamienia każdy rodzaj na kolor. Edytor wybiera gramatykę na podstawie rozszerzenia pliku, więc plik o nieznanym rozszerzeniu nie ma kolorów.

**Usługa językowa.** Dla C# i niektórych innych języków usługa językowa wie więcej niż gramatyka: wie, która nazwa jest klasą, strukturą, metodą lub polem. Maluje te nazwy na kolorach gramatyki.

Usługa językowa potrzebuje projektu i jego odwołań. W rozwiązaniu w trybie ograniczonym nie działa, więc zostają tylko kolory gramatyki; zobacz [Dlaczego OpenDevelop pyta, czy ufasz folderowi](workspace-trust.md).

## Co zmienia każde ustawienie {#what-each-setting-changes}

| Ustawienie | Zmienia |
|---|---|
| **Edytor tekstu > Motyw składni** | Kolory obu warstw |
| **Edytor tekstu > Podświetlanie** | Kolory wokół kodu: tło, zwykły tekst, zaznaczenie, numery wierszy, znaczniki |
| **Edytor tekstu > Własne motywy składni** | Twoje własne motywy dla obu warstw, utworzone z kopii lub importu |

Obie warstwy biorą kolory z motywu składni. Dla nazwy, takiej jak klasa lub parametr, edytor używa pierwszego znalezionego koloru: koloru ustawionego dla tego rodzaju nazwy w motywie własnym, następnie koloru motywu dla odpowiadającego rodzaju kodu, a na końcu koloru stałego.

## Przejście z SharpDevelop {#coming-from-sharpdevelop}

SharpDevelop kolorował kod za pomocą własnych definicji `.xshd`. OpenDevelop już ich nie używa i nie odczytuje plików `.xshd`. Język bez gramatyki TextMate nie ma kolorów.
