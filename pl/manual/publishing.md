# Publikowanie programu

Gdy program jest gotowy dla innych, OpenDevelop potrafi utworzyć to, co instalują: obraz dysku dla macOS, pakiet dla Windows lub Linux, aplikację na Androida albo folder dla serwera WWW.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Opublikuj aplikację OpenAvalon](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Co można utworzyć {#formats}

| Wynik | Dla | Tworzony w |
|---|---|---|
| Obraz dysku (`.dmg`) lub aplikacja (`.app`, także jako `.zip`) | macOS | macOS |
| Pakiet (`.msix`) | Windows i Microsoft Store | Windows |
| Pakiet (`.deb`) | Debian i Ubuntu | Linux lub macOS |
| Pakiet aplikacji (`.aab`) lub plik do bezpośredniej instalacji (`.apk`) | Android i Google Play | Dowolny system |
| Folder dla serwera WWW | Przeglądarki | Dowolny system |

Polecenie jest dostępne dla programów używających OpenAvalon, dla programów Uno Platform na komputery oraz dla projektów na Androida i przeglądarkę. Pakiety dla Windows i Linux wymagają `OpenAvalon.Sdk` 12.0.0-preview.236 lub nowszego.

Inne programy z oknami dostają tylko formaty dla macOS i tylko wtedy, gdy są przeznaczone dla zwykłej platformy, takiej jak `net10.0`. Projekt dla WPF lub Windows Forms firmy Microsoft, z platformą docelową taką jak `net10.0-windows`, nie ma tego polecenia: użyj `dotnet publish` w [Terminalu](terminal.md). Projekt ASP.NET Core ma [**Publikuj do folderu...**](web-projects.md#publish).

## Publikowanie {#publish}

1. W panelu **Projekty** kliknij projekt prawym przyciskiem myszy i wybierz **Publikuj…**.
2. **Co utworzyć:** wybierz wynik. To, czego nie można utworzyć na Twoim komputerze, jest szare, z podaną przyczyną.
3. **Informacje o aplikacji:** podaj nazwę, identyfikator aplikacji, na przykład `com.example.notes`, i wersję. Dla `.deb` podaj też **Opiekuna pakietu** w postaci `Name <name@example.com>`. Może to przeczytać każdy, kto otrzyma pakiet. Te wartości są zapisywane w pliku projektu.
4. **Opcje:** wybierz procesor i [podpis](#signing). Te wybory należą do Ciebie i nie zmieniają projektu.
5. Wybierz **Folder na wynik** i rozpocznij. Starszy wynik w tym folderze jest zachowywany.
6. Ostatnia strona wymienia kroki wraz ze znacznikiem i czasem każdego. Po zakończeniu **Pokaż w folderze** otwiera folder.

Jeśli się nie powiedzie, panel **Dane wyjściowe** pokazuje dlaczego.

Ostatnia strona pokazuje też polecenie: to jedno `dotnet publish` z właściwościami. Skopiuj je, aby zrobić to samo w skrypcie lub w CI. Haseł w nim nie ma.

W macOS **Dostosuj…** tworzy w projekcie pliki, takie jak `Platforms/macOS/Info.plist`, w których można dodać więcej informacji. Od tego momentu są używane.

## Czy potrzebny jest podpis? {#signing}

Podpis mówi systemowi, kto stworzył program. Do pierwszego testu można obejść się bez własnego:

| Dla | Bez własnego podpisu | Z nim |
|---|---|---|
| macOS | macOS początkowo blokuje pobrany plik. Użytkownicy zezwalają na to w **System Settings > Privacy & Security** | Otwiera się normalnie, po sprawdzeniu przez Apple |
| Windows | Microsoft Store przyjmuje pakiet i sam go podpisuje. Poza Store Windows go nie instaluje | Windows instaluje go tam, gdzie certyfikat jest zaufany |
| Linux | Pakiet `.deb` nie jest podpisywany | |
| Android | Klucz testowy, tylko do prób | Google Play go przyjmuje |

Klucze i certyfikaty należą do Ciebie, a nie do projektu. Są w **Narzędzia > Opcje > Narzędzia**, na stronie dla każdego rodzaju. Hasła są przechowywane w magazynie sekretów systemu. Komputer Linux bez takiego magazynu pyta o hasło za każdym razem.

### macOS {#macos}

Potrzebujesz płatnego członkostwa w Apple Developer Program i klucza App Store Connect. Wybierz **Dodaj zespół** obok **Podpis** i wykonaj kroki. Klucz wymaga dostępu **Admin**, a Apple oferuje jego plik tylko raz, więc przechowuj go w bezpiecznym miejscu. OpenDevelop przechowuje go w pęku kluczy komputera Mac. To nie jest logowanie przez Xcode, którego używają [aplikacje na iOS](ios-apps.md#sign-the-app).

Jeśli Twój Mac nie ma jeszcze certyfikatu **Developer ID Application**, OpenDevelop prowadzi Cię przez wniosek o niego. Następnie podpisuje program, wysyła go do Apple do sprawdzenia i dołącza odpowiedź do wyniku.

Kroki na ostatniej stronie to podpisywanie, tworzenie obrazu dysku, wysyłanie go do Apple, czekanie na sprawdzenie Apple i dołączanie odpowiedzi. Podczas podpisywania liczy pliki, na przykład „60 / 87”. Sprawdzenie Apple zwykle trwa kilka minut, czasem dłużej.

- Jeśli macOS prosi o hasło do pęku kluczy, wybierz **Always Allow**. W przeciwnym razie będzie pytać ponownie dla każdego pliku.
- macOS nie może podpisać aplikacji, która obok programu, w `Contents/MacOS`, ma folder z kropką w nazwie. OpenDevelop mówi o tym na początku. Takie foldery powinny znajdować się w `Contents/Resources`.

Dla już zbudowanej aplikacji użyj **Narzędzia > Podpisz aplikację na Maca…**. Działa na kopii i nie zmienia samej aplikacji.

### Windows {#windows}

**Podpisywanie Windows** wymienia Twoje certyfikaty do podpisywania kodu. Jeśli klucz jest na tokenie podpisu, okno tokenu może poprosić o jego PIN.

**Utwórz certyfikat testowy…** tworzy certyfikat ważny przez rok. OpenDevelop przechowuje go w pliku, a nie w magazynie certyfikatów Windows. Windows instaluje podpisany nim pakiet tylko na komputerach, na których certyfikat jest zaufany: wybierz **Zapisz certyfikat…**, przenieś tam plik i sam mu zaufaj. OpenDevelop tego nie robi.

Dla Microsoft Store wybierz **Bez podpisu, dla Microsoft Store** i podaj **Wydawcę** pokazywanego przez Partner Center.

### Android {#android}

**Podpisywanie Android** zawiera Twoje klucze. **Dodaj klucz Android…** tworzy nowy lub bierze go z pliku.

::: warning Zachowaj kopię klucza
Każda aktualizacja aplikacji wymaga tego samego klucza co przedtem. Jeśli utracisz klucz lub jego hasło, możesz nie móc zaktualizować aplikacji. Użyj **Zapisz kopię…**.
:::

Usunięcie klucza z listy nie usuwa jego pliku.

## Co wypróbowano {#what-was-tried}

Programiści wypróbowali następujące rzeczy przed wydaniem 6.0.0:

| Wynik | Co wypróbowano |
|---|---|
| `.msix` | Utworzony kreatorem w Windows x64, niepodpisany. Program w nim się uruchamia; pakietu nie instalowano |
| `.deb` | Utworzony kreatorem w Ubuntu 26.04 na ARM64, a jego zawartość sprawdzono. Program się uruchamia. Instalacji za pomocą `apt` nie wypróbowano |
| `.app` i `.zip` | Utworzone w macOS tym samym poleceniem, bez certyfikatu. Programu nie uruchomiono |
| `.apk` | Podpisany kluczem utworzonym przez OpenDevelop i sprawdzony narzędziem `apksigner` firmy Google. Nie instalowano |
| `.dmg`, `.aab`, folder dla serwera WWW | Nie wypróbowano |
| Strony kluczy dla Android i Windows | Dodawanie, zapisywanie i usuwanie klucza Android w Windows i Ubuntu |

Podpisywanie prawdziwym certyfikatem Apple wypróbowano raz w **Podpisz aplikację na Maca**. Certyfikat zadziałał, ale macOS odrzucił aplikację, ponieważ miała obok programu folder z kropką w nazwie. Sprawdzenia Apple nie wypróbowano z tego okna ani z **Publikuj…**.
