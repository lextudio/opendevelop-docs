# Menu i paski narzędzi

Możesz pokazywać i ukrywać paski narzędzi, tworzyć własne i zmieniać zawartość menu i pasków narzędzi. To nowość w OpenDevelop 6.0.1. Dotyczy wersji instalowanej na komputerze; wersje przeglądarkowa, na Androida i na iPada tego nie mają.

## Otwieranie okna Dostosuj {#open}

Są trzy sposoby:

- Wybierz polecenie **Narzędzia > Dostosuj...**.
- Kliknij prawym przyciskiem myszy pasek narzędzi lub wiersz menu i wybierz **Dostosuj...**.
- Kliknij strzałkę na końcu paska narzędzi w oknie głównym, wybierz **Dodaj lub usuń przyciski**, a potem **Dostosuj...**.

Zmiana działa od razu, więc nie ma przycisku **Anuluj**. Zamknij okno przyciskiem **Zamknij**.

## Pokazywanie, ukrywanie i dodawanie pasków narzędzi {#toolbars}

Karta **Paski narzędzi** wymienia paski narzędzi. Pole wyboru paska pokazuje go lub ukrywa.

- **Nowy...** tworzy własny pasek narzędzi.
- **Zmień nazwę...** i **Usuń** dotyczą Twoich własnych pasków narzędzi.
- **Resetuj** przywraca zmieniony przez Ciebie pasek narzędzi środowiska IDE. Najpierw pyta.

Pasków narzędzi w panelach nie ma na tej liście i nie można ich zmieniać.

## Zmienianie menu i pasków narzędzi {#commands}

Na karcie **Polecenia** wybierz, co zmienić: **Pasek menu** z paskiem menu lub jednym z jego podmenu albo **Pasek narzędzi** z paskiem narzędzi. Lista pokazuje jego zawartość.

| Przycisk | Działanie |
|---|---|
| **Dodaj polecenie...** | Wstawia polecenie przed zaznaczoną pozycją. Wybierz je z kategorii lub wyszukaj. |
| **Usuń** | Usuwa zaznaczoną pozycję. |
| **Przenieś w górę**, **Przenieś w dół** | Przenosi zaznaczoną pozycję. |
| **Rozpocznij grupę** | Wstawia linię oddzielającą przed zaznaczoną pozycją albo ją usuwa. |
| **Resetuj wszystko** | Przywraca wszystkie menu i paski narzędzi oraz usuwa Twoje własne paski. Najpierw pyta. |

Klawisz Delete także usuwa zaznaczoną pozycję, a Alt ze strzałką w górę lub w dół ją przenosi.

Możesz dodawać polecenia menu głównego, pasków narzędzi okna głównego i okien narzędzi. Polecenia menu kontekstowych nie są oferowane.

Polecenie usunięte z menu lub paska narzędzi zachowuje swój skrót klawiszowy. Aby zmienić skróty, wybierz **Klawiatura...**, co otwiera **Narzędzia > Opcje > Klawiatura**. Zobacz [Skróty klawiaturowe](shortcuts.md).

## Przyciski jednego paska narzędzi {#add-or-remove-buttons}

Aby szybko zmienić jeden pasek narzędzi, kliknij strzałkę na jego końcu i wybierz **Dodaj lub usuń przyciski**. Znacznik wyboru pokazuje, co jest na pasku. Lista pozostaje otwarta, więc można zmienić kilka przycisków.

## Przenoszenie paska narzędzi {#move}

Przeciągnij pasek narzędzi za uchwyt na jego lewym końcu. Możesz go umieścić w dowolnym miejscu wiersza, także na początku, albo we własnym wierszu.

## Jeśli wszystko jest ukryte {#get-back}

Kliknij prawym przyciskiem myszy wiersz paska menu i wybierz **Dostosuj...**. Działa to także wtedy, gdy wszystkie paski narzędzi są ukryte, a wszystkie menu puste.

## Gdzie przechowywane są zmiany {#where}

Twoje zmiany znajdują się w pliku `CommandBars.xml` w [folderze ustawień](windows.md#where-layouts-are-stored). Zawiera on tylko to, co różni się od domyślnego środowiska IDE, więc późniejsza wersja może dodać własne polecenia.
