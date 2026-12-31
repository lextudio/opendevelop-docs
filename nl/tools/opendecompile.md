# OpenDecompile {#opendecompile}

OpenDecompile opent .NET-assembly’s en toont ze als C#. Het is de decompiler-invoegtoepassing van OpenDevelop op zichzelf, zonder de IDE. Lees eerst [Zelfstandige hulpprogramma’s](README.md) voor de staat waarin het verkeert: het is alleen op macOS met Apple silicon gebouwd en uitgeprobeerd, en er is nog niets te downloaden. Het pictogram komt van [Project Roma](https://github.com/lextudio/project-roma), dat onder de MIT-licentie valt.

## Wat u kunt doen {#what-you-can-do}

- Een assembly openen en erdoorheen lopen in het venster **Assembly's**.
- Erin zoeken in het venster **Zoeken** en in het venster **Analyseren** vinden waar iets wordt gebruikt.
- De gedecompileerde code in de editor lezen.
- De menu’s **Bestand**, **Weergave** en **Venster** van de decompiler gebruiken.
- De taal van de interface kiezen. Die volgt het systeem, zoals in de IDE, en heeft dezelfde talen.

Het werkt zoals ILSpy: de assembly’s zijn een boom in een eigen venster. In de IDE zijn het in plaats daarvan projecten, maar de functies zijn gelijk. [OpenDevelop gebruiken als vervanging van ILSpy](../manual/ilspy.md) beschrijft ze.

## Wat het niet heeft {#what-it-does-not-have}

Er zijn geen projecten, geen builds en geen debugger. De teksteditor is er alleen om code te tonen.

## Niet uitgeprobeerd {#not-tried}

- Windows en Linux.
- Alles wat [die pagina](../manual/ilspy.md#not-tried) als niet uitgeprobeerd vermeldt.
