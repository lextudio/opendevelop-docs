# Projektant .NET MAUI

Projektant .NET MAUI pokazuje stronę MAUI jako obraz, który można zmieniać, w macOS, Windows i Linux.

> **Nowość, wersja zapoznawcza.** Dodatek jest częścią wydania `v6.0.2` repozytorium [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) i działa z OpenDevelop 6.0.0 i nowszymi. Zainstaluj go z **Menedżera dodatków**, jak opisuje strona [Dodatkowe dodatki](extra-addins.md). Programy rysujące strony to osobne programy na licencji GPL 3.0; pakiet podaje, gdzie jest ich kod źródłowy.

## Czego potrzebujesz {#what-you-need}

- **macOS:** nic więcej.
- **Windows:** [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 lub nowszy.

Bez Windows App Runtime lub GTK można edytować XAML strony, ale nie jest ona rysowana.

## Projektowanie strony {#design-a-page}

Otwórz plik `.xaml` strony MAUI i wybierz widok **Projekt**.

- Kliknij element, aby go zaznaczyć. Panel **Właściwości** i konspekt dokumentu (**Document Outline**) podążają za zaznaczeniem.
- Przeciągnij element z **Przybornika** na stronę.
- Przeciągnij element, aby go przesunąć. Przeciągnij uchwyt, aby zmienić jego rozmiar. W układzie stosu przesunięcie zmienia kolejność.
- Usuwanie, wycinanie, kopiowanie, wklejanie i cofanie działają z klawiatury i z menu kontekstowego.
- Kliknij tekst dwukrotnie, aby zmienić go w miejscu.
- Lista nad obrazem zawiera rozmiary telefonu, tabletu i komputera oraz motyw jasny i ciemny.

Każda zmiana jest zapisywana w XAML strony.

## Znane problemy {#known-issues}

- Gdy obraz i XAML są obok siebie, XAML pokazuje zmianę dopiero po kliknięciu w nim. Zmiana nie ginie.
- XAML w MAUI nie ma uzupełniania.
- Podglądy w emulatorze Androida i iOS Simulator nie są dołączone.
- Na dwóch ekranach o różnej skali obraz na jednym z nich może wyglądać nieostro.

## Co wypróbowano {#what-was-tried}

Programiści zainstalowali dodatek za pomocą Menedżera dodatków w OpenDevelop 6.0.2 w systemie Ubuntu (ARM64). Strona została narysowana przez GTK, zaznaczono przycisk, zmieniono jego tekst i zapisano plik. W Windows za pomocą myszy zaznaczali, przesuwali i zmieniali rozmiar przycisku oraz cofali zmiany, w kompilacji sprzed samego wydania. W macOS wypróbowali wcześniejszą kompilację w OpenDevelop 6.0.1. Nie wypróbowałem tego dodatku.
