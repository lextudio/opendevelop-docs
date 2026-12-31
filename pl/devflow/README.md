# DevFlow

DevFlow pozwala programowi lub skryptowi przyglądać się działającej aplikacji klasycznej i obsługiwać ją: odczytywać drzewo jej kontrolek, robić zrzuty ekranu, klikać, pisać i wywoływać funkcje, które aplikacja udostępnia w tym celu. OpenDevelop używa go do testowania samego siebie i może on robić to samo dla Twojej aplikacji.

## Jak to działa {#how-it-works}

Aplikacja zawierająca **agenta** DevFlow uruchamia na komputerze lokalnym mały serwer WWW. Serwer odpowiada na żądania HTTP w formacie JSON. Może z niego korzystać wszystko, co potrafi wysyłać żądania HTTP: skrypt powłoki, test lub asystent programowania AI. Serwer nasłuchuje na `localhost`; nie ma być dostępny z innych komputerów.

Części są następujące:

| Część | Zadanie |
|---|---|
| Agent | Pakiet NuGet, który dodajesz do aplikacji. Zawiera serwer WWW i zna Twoją platformę interfejsu użytkownika. |
| Interfejs API HTTP | Żądania obsługiwane przez agenta. Zobacz [Interfejs API HTTP](http-api.md). |
| Akcje niestandardowe | Funkcje w Twoim kodzie oznaczone tak, aby wywołujący mógł je wywołać według nazwy. |
| Sterownik | Biblioteka kliencka .NET dla interfejsu API HTTP. |
| Narzędzia wiersza polecenia | Polecenie `devflow`, które opakowuje interfejs API. Każda platforma interfejsu użytkownika ma własne narzędzie. |
| Inspektor i broker | Widok działającej aplikacji w przeglądarce oraz usługa w tle, która znajduje agentów na komputerze. |

Strony informują przy każdym żądaniu, czy zostało na ich potrzeby wykonane. Narzędzi wiersza polecenia, inspektora i brokera w ogóle nie wypróbowano.

## Agenci {#the-agents}

Dla każdej platformy interfejsu użytkownika istnieje jeden pakiet agenta. Kod źródłowy znajduje się w [repozytorium ui-labs](https://github.com/lextudio/ui-labs).

| Pakiet | Przeznaczenie |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform i WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Wszystkie obsługują te same żądania, więc skrypt, który działa z jednym, działa też z pozostałymi.

## Dokąd dalej {#where-to-go-next}

- [Dodawanie DevFlow do aplikacji](add-to-your-app.md): pakiet, trzy wiersze kodu i pierwsze żądanie.
- [Interfejs API HTTP](http-api.md): wszystkie żądania oraz dzierżawa, której wywołujący potrzebuje, zanim cokolwiek zmieni.
- [Automatyzacja OpenDevelop](opendevelop.md): uruchom środowisko IDE dla skryptu i korzystaj z udostępnianych przez nie akcji.
