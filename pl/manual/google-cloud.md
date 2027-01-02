# Google Cloud

Dodatek Google Cloud pokazuje stan narzędzia wiersza polecenia Google Cloud (`gcloud`), wymienia Twoje usługi Cloud Run i ich dzienniki oraz wdraża projekt w Cloud Run. Jest interfejsem dla `gcloud`: nie zawiera go i nigdy nie prosi o hasło ani token ani ich nie przechowuje.

> **Nowość, wersja zapoznawcza.** Dodatek jest częścią wydania `v6.0.2` repozytorium [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) i działa z OpenDevelop 6.0.0 i nowszymi. Zainstaluj go z **Menedżera dodatków**, jak opisuje strona [Dodatkowe dodatki](extra-addins.md).

## Czego potrzebujesz najpierw {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). Dodatek szuka `gcloud` w `PATH` i w zwykłych folderach instalacyjnych.
- Projektu Google Cloud z włączonym rozliczaniem, aby wyświetlać lub wdrażać usługi. Cloud Run to usługa płatna, nawet gdy użycie mieści się w bezpłatnym limicie.
- Do wdrażania włączonego w tym projekcie **Cloud Run Admin API** oraz projektu otwartego jako zaufany folder.

## Wskaż OpenDevelop, gdzie jest gcloud {#tell-opendevelop-where-gcloud-is}

Jeśli `gcloud` zainstalowano tam, gdzie dodatek nie szuka, wskaż go w obszarze **Narzędzia > Opcje > Narzędzia > Google Cloud**. Strona pokazuje, co znajduje wyszukiwanie automatyczne. Pozostaw pole puste, aby tego użyć. Wskazany plik jest używany jako jedyny: jeśli nie istnieje, okno Google Cloud o tym informuje, zamiast użyć innego `gcloud`.

## Przeglądanie usług {#look-at-your-services}

W OpenDevelop 6.0.2 i starszych wersjach okno może przy pierwszym otwarciu pokazać nieaktualną wskazówkę. OpenDevelop 6.0.3 to poprawia.

1. Wybierz polecenie **Narzędzia > Google Cloud...**. Okno pokazuje wersję `gcloud`, konto, projekt, region i to, czy istnieją domyślne poświadczenia aplikacji (Application Default Credentials).
2. Jeśli nie ma konta, wybierz **Zaloguj się (gcloud)...**. Uruchamia to `gcloud auth login` w panelu **Terminal**, a Ty logujesz się w przeglądarce, tak jak prosi `gcloud`.
3. Lista pokazuje usługi Cloud Run projektu. Zaznacz jedną, aby zobaczyć jej adres URL, gotowość i najnowszą wersję, użyj **Dzienniki**, aby wypisać jej najnowsze wiersze dziennika w oknie **Dane wyjściowe**, albo **Kopiuj URL**.

Gdy `gcloud` zgłasza błąd, na przykład brak uprawnień lub niewłączony interfejs API, okno pokazuje jego komunikat na dole.

## Wdrażanie projektu {#deploy-a-project}

Zaznacz projekt w panelu **Projekty** i wybierz polecenie **Narzędzia > Wdróż w Cloud Run...**. Dodatek pyta o nazwę usługi i region, pokazuje dokładne polecenie `gcloud run deploy` i po potwierdzeniu uruchamia je w panelu **Terminal**. Odpowiedz tam na pytania samego `gcloud`, na przykład czy zezwolić na nieuwierzytelnione żądania. Dodatek nie widzi wyniku: potem wybierz **Odśwież** w oknie Google Cloud.

Jest też szablon projektu **Cloud Run Web** dla minimalnego interfejsu API ASP.NET Core, który nasłuchuje na porcie podanym przez Cloud Run.

## Co wypróbowano {#what-was-tried}

Okno, listę usług, dzienniki i wiersz błędu wypróbowano w OpenDevelop 6.0 w systemie macOS z zastępnikiem `gcloud`, który daje stałe odpowiedzi. Przetwarzanie prawdziwych danych wyjściowych `gcloud` 596.0.0 sprawdzono z prawdziwym `gcloud` zalogowanym do projektu, a prawdziwą usługę Cloud Run wyświetlono i odczytano jej dzienniki tymi samymi poleceniami. **Wdróż w Cloud Run...** nie uruchomiono ze środowiska IDE w Google Cloud. Systemów Windows i Linux nie wypróbowano.
