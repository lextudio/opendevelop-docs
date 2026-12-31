# Zakładki

Zakładka oznacza wiersz, do którego chcesz wrócić. Panel **Zakładki** wymienia wszystkie, a jego przyciski przeskakują od jednej do następnej.

Te kroki wypróbowano w systemie macOS w OpenDevelop 5.9.8 z przykładem TipCalculator ze strony [Twój pierwszy program OpenAvalon](../ui-framework/first-program.md). Tam, gdzie tekst mówi 6.0, wypróbowałem je ponownie w testowej wersji 6.0.0.

## Ustawianie zakładki {#set-a-bookmark}

Umieść kursor w wierszu i naciśnij Ctrl+M albo wybierz **Szukaj > Przełącz zakładkę**. Na marginesie po lewej stronie numeru wiersza pojawi się ikona zakładki. Aby ją usunąć, ponownie naciśnij Ctrl+M w tym samym wierszu.

![Dwie zakładki w pliku Tip.cs i panel Zakładki](../../manual/images/bookmarks.png)

W teście ustawiono zakładki w wierszach 10 i 21 pliku `Tip.cs` klawiszami Ctrl+M. Ikona pojawiła się w wierszu 10, a panel **Zakładki** wymienił `Tip.cs @line 10` i `Tip.cs @line 21`.

## Panel Zakładki {#the-bookmarks-pad}

Panel otwiera się z pozycji **Narzędzia** menu Okna. Jego pasek narzędzi ma pięć przycisków, od lewej:

| Przycisk | Działanie |
|---|---|
| Ustaw/usuń zakładkę w bieżącym wierszu | To samo co Ctrl+M. |
| Przejdź do poprzedniej zakładki | Przenosi kursor do poprzedniej zakładki. |
| Przejdź do następnej zakładki | Przenosi kursor do następnej zakładki. |
| Usuń zakładkę | Usuwa zaznaczoną zakładkę. |
| Usuń wszystkie zakładki we wszystkich buforach | Usuwa wszystkie zakładki we wszystkich otwartych plikach. |

Gdy kursor był w wierszu 1, **Przejdź do następnej zakładki** przeniosło go do wiersza 10, a potem do wiersza 21, a **Przejdź do poprzedniej zakładki** przeniosło go z powrotem do wiersza 10. Pasek stanu pokazywał wiersz. **Usuń zakładkę** usunęło zaznaczoną zakładkę i zachowało drugą. **Usuń wszystkie zakładki we wszystkich buforach** opróżniło listę. Ctrl+M w wierszu, który ma już zakładkę, usunęło ją.

Gdy w 6.0 dodałem trzy wiersze na początku pliku, ikona na marginesie przesunęła się w dół razem ze swoim wierszem. Panel **Zakładki** nadążył: zakładki, które były w wierszach 12 i 21, po edycji widniały jako `@line 15` i `@line 24`. W 5.9.8 panel zachowywał stare numery wierszy. W teście panel wymieniał najpierw późniejszy wiersz, `@line 21` przed `@line 12` i `@line 24` przed `@line 15`. Po takiej edycji nie wypróbowano dwukrotnego kliknięcia pozycji w panelu.

Menu **Szukaj** ma te same polecenia: **Przełącz zakładkę**, **Poprzednia zakładka**, **Następna zakładka** i **Usuń wszystkie zakładki**. Menu pokazuje Ctrl+przecinek i Ctrl+kropka dla poprzedniej i następnej zakładki. W 6.0 wysłałem z narzędzia testowego dwa razy Ctrl+kropka i raz Ctrl+przecinek jako naciśnięcia klawiszy, mając kursor w wierszu z zakładką i inną zakładką poniżej. Kursor nie przeszedł do drugiej zakładki; w pliku zostały wpisane znaki `.` i `,`. Nie potrafię powiedzieć, czy klawisze działają na prawdziwej klawiaturze, ponieważ narzędzie testowe może nie wysyłać ich tak, jak robi to klawiatura.
