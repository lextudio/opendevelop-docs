---
title: 'OpenDevelop w przeglądarce, na tabletach z Androidem i na iPadzie'
description: Wypróbuj bezpłatne środowisko IDE OpenDevelop w przeglądarce Chrome lub Edge, bez instalowania czegokolwiek. Wersje na tablety z Androidem i na iPada pojawią się wkrótce. Co potrafi każda z nich i czego w niej brakuje.
---

# W przeglądarce, na tabletach z Androidem i na iPadzie {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop działa także **na stronie internetowej**: pod adresem [ide.opendevelop.net](https://ide.opendevelop.net/) jest dostępna wersja zapoznawcza następnego wydania. Wersje na **tablety z Androidem** i na **iPada** pojawią się wkrótce. Wszystkie są prawdziwym środowiskiem IDE, a nie jego mniejszą kopią: mają to samo środowisko pracy, ten sam edytor i tę samą usługę języka C# co wersja na komputer, a rysuje je [OpenAvalon](/openavalon/).

::: info Wersje na Androida i iPada nie są jeszcze dostępne
Dziś nie można ich pobrać i nie ma jeszcze daty wydania. Ta strona opisuje działanie kompilacji deweloperskich. Może się ono zmienić przed pierwszym wydaniem.
:::

## W skrócie {#at-a-glance}

