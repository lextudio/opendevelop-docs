# Menu i paski narzędzi

Możesz pokazywać i ukrywać paski narzędzi, tworzyć własne i zmieniać zawartość menu, pasków narzędzi i menu kontekstowych. To nowość w OpenDevelop 6.0.1. Dotyczy wersji instalowanej na komputerze; wersje przeglądarkowa, na Androida i na iPada tego nie mają.

## Otwieranie okna Dostosuj {#open}

Są trzy sposoby:

- Wybierz polecenie **Narzędzia > Dostosuj...**.
- Kliknij prawym przyciskiem myszy pasek narzędzi lub wiersz menu i wybierz **Dostosuj...**.
- Kliknij strzałkę na końcu paska narzędzi w oknie głównym, wybierz **Dodaj lub usuń przyciski**, a potem **Dostosuj...**.

Za pomocą klawiatury naciśnij Alt, aby przejść do paska menu, a następnie Shift+F10 lub klawisz menu kontekstowego. Otworzy się lista pasków narzędzi.

Zmiana działa od razu, więc nie ma przycisku **Anuluj**. Zamknij okno przyciskiem **Zamknij**.

## Pokazywanie, ukrywanie i dodawanie pasków narzędzi {#toolbars}

Karta **Paski narzędzi** wymienia paski narzędzi. Pole wyboru paska pokazuje go lub ukrywa.

- **Nowy...** tworzy własny pasek narzędzi.
- **Zmień nazwę...** i **Usuń** dotyczą Twoich własnych pasków narzędzi.
- **Resetuj** przywraca zmieniony przez Ciebie pasek narzędzi środowiska IDE. Najpierw pyta.

Pasków narzędzi w panelach nie ma na tej liście i nie można ich zmieniać.

## Zmienianie menu i pasków narzędzi {#commands}

Na karcie **Polecenia** wybierz, co zmienić: **Pasek menu** z paskiem menu lub jednym z jego podmenu, **Pasek narzędzi** z paskiem narzędzi albo **Menu kontekstowe** z menu kontekstowym. Lista pokazuje jego zawartość.

| Przycisk | Działanie |
|---|---|
| **Dodaj polecenie...** | Wstawia polecenie przed zaznaczoną pozycją. Wybierz je z kategorii lub wyszukaj. |
| **Usuń** | Usuwa zaznaczoną pozycję. |
| **Przenieś w górę**, **Przenieś w dół** | Przenosi zaznaczoną pozycję. |
| **Rozpocznij grupę** | Wstawia linię oddzielającą przed zaznaczoną pozycją albo ją usuwa. |
| **Modyfikuj zaznaczenie** | Zmienia nazwę lub wygląd zaznaczonej pozycji. Zobacz [poniżej](#modify). |
| **Resetuj wszystko** | Przywraca wszystkie menu i paski narzędzi oraz usuwa Twoje własne paski. Najpierw pyta. |

Klawisz Delete także usuwa zaznaczoną pozycję, a Alt ze strzałką w górę lub w dół ją przenosi.

Możesz dodawać polecenia menu głównego, pasków narzędzi okna głównego i okien narzędzi. Polecenie, które istnieje tylko w menu kontekstowym, można dodać tylko do tego menu.

Usunięte podmenu lub listę można przywrócić tylko za pomocą polecenia **Resetuj wszystko**.

Polecenie usunięte z menu lub paska narzędzi zachowuje swój skrót klawiszowy. Aby zmienić skróty, wybierz **Klawiatura...**, co otwiera **Narzędzia > Opcje > Klawiatura**. Zobacz [Skróty klawiaturowe](shortcuts.md).

### Menu kontekstowe {#context-menus}

Lista menu kontekstowych zawiera menu edytora tekstu, kart dokumentów, rodzajów pozycji w panelu **Projekty**, panelu **Dane wyjściowe**, panelu **Lista błędów** i innych paneli, wraz z ich podmenu. Możesz dodawać, usuwać, przenosić i grupować pozycje tak jak na pasku menu. Menu kontekstowych panelu **Wątki**, etykietek narzędzi debugera i projektanta Windows Forms nie ma na liście.

Inne otwarte okno środowiska IDE pokaże zmianę po ponownym uruchomieniu albo gdy następnym razem coś w nim zmienisz.

### Nazwy i wygląd {#modify}

Zaznacz pozycję i naciśnij **Modyfikuj zaznaczenie**:

- **Nazwa...** nadaje pozycji inną nazwę. Znak `&` w nazwie wskazuje literę, która jest jej klawiszem dostępu.
- **Styl domyślny**, **Tylko tekst (zawsze)**, **Tylko tekst (w menu)** i **Obraz i tekst** określają, co jest wyświetlane. Menu ma tylko nazwę.
- **Resetuj** przywraca nazwę i wygląd.

Nie można zmienić obrazka pozycji.

## Przyciski jednego paska narzędzi {#add-or-remove-buttons}

Aby szybko zmienić jeden pasek narzędzi, kliknij strzałkę na jego końcu i wybierz **Dodaj lub usuń przyciski**. Znacznik wyboru pokazuje, co jest na pasku. Lista pozostaje otwarta, więc można zmienić kilka przycisków.

## Przenoszenie paska narzędzi {#move}

Przeciągnij pasek narzędzi za uchwyt na jego lewym końcu. Możesz go umieścić w dowolnym miejscu wiersza, także na początku, albo we własnym wierszu.

## Jeśli wszystko jest ukryte {#get-back}

Kliknij prawym przyciskiem myszy wiersz paska menu i wybierz **Dostosuj...**. Działa to także wtedy, gdy wszystkie paski narzędzi są ukryte, a wszystkie menu puste.

## Gdzie przechowywane są zmiany {#where}

Twoje zmiany znajdują się w pliku `CommandBars.xml` w [folderze ustawień](windows.md#where-layouts-are-stored). Zawiera on tylko to, co różni się od domyślnego środowiska IDE, więc późniejsza wersja może dodać własne polecenia.
