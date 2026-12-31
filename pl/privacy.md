# Prywatność

Ta strona dotyczy witryny [opendevelop.net](https://opendevelop.net), którą prowadzi LeXtudio Inc. Nie dotyczy instalowanego programu OpenDevelop. Ostatnia zmiana: 26 grudnia 2026 roku.

## Google Analytics, tylko jeśli wyrazisz zgodę {#google-analytics-only-if-you-accept}

Chcielibyśmy wiedzieć, które strony są czytane, aby móc je ulepszać. Witryna używa w tym celu Google Analytics, przez Google Tag Manager, ale dopiero po wybraniu **Zaakceptuj**. Wcześniej, a także po wybraniu **Odrzuć**, Twoja przeglądarka nie łączy się z Google w związku z tą witryną, a witryna nie ustawia plików cookie.

Jeśli wyrazisz zgodę:

- Google otrzymuje otwierane przez Ciebie strony, jak daleko przewijasz oraz wybierane linki i pobrania, wraz z rodzajem przeglądarki i urządzenia, przybliżoną lokalizacją i adresem IP.
- Twoja przeglądarka przechowuje pliki cookie `_ga` i `_ga_4NTTFFSEWG` do dwóch lat. Łączą one wizyty z tej samej przeglądarki.
- Google może przetwarzać dane w Stanach Zjednoczonych i innych krajach. Zobacz, [jak Google wykorzystuje te dane](https://policies.google.com/technologies/partner-sites).

Widzimy statystyki, nie Twoje imię.

## Zmiana wyboru {#change-your-choice}

Możesz zmienić swój wybór w każdej chwili: <CookieSettings />. Jeśli wybierzesz **Odrzuć** po wcześniejszym wyrażeniu zgody, witryna zatrzymuje Google Analytics i usuwa jego pliki cookie.

Twoja przeglądarka pamięta wybór w swojej pamięci lokalnej. Nie jest on do nas wysyłany. Jeśli usuniesz dane tej witryny w przeglądarce, witryna zapyta ponownie.

## Cloudflare {#cloudflare}

Tę witrynę dostarcza Cloudflare. Jak każdy serwer WWW otrzymuje Twój adres IP i adres żądanej strony. Zobacz [politykę prywatności Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop w przeglądarce {#opendevelop-in-the-browser}

Wersja przeglądarkowa działa w Twojej przeglądarce pod adresem [ide.opendevelop.net](https://ide.opendevelop.net/). Środowisko IDE działa w Twojej przeglądarce i nie wysyła do nas Twojego kodu. Tylko gdy używasz Git z GitHub, to, co klonujesz i wypychasz, przechodzi przez nasz serwer. Ta sekcja dotyczy tylko tego adresu. Jeśli używasz wersji przeglądarkowej na [cudzym serwerze](manual/web-server.md), zapytaj jego prowadzących.

- Twoje pliki, ustawienia i przywracane pakiety pozostają w tej przeglądarce, w magazynie, który przechowuje ona dla tego adresu. Jeśli otworzysz folder na komputerze, OpenDevelop czyta i zmienia w nim pliki, po tym jak przeglądarka Cię o to zapyta.
- Gdy dokument ma niezapisane zmiany, przeglądarka przechowuje kopię jego tekstu w tym samym magazynie, z nazwami otwartego rozwiązania i plików oraz położeniem kursora. Kopia znika po zapisaniu lub zamknięciu dokumentu. Tekst, którego nie dało się przywrócić po awarii, pozostaje, dopóki go nie usuniesz.
- Cloudflare dostarcza tę stronę, tak jak tę witrynę.
- Gdy klonujesz, ściągasz lub wypychasz, przeglądarka wysyła żądania Git do ide.opendevelop.net, a mały program tam, działający w Cloudflare, przekazuje je do GitHub. GitHub nie odpowiada bezpośrednio stronom innych witryn. Nazwy repozytoriów, ich zawartość i Twoje zalogowanie przechodzą przez ten program. Sam program nie ma kodu, który by je przechowywał lub rejestrował. Działa jednak w Cloudflare, który może prowadzić dzienniki żądań, z Twoim adresem IP i nazwami repozytoriów: zobacz [politykę prywatności Cloudflare](https://www.cloudflare.com/privacypolicy/). Możesz przeczytać [jego kod](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Logujesz się na własnej stronie GitHub, za pomocą aplikacji GitHub **OpenDevelop Web**, więc nigdy nie otrzymujemy Twojego hasła. GitHub daje stronie klucz najwyżej na osiem godzin. Jest on tylko w pamięci strony i znika, gdy ją zamkniesz lub przeładujesz. W ustawieniach GitHub możesz w każdej chwili cofnąć pozwolenie. Zobacz [oświadczenie o prywatności GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Po zalogowaniu przeglądarka otrzymuje Twoją nazwę, zdjęcie i listę repozytoriów bezpośrednio z GitHub.
- Bez Git nie potrzebujesz logowania i nic z tego się nie dzieje.
- Gdy przywracasz lub wyszukujesz pakiety, przeglądarka łączy się z nuget.org i każdym innym dodanym przez Ciebie źródłem pakietów. Otrzymują one Twój adres IP i nazwy pakietów. Zobacz [oświadczenie o prywatności firmy Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) dotyczące nuget.org.
- Uruchomiony przez Ciebie program może sam łączyć się z innymi serwerami.
- W wersji przeglądarkowej nie ma Google Analytics. Jeśli wyraziłeś na nie zgodę na opendevelop.net, przeglądarka wysyła jego dwa pliki cookie także do ide.opendevelop.net; nie używamy ich tam.

Aby usunąć wszystko, usuń dane ide.opendevelop.net w przeglądarce. Pliki w folderach na komputerze pozostają.

## Pytania {#questions}

Otwórz zgłoszenie w [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Zgłoszenia są publiczne, więc nie zapisuj w nich danych osobowych.
