# Keystone Shell: produkter byggda på OpenDevelops värd {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell är ett experiment som skär ned OpenDevelop till fristående produkter. En produkt är OpenDevelops fönster och tilläggsinläsare, med eget namn och egen ikon, endast de delar av utvecklingsmiljön som den behöver, och ett eller flera tillägg. Visual Studio hade samma idé i sitt isolerade skal. ”Keystone Shell” är ett kodnamn, liksom Keystone självt.

Den här sidan förklarar hur det fungerar och varför. Den säger inte hur man bygger en produkt, eftersom det ännu inte finns något SDK för det.

::: warning Läge
Standarden är ett utkast, och den är experimentell under 6.x. Tre produkter finns ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) och [OpenProbe](../tools/openprobe.md)), och jag har byggt och provat dem endast lokalt på macOS med Apple silicon. Inget går att ladda ned, och Windows och Linux har inte provats.
:::

## Idén {#the-idea}

En del av det som OpenDevelop gör är användbart utan en utvecklingsmiljö runt omkring: hantera behållare, läsa ett kompilerat bibliotek, profilera ett program. I stället för att skriva en andra app för var och en är tillägget som gör jobbet samma tillägg som utvecklingsmiljön läser in. Produkten lägger bara till ett namn, en ikon och en lista.

Fyra regler följer av det:

- **Ett tillägg, två hem.** En produkt innehåller ingen funktionskod. Dess funktioner finns i tillägg som även läses in i utvecklingsmiljön oförändrade, och ett tillägg frågar aldrig vilken produkt det körs i. Det frågar om en förmåga finns.
- **Endast Keystone.** Tillägg i en produkt använder endast [Keystone-API:et](concepts.md). Det gamla tilläggssystemet exponerar värdens inre delar, och en standard byggd på det skulle frysa dem.
- **Valbara delar.** En produkt visar de värdfönster som den listar och inget annat. En del som en senare värd lägger till är avstängd i de produkter som finns, så en uppdatering av värden lägger aldrig till en meny i dem.
- **Inget delat tillstånd.** En produkt har en egen inställningsmapp, en egen identitet för en enda instans, en egen temporär mapp och en egen paketidentifierare i macOS. Den läser eller skriver aldrig OpenDevelops inställningar, så båda kan köras sida vid sida.

## Vad en produkt är {#what-a-product-is}

En produkt är en mapp med en fil `product.json` i programmets rot. Värden läser den före allt annat, startskärmen inräknad. Utan den är värden OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` är ett omvänt DNS-namn. Inställningsmappen, identiteten för en enda instans och paketidentifieraren härleds från det, så det ändras aldrig.
- `name`, `version`, `publisher` och `icon` används i namnlisten, macOS-menyn, meddelanderutor och rutan Om. Det finns inget reservnamn: en produkt utan namn går inte att bygga.
- `extensions` listar exakt de tillägg som läses in. Allt annat i mappen ignoreras.
- `workspace` är den största arbetsyta som produkten kan öppna: `none`, `folder` eller `solution`. Värden accepterar ännu inte `solution`.
- `updates` är valfritt. Utan det söker produkten aldrig efter uppdateringar, och den använder aldrig OpenDevelops flöde.

## Delar {#parts}

En del är en namngiven bit av värdens egna fönster. En produkt namnger delar, aldrig menysökvägar eller klassnamn, så värden kan flytta sina menyer och paneler fritt. Den första versionen har dessa:

| Del | Vad den lägger till |
|---|---|
| (alltid) | Fönstret, statusraden och menyerna Arkiv > Avsluta, Visa, Fönster och Hjälp > Om |
| `options` | Verktyg > Inställningar |
| `themes` | Valet av tema. Utan den följer produkten systemet |
| `terminal` | Panelen Terminal |
| `output` | Panelen Utdata |
| `editor` | Textdokument, och menyerna Redigera, Format och Sök |
| `folders` | Öppna mapp, Mappvy och Förtroende för arbetsyta. Kräver `editor` |
| `decompiler` | Sammansättningsbläddraren och dekompilatorn från tillägget ILSpy, med ILSpys egna menyobjekt. Kräver `editor` |

`properties`, `errors`, `projects` och `debugger` namnges också i standarden, men värden implementerar dem inte än. Ett namn som värden inte känner till stoppar starten med ett meddelande.

En meny utan objekt visas inte. En meny som ett listat tillägg lägger till objekt i visas, även när det är en av värdens menyer som produkten annars inte skulle ha, till exempel Analys i OpenProbe.

## Vad värden läser in {#what-the-host-loads}

Värden läser endast in tilläggen bakom de listade delarna och de listade tilläggen. De tre tillägg som hör till värden själv filtreras efter del. Vad ett tillägg lägger till är dess egen sak.

Ett tillägg får vara beroende av ett tillägg som hör till en del som produkten utelämnar. Profileraren är till exempel beroende av tillägget för enhetstestning för sitt kommando **Profile Selected Tests**. Värden läser då in tillägget utan det tillägget och utelämnar referenserna till det. Detta kallas ett eftergivet beroende. Kommandona som behöver den saknade delen måste döljas.

## Fråga efter en del {#asking-for-a-part}

Ett tillägg som använder en del som saknas får ett `ExtensibilityUnavailableException` som namnger delen. Det blir aldrig ett tyst ingenting. För att dölja ett kommando i en produkt som saknar en del använder du aktiveringsvillkoret:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Det läser sammanhangsvärdet `Shell.AbsentParts`, som listar de delar som en produkt utelämnar. I utvecklingsmiljön finns alla delar, så kommandot visas som förut. `ShellPart` är OpenDevelops eget API, utan motsvarighet i Visual Studios utökningsmodell, så det är experimentellt och har diagnostiken `ODEXT003`.

## Varför de är stora {#why-they-are-big}

En produkt som hittills har byggts är 180 till 200 MB uppackad och omkring 50 MB packad. Cirka 24 MB av det är .NET-körmiljön som produkten har med sig. OpenDevelop självt är 922 MB.

| App | Delar | Uppackad | Packad |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` och Profileraren | 180 MB | 48 MB |

Detta är byggen för macOS på Apple silicon från ett felsökningsbygge av värden. Den största besparingen kommer från det som aldrig läses in: .NET läser in en sammansättning först när en metod som använder den kompileras, så en värd utan projekt behöver varken Roslyn, MSBuild eller NuGet, så länge ingen startväg rör dem. Inget inuti en sammansättning trimmas bort. Värden hittar typer efter namn från manifest och XAML, så IL-länkaren och Native AOT går inte att använda.

## Vad som inte är gjort {#what-is-not-done}

- Windows och Linux. Packningsskriptet är skrivet för dem men har inte körts där.
- Ett SDK för produkter: en projekttyp med byggkontroller, F5, packning och en överensstämmelsekontroll. I dag packas en produkt med ett skript i OpenDevelops lagringsplats.
- De delar som bara namnges i standarden.
- Ingen utgåva bygger en produkt, och schemat är inte fryst. Det blir det efter att en andra, annorlunda produkt har byggts på det.

## Se även {#see-also}

- [Så fungerar tillägg](concepts.md)
- [Fristående verktyg](../tools/README.md): vad de tre produkterna gör.
- Designanteckningen [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) i OpenDevelops lagringsplats, som är den gällande texten.
