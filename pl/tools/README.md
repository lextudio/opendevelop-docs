---
title: 'Narzędzia OpenDevelop: samodzielne aplikacje zbudowane na środowisku IDE'
description: OpenWharf, OpenDecompile i OpenProbe to aplikacje o jednym przeznaczeniu, które uruchamiają jedno rozszerzenie OpenDevelop bez środowiska IDE. Ta strona mówi, czym jest każda z nich i w jakim jest stanie.
---

# Samodzielne narzędzia {#standalone-tools}

OpenWharf, OpenDecompile i OpenProbe to małe aplikacje, każda do jednego zadania. Każda to dodatek OpenDevelop, który wczytuje się też w środowisku IDE, uruchamiany samodzielnie, z własną nazwą i ikoną i tylko z potrzebnymi oknami. Nie potrzebujesz środowiska IDE, a aplikacje nie dzielą z nim ustawień.

| Aplikacja | Do czego służy |
|---|---|
| [OpenWharf](openwharf.md) | Zarządzanie kontenerami, obrazami, woluminami i sieciami oraz edytowanie plików Dockerfile i Compose |
| [OpenDecompile](opendecompile.md) | Otwieranie zestawów .NET i czytanie ich jako C#, jak w ILSpy |
| [OpenProbe](openprobe.md) | Profilowanie programu .NET, tworzenie migawek sterty i zrzutów pamięci oraz otwieranie zarejestrowanych danych |

## Stan tych aplikacji {#state-of-these-apps}

Te aplikacje są nowe i uruchamiałem je tylko lokalnie:

- Zbudowano je i wypróbowano tylko w macOS z procesorem Apple silicon. Windows i Linux nie wypróbowano.
- Żadne wydanie ich jeszcze nie buduje i nie ma nic do pobrania. Ta strona o tym poinformuje, gdy się to zmieni.
- Kompilacja ma po rozpakowaniu około 180–200 MB, ponieważ każda aplikacja zawiera własne środowisko uruchomieniowe .NET. Po spakowaniu to około 50 MB.

Te same funkcje są w OpenDevelop 6.0 jako dodatki. Opisują je tam strony [Podświetlanie i uzupełnianie Dockerfile](../manual/dockerfile.md), [Używanie OpenDevelop zamiast ILSpy](../manual/ilspy.md) i [Dodatkowe dodatki](../manual/extra-addins.md).

## Jak powstają {#how-they-are-made}

Aplikacja tego rodzaju to okno OpenDevelop i mechanizm ładowania dodatków z plikiem produktu, który podaje nazwę aplikacji, jej ikonę i pokazywane części środowiska IDE. Funkcje pochodzą z rozszerzenia, tego samego, które wczytuje środowisko IDE. Projekt opisuje [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) i jest on eksperymentalny. Okno O programie każdej aplikacji podaje OpenDevelop jako jej hosta.
