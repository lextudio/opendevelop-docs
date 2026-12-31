# OpenWharf {#openwharf}

OpenWharf zarządza kontenerami. To sam dodatek Container Manager z OpenDevelop, bez środowiska IDE. Najpierw przeczytaj [Samodzielne narzędzia](README.md), aby wiedzieć, w jakim jest stanie: zbudowano go i wypróbowano tylko w macOS z procesorem Apple silicon i jeszcze nic nie można pobrać.

## Co można zrobić {#what-you-can-do}

- Przeglądać kontenery, obrazy, woluminy i sieci i zarządzać nimi.
- Sprawdzić, ile zajmują miejsca, i usunąć to, czego już nie potrzebujesz.
- Otworzyć folder z plikami Dockerfile i Compose i edytować je w edytorze kodu. Edytor przyjmuje te same nazwy plików co [środowisko IDE](../manual/dockerfile.md#which-files).
- Przechodzić od wierszy pliku Dockerfile lub Compose do obrazów i kontenerów, które wskazują. Służy do tego CodeLens nad wierszami.

## Czego nie ma {#what-it-does-not-have}

OpenWharf pokazuje tylko okna potrzebne do tych zadań: edytor, widok folderów, terminal, opcje i motywy. Nie ma projektów, budowania ani debugera.

## Nie wypróbowano {#not-tried}

- Windows i Linux.
- Jak zachowuje się z innym silnikiem kontenerów niż ten, którego użyłem. Ta strona nie podaje jeszcze żadnego wymagania.

## Zobacz też {#see-also}

- [Podświetlanie i uzupełnianie Dockerfile](../manual/dockerfile.md): ta sama obsługa edytora wewnątrz środowiska IDE.
