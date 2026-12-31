# OpenDecompile {#opendecompile}

OpenDecompile otwiera zestawy .NET i pokazuje je jako C#. To sam dodatek dekompilatora z OpenDevelop, bez środowiska IDE. Najpierw przeczytaj [Samodzielne narzędzia](README.md), aby wiedzieć, w jakim jest stanie: zbudowano go i wypróbowano tylko w macOS z procesorem Apple silicon i jeszcze nic nie można pobrać. Ikona pochodzi z [Project Roma](https://github.com/lextudio/project-roma), który jest na licencji MIT.

## Co można zrobić {#what-you-can-do}

- Otworzyć zestaw i przeglądać go w panelu **Zestawy**.
- Przeszukiwać go w panelu **Szukaj** i sprawdzać, gdzie coś jest używane, w panelu **Analizuj**.
- Czytać zdekompilowany kod w edytorze.
- Korzystać z menu **Plik**, **Widok** i **Okna** dekompilatora.
- Wybrać język interfejsu. Jest zgodny z systemem, jak w środowisku IDE, i ma te same języki.

Działa jak ILSpy: zestawy to drzewo w osobnym panelu. W środowisku IDE są zamiast tego projektami, ale funkcje są te same. Opisuje je [Używanie OpenDevelop zamiast ILSpy](../manual/ilspy.md).

## Czego nie ma {#what-it-does-not-have}

Nie ma projektów, budowania ani debugera. Edytor tekstu służy tylko do pokazywania kodu.

## Nie wypróbowano {#not-tried}

- Windows i Linux.
- Wszystkiego, co [tamta strona](../manual/ilspy.md#not-tried) wymienia jako niewypróbowane.
