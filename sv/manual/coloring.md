# Hur koden får sina färger

Den här sidan förklarar var färgerna i redigeraren kommer ifrån. För att ändra dem, se [Teckensnitt, färger och teman](appearance.md#colors-of-the-code).

## Två lager {#two-layers}

En fils färger kommer från två lager, det ena ovanpå det andra.

**Grammatiken.** Alla språk som har färger, C# inräknat, färgas av en TextMate-grammatik: samma slags grammatik som VS Code använder. Grammatiken läser texten och ger nyckelord, strängar, kommentarer och andra delar deras slag. Det valda syntaxtemat gör varje slag till en färg. Redigeraren väljer grammatik efter filnamnstillägget, så en fil med okänt tillägg har inga färger.

**Språktjänsten.** För C# och några andra språk vet språktjänsten mer än grammatiken: den vet vilket namn som är en klass, en struct, en metod eller ett fält. Den målar dessa namn ovanpå grammatikens färger.

Språktjänsten behöver projektet och dess referenser. I en lösning i Begränsat läge körs den inte, så bara grammatikens färger blir kvar; se [Varför OpenDevelop frågar om du litar på en mapp](workspace-trust.md).

## Vad varje inställning ändrar {#what-each-setting-changes}

| Inställning | Ändrar |
|---|---|
| **Textredigerare > Syntaxtema** | Färgerna i båda lagren |
| **Textredigerare > Syntaxmarkering** | Färgerna runt koden: bakgrund, vanlig text, markering, radnummer, markörer |
| **Textredigerare > Anpassade syntaxteman** | Dina egna teman för båda lagren, skapade från en kopia eller en import |

Båda lagren tar sina färger från syntaxtemat. För ett namn som en klass eller en parameter använder redigeraren den första färg den hittar: den färg som angetts i ett anpassat tema för det slaget av namn, sedan temats färg för motsvarande slag av kod, sedan en fast färg.

## Komma från SharpDevelop {#coming-from-sharpdevelop}

SharpDevelop färgade kod med egna `.xshd`-definitioner. OpenDevelop använder dem inte längre och läser inte `.xshd`-filer. Ett språk utan TextMate-grammatik har inga färger.
