# Automatyzacja OpenDevelop

OpenDevelop zawiera agenta DevFlow. Skrypt może uruchomić środowisko IDE, otworzyć projekt, zbudować go i odczytać wynik. Dokumentacja OpenDevelop korzysta z tego, aby robić zrzuty ekranu i sprawdzać, czy istnieje każde polecenie menu i każdy skrót wymieniony w podręczniku. Skrypty znajdują się w folderze `tests` [repozytorium dokumentacji](https://github.com/lextudio/opendevelop-docs).

## Uruchamianie środowiska IDE dla skryptu {#start-the-ide-for-a-script}

Uruchom program z tymi ustawieniami:

| Ustawienie | Po co |
|---|---|
| Zmienna środowiskowa `DEVFLOW_AGENT_PORT=<port>` | Port agenta. Domyślnie 9299. |
| Zmienna środowiskowa `OD_TEST_MODE=1` | Pomija ekran powitalny i pytania przy pierwszym uruchomieniu. |
| Argument `-configdir:<folder>` | Nowy folder na ustawienia, dzięki czemu Twoje własne ustawienia nie są ani odczytywane, ani zmieniane. |
| Argument `-addindir:<folder>` | Wczytuje jeszcze jeden dodatek z folderu. Opcjonalny. |

Wybierz wolny port, poczekaj, aż agent odpowie na `GET /api/v1/agent/status`, i poczekaj jeszcze kilka sekund: żądanie wysłane w trakcie uruchamiania może zablokować środowisko IDE.

## Akcje środowiska IDE {#actions-of-the-ide}

Środowisko IDE udostępnia ponad 500 akcji niestandardowych. `GET /api/v1/invoke/actions` zwraca ich listę. Ich nazwy zaczynają się od `od.`. Oto niektóre z użytych na tych stronach:

| Akcja | Działanie |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Otwiera okno Nowy projekt oraz wypełnia je i zatwierdza. |
| `od.open-solution`, `od.open-file` | Otwiera rozwiązanie i plik. |
| `od.build-solution` | Buduje i zwraca błędy. |
| `od.run-project`, `od.run-output` | Uruchamia projekt startowy i odczytuje jego dane wyjściowe w konsoli. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Debugowanie. |
| `od.menu.describe-path` | Zwraca listę elementów menu w ścieżce drzewa dodatków, takiej jak `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Panel Testy jednostkowe. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Obsługa projektantów wizualnych. |

Akcję wywołuje się za pomocą `POST /api/v1/invoke/actions/<name>` z treścią `{"args":[...]}`. W odpowiedzi sprawdź `success` i `returnValue`; brak komunikatu nie oznacza powodzenia.

Drzewo okien i kontrolek środowiska IDE jest dostępne pod `GET /api/v1/ui/tree`. Jego granice są względne wobec zawartości okna. Menu i inne okienka wyskakujące to osobne węzły typu `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` robi zdjęcie okna o danym identyfikatorze. W systemie macOS pokazuje tylko okna samego programu, a przy zablokowanym ekranie obrazy są puste.

## Dzierżawa w środowisku IDE {#the-lease-in-the-ide}

Środowisko IDE wymaga dzierżawy tak jak każdy inny agent: żądanie zmieniające bez posiadanej dzierżawy otrzymuje odpowiedź „Another DevFlow session is driving this app”, nawet gdy nikt inny jej nie ma. Zobacz [Interfejs API HTTP](http-api.md#lease). Środowisko IDE wyłącza to sprawdzanie tylko wtedy, gdy uruchamia się z `OD_TEST_MODE=1`, czego używają skrypty dokumentacji, więc nigdy nie zajmują dzierżawy. Bez tej zmiennej najpierw zajmij dzierżawę.
