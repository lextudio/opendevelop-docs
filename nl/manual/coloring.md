# Hoe code kleuren krijgt

Deze pagina legt uit waar de kleuren in de editor vandaan komen. Zie [Lettertypen, kleuren en thema’s](appearance.md#colors-of-the-code) om ze te wijzigen.

## Twee lagen {#two-layers}

De kleuren van een bestand komen uit twee lagen, de ene boven op de andere.

**De grammatica.** Elke taal met kleuren, ook C#, wordt gekleurd door een TextMate-grammatica: hetzelfde soort grammatica als VS Code gebruikt. De grammatica leest de tekst en geeft trefwoorden, tekenreeksen, opmerkingen en andere delen hun soort. Het geselecteerde syntaxisthema zet elk soort om in een kleur. De editor kiest de grammatica op basis van de bestandsextensie, dus een bestand met een onbekende extensie heeft geen kleuren.

**De taalservice.** Voor C# en enkele andere talen weet de taalservice meer dan de grammatica: hij weet welke naam een klasse, een struct, een methode of een veld is. Hij schildert deze namen boven op de kleuren van de grammatica.

De taalservice heeft het project en de verwijzingen ervan nodig. In een oplossing in de Beperkte modus draait hij niet, dus blijven alleen de kleuren van de grammatica over; zie [Waarom OpenDevelop vraagt of u een map vertrouwt](workspace-trust.md).

## Wat elke instelling wijzigt {#what-each-setting-changes}

| Instelling | Wijzigt |
|---|---|
| **Teksteditor > Syntaxisthema** | De kleuren van beide lagen |
| **Teksteditor > Markering** | De kleuren rond de code: achtergrond, normale tekst, selectie, regelnummers, markeringen |
| **Teksteditor > Aangepaste syntaxisthema's** | Uw eigen thema’s voor beide lagen, gemaakt van een kopie of een import |

Beide lagen halen hun kleuren uit het syntaxisthema. Voor een naam zoals een klasse of parameter gebruikt de editor de eerste kleur die hij vindt: de kleur die in een aangepast thema voor dat soort naam is ingesteld, dan de kleur van het thema voor het bijbehorende soort code, dan een vaste kleur.

## Overstappen van SharpDevelop {#coming-from-sharpdevelop}

SharpDevelop kleurde code met eigen `.xshd`-definities. OpenDevelop gebruikt die niet meer en leest geen `.xshd`-bestanden. Een taal zonder TextMate-grammatica heeft geen kleuren.
