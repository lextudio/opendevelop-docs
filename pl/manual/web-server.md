---
description: Udostępniaj wersję przeglądarkową OpenDevelop z własnego adresu. Jak ją wdrożyć w Cloudflare, co musi wysyłać inny serwer i jak aktualizować.
---

# Umieszczenie wersji przeglądarkowej na własnym serwerze

[ide.opendevelop.net](web.md) dostaje nową wersję, gdy ją opublikujemy. Aby samemu decydować, kiedy się zmienia, udostępniaj wersję przeglądarkową z własnego adresu. To folder gotowych plików w repozytorium [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). Środowisko IDE działa w przeglądarce odwiedzającego, więc serwer nie potrzebuje ani .NET, ani bazy danych. Tylko [Git](web.md#git) wymaga na serwerze małego programu, który jest gotowy dla Cloudflare.

## Najpierw wybierz adres {#choose-the-address-first}

- Weź osobną nazwę hosta, na przykład `ide.example.com`, z plikami w jej katalogu głównym. Programy uruchamiane przez Twoich użytkowników mają ten sam adres co środowisko IDE, więc nie umieszczaj tam innej witryny.
- Wybierz ostateczną nazwę, zanim inni zaczną z niej korzystać. Przeglądarki przechowują projekty i ustawienia Twoich użytkowników dla jednego adresu, więc nie przenoszą się one na inny.
- Potrzebny jest HTTPS z certyfikatem, któremu ufają przeglądarki. Bez niego działa tylko `http://localhost`, do próby na własnym komputerze.

## Wdrażanie w Cloudflare {#deploy-to-cloudflare}

1. Utwórz fork repozytorium.
2. W `wrangler.jsonc` zmień `routes` na swój adres albo usuń to, aby używać adresu nadanego przez Cloudflare.
3. W panelu Cloudflare utwórz Workera ze swojego repozytorium, o nazwie `opendevelop-web`, bez polecenia budowania i z poleceniem wdrażania `npx wrangler deploy`.

Każdy push wdraża wtedy folder `site`. Można też wdrażać z komputera z Node.js 22 lub nowszym:

```bash
npm install
npx wrangler login
npm run deploy
```

Wyłącz to, co zmienia pliki po drodze, takie jak Rocket Loader i Email Address Obfuscation.

### Git i logowanie w GitHub {#github-app}

`server.js` w repozytorium przekazuje żądania Git do GitHub i odpowiada na adresy zaczynające się od `/open/`. W `wrangler.jsonc` `GITHUB_APP_ID` i `GITHUB_APP_NAME` wskazują aplikację ide.opendevelop.net, która nie działa dla Twojego adresu. Wybierz jedno:

- **Bez logowania:** usuń te dwie wartości. Wtedy każdy, kto może otworzyć Twoją witrynę, może przez nią klonować publiczne repozytoria. Prywatne repozytoria i `git push` nie działają.
- **Własna aplikacja:** wszyscy muszą się logować, a prywatne repozytoria i `git push` działają.
  1. [Zarejestruj aplikację GitHub](https://github.com/settings/apps/new) z adresem zwrotnym `https://<your address>/github/signed-in` i uprawnieniem do repozytorium **Contents: Read and write**. Pozwól instalować ją dowolnemu kontu, zostaw włączone wygasanie tokenów użytkowników i wyłącz webhook.
  2. Wstaw jej identyfikator klienta do `GITHUB_APP_ID`, a ostatnią część jej publicznego adresu do `GITHUB_APP_NAME`.
  3. Utwórz dla aplikacji klucz tajny klienta i dodaj go do Workera w panelu Cloudflare jako sekret `GITHUB_APP_SECRET`. Nigdy nie umieszczaj go w pliku repozytorium.

## Inny serwer {#use-another-server}

Każdy serwer plików statycznych działa, jeśli wysyła folder `site` z tymi nagłówkami. Są w pliku `_headers`, który czyta Cloudflare, a większość innych serwerów nie, więc wpisz je w konfiguracji swojego serwera. `/open/` i Git tam nie działają, chyba że w jakiś własny sposób uruchomisz `server.js`.

| Dla | Nagłówek | Dlaczego |
|---|---|---|
| Każdy plik | `Cross-Origin-Opener-Policy: same-origin` | Strona współdzieli pamięć ze swoimi workerami |
| Każdy plik | `Cross-Origin-Embedder-Policy: require-corp` | To samo |
| Pliki `.wasm` | `Content-Type: application/wasm` | Przeglądarka kompiluje je w trakcie pobierania |
| `parts` w folderze `v-...` | `Content-Encoding: zstd` | Te pliki są już skompresowane. Serwer nie może ich kompresować ponownie |
| `index.html` | `Cache-Control: no-cache` | Przeglądarka za każdym razem pyta o nową wersję |
| Folder `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Jego pliki nigdy się nie zmieniają. Nowa wersja ma nowy folder |

Brakujący plik musi dostać odpowiedź 404, bez ostatniego nagłówka. Inaczej przeglądarka zachowałaby tę odpowiedź.

## Sprawdzenie {#check-it}

Otwórz swój adres w Chrome lub Edge. Jeśli brakuje dwóch nagłówków `Cross-Origin`, strona informuje o tym przed rozpoczęciem dużego pobierania. Następnie otwórz przykład `Menu` i naciśnij Ctrl+F5, jak w [Wypróbuj przykład](web.md#try-a-sample). To sprawdza też zestaw .NET SDK, który przeglądarka pobiera dopiero wtedy.

## Aktualizowanie {#update}

Pobierz nowe commity repozytorium do swojego forka. Na innym serwerze najpierw skopiuj nowy folder `v-...`, a `index.html` na końcu, aby nikt nie dostał strony, której plików jeszcze tam nie ma. Pozostaw stary folder przez jakiś czas dla kart, które są jeszcze otwarte.

## Za co odpowiadasz {#what-you-are-responsible-for}

To Ty prowadzisz ten serwer, więc jego dzienniki i informacja o prywatności to Twoja sprawa. Przy Git przechodzą przez niego kod i logowanie Twoich użytkowników. [Strona o prywatności](../privacy.md#opendevelop-in-the-browser) tej witryny dotyczy tylko ide.opendevelop.net. Przeglądarki Twoich użytkowników łączą się też z nuget.org lub dodanymi przez nich źródłami pakietów, gdy przywracane są pakiety.

Licencje wszystkiego w witrynie są w jej folderze `licenses`. Pozostaw ten folder na miejscu.

Ta strona opiera się na README i plikach repozytorium. Sam nie wdrożyłem kopii.