| | Komputer | Przeglądarka | Tablet z Androidem | iPad |
|---|---|---|---|---|
| Stan | Wydana: [zainstaluj ją](../manual/installation.md) | Wersja zapoznawcza: [otwórz ją](https://ide.opendevelop.net/) | Wkrótce | Wkrótce |
| Wymagania | Windows, macOS na komputerze z procesorem Apple lub Ubuntu, z .NET 11 | Chrome lub Edge na komputerze | Tablet ARM64 z Androidem 11 lub nowszym | iPadOS 17 lub nowszy |
| Edycja kodu C# z uzupełnianiem i oznaczaniem błędów | Tak, także Visual Basic | Tak, także Visual Basic | Tak | Tak |
| Budowanie i przywracanie pakietów NuGet | Tak | Tak | Tak | Tak |
| Projektant WPF | Tak | Tak | Tak | Nie |
| Projektant Windows Forms | Tak | Tak | Nie | Nie |
| Uruchamianie i debugowanie programów konsolowych, WPF i Windows Forms | Tak | Tak | Tak | Tak |
| Uruchamianie i debugowanie programów ASP.NET Core | [Tak](../../manual/web-projects.md) | Nie | Tak | Tak |
| Hot Reload | [Tak](../manual/debugging.md#change-code-while-it-runs) | Nie | Nie | Nie |
| Testy jednostkowe | [Tak](../../manual/unit-testing.md) | Nie | xUnit.net v3 i MSTest | Nie |
| Publikowanie programu | [Tak](../../manual/publishing.md) | Nie | Nie wypróbowano | Nie wypróbowano |
| Git | Tak, z programem Git na Twoim komputerze i dowolnym serwerem | Tak, prawdziwy Git, z repozytoriami GitHub | Tak, prawdziwy Git | Tak, Git będący częścią aplikacji |
| Czat z agentami kodowania | [Tak](../../manual/chat.md) | Nie | Nie | Nie |
| Terminal | Tak, z powłoką Twojego systemu | Tak, z niewielkim zestawem poleceń | Tak, z powłoką Androida | Tak, z niewielkim zestawem poleceń |

## W przeglądarce {#in-the-browser}

Otwórz stronę [ide.opendevelop.net](https://ide.opendevelop.net/), a zobaczysz środowisko IDE. Nie trzeba niczego instalować, nawet .NET: zestaw .NET SDK jest dostarczany ze stroną.

- **Wypróbuj pomysł w dowolnej chwili** w nowym projekcie: programie konsolowym, oknie WPF, formularzu Windows Forms lub bibliotece, w języku C#, Visual Basic lub F#. Nie wymaga to [ani logowania, ani przygotowań](../../manual/web.md#make-a-project).
- **Ucz się C# bez konfigurowania komputera.** Osoby początkujące mogą [napisać, uruchomić i debugować pierwszy program](../../manual/web.md#learn-csharp) bez Visual Studio, bez Visual Studio Code i bez zestawu .NET SDK.
- **Kod jest otwarty,** jak w całym OpenDevelop, na licencji MIT. Każdy może pobrać [kod](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), zmienić go i uruchomić własną kopię.
- **Wszystko działa na stronie, a nie na serwerze.** Środowisko IDE, kompilatory i Twój program to kod WebAssembly w piaskownicy przeglądarki Chrome lub Edge. Serwer wysyła pliki, a gdy używasz Git, przekazuje jego żądania do GitHuba. [Niczego nie przechowuje](../../manual/web.md#open-source). Pakiety NuGet pochodzą bezpośrednio z nuget.org.
- **Wersja obejmuje całą pracę nad programem:** tworzenie, edycję, projektowanie, budowanie, uruchamianie i debugowanie.
- **Otwórz repozytorium GitHub za pomocą adresu:** `https://ide.opendevelop.net/open/<owner>/<repository>` klonuje je i otwiera jego rozwiązanie. Zatwierdzaj i wypychaj zmiany za pomocą Git. Git wymaga [zalogowania się w GitHubie](../../manual/web.md#github-sign-in); wszystko inne działa bez logowania.
- **Buduj, uruchamiaj i debuguj programy konsolowe** w językach C#, Visual Basic i F#. Działają punkty przerwania z warunkami, krokowanie, stos wywołań, zmienne i wyjątki.
- **Otwórz folder na swoim komputerze.** Zmiany są przenoszone w obu kierunkach. Pliki, których nie trzymasz w takim folderze, pozostają w przeglądarce, także po zamknięciu strony, dopóki nie wyczyścisz danych witryny.
- **Projektuj okna WPF i formularze Windows Forms** w projektach używających [OpenAvalon](/openavalon/), a program uruchamiaj i debuguj na osobnej karcie lub w osobnym oknie.

Czego brakuje: czatu, Hot Reload, polecenia `dotnet publish` i uruchamiania programów ASP.NET Core. Pliki F# mają kolory, ale nie mają uzupełniania. Firefox i Safari nie są obsługiwane. Pierwsza wizyta wymaga pobrania dużej ilości danych, a zestaw SDK jest pobierany po otwarciu projektu; przeglądarka zachowuje jedno i drugie do następnej wizyty.

Strona podręcznika [OpenDevelop w przeglądarce](../../manual/web.md) wyjaśnia, jak zacząć, jakie projekty można uruchamiać i gdzie są Twoje pliki. Aby samodzielnie decydować o tym, kiedy wersja się zmienia, [umieść wersję przeglądarkową na własnym serwerze](../../manual/web-server.md).

## Na tablecie z Androidem {#on-an-android-tablet}

- **Edytuj i buduj** projekty C# na samym tablecie, z pakietami NuGet. Budowanie nie wymaga komputera ani serwera.
- **Projektuj okna WPF** dotykiem: przeciągnij kontrolkę z przybornika, przesuń ją i zmień jej właściwości.
- **Uruchamiaj i debuguj** programy konsolowe, WPF, Windows Forms i ASP.NET Core oraz testy jednostkowe xUnit.net v3 i MSTest. Program z oknami zasłania środowisko IDE, gdy działa.
- **Używaj prawdziwego Git** w środowisku IDE i w terminalu.
- **Używaj terminala** z rzędem klawiszy takich jak Esc, Tab i Ctrl, których brakuje na klawiaturze ekranowej.

Brakuje projektanta Windows Forms, projektów F#, Hot Reload, czatu oraz C# Interactive i F# Interactive.

Ta część dotyczy środowiska IDE na tablecie. Informacje o tworzeniu aplikacji **dla** Androida w środowisku IDE na komputerze zawiera strona [Aplikacje dla systemów Android i iOS](../../features/mobile.md).

## Na iPadzie {#on-the-ipad}

- **Edytuj, buduj i uruchamiaj** programy konsolowe, WPF, Windows Forms i ASP.NET Core na samym iPadzie. Pakiety NuGet działają, a budowanie nie wymaga komputera ani serwera.
- **Debuguj je** za pomocą punktów przerwania, krokowania, stosu wywołań i zmiennych. Program z oknami otwiera się w osobnym oknie obok środowiska IDE.
- **Używaj Git** w środowisku IDE i w terminalu. Git jest częścią aplikacji.
- **Otwieraj foldery z aplikacji Pliki** i zmieniaj znajdujące się tam pliki.
- **Edytuj XAML** z uzupełnianiem.

Na iPadzie wszystko musi działać w jednej aplikacji. Dlatego nie ma projektantów, projektów F#, testów jednostkowych, Hot Reload ani czatu i nie można instalować dodatków.

## Co wypróbowano {#what-was-tried}

Kompilacje deweloperskie dla Androida działały w emulatorze, jeszcze nie na prawdziwym tablecie, a kompilacje na iPada na jednym iPadzie z systemem iPadOS 17. Są to wyniki deweloperów; na potrzeby tej strony nie używano tych dwóch wersji. Publiczną witrynę wersji przeglądarkowej wypróbowano na komputerze Mac z procesorem Apple, w przeglądarce opartej na Chromium: zbudowano, uruchomiono i debugowano programy konsolowe i WPF w języku C# oraz zaprojektowano jeden formularz w C# i jeden w Visual Basic.
