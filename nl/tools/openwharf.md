# OpenWharf {#openwharf}

OpenWharf beheert containers. Het is de Container Manager-invoegtoepassing van OpenDevelop op zichzelf, zonder de IDE. Lees eerst [Zelfstandige hulpprogramma’s](README.md) voor de staat waarin het verkeert: het is alleen op macOS met Apple silicon gebouwd en uitgeprobeerd, en er is nog niets te downloaden.

## Wat u kunt doen {#what-you-can-do}

- Containers, images, volumes en netwerken bekijken en beheren.
- Zien hoeveel ruimte ze gebruiken en opruimen wat u niet meer nodig hebt.
- Een map met Dockerfile- en Compose-bestanden openen en ze in de code-editor bewerken. De editor accepteert dezelfde bestandsnamen als [de IDE](../manual/dockerfile.md#which-files).
- De regels van een Dockerfile- of Compose-bestand volgen naar de images en containers die ze noemen. Dit gebeurt met CodeLens boven de regels.

## Wat het niet heeft {#what-it-does-not-have}

OpenWharf toont alleen de vensters die deze taken nodig hebben: de editor, de mapweergave, een terminal, opties en thema’s. Er zijn geen projecten, geen builds en geen debugger.

## Niet uitgeprobeerd {#not-tried}

- Windows en Linux.
- Hoe het zich gedraagt met een andere containerengine dan die welke ik heb gebruikt. Deze pagina noemt nog geen vereiste.

## Zie ook {#see-also}

- [Markering en aanvulling voor Dockerfile](../manual/dockerfile.md): dezelfde editorondersteuning binnen de IDE.
