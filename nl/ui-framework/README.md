# UI-framework

OpenAvalon brengt een vertrouwd WPF-programmeermodel naar desktop-, mobiele en browserdoelen. OpenDevelop zelf gebruikt OpenAvalon om zijn op WPF gebaseerde IDE op Windows, macOS en Linux uit te voeren. OpenAvalon-pakketten zijn previewreleases; test uw toepassing op elk doel voordat u een release plant.

[Verken OpenAvalon](/nl/openavalon/) voor wat het op elk platform biedt.

## Hier beginnen {#start-here}

1. [Uw eerste OpenAvalon-programma](first-program.md): maak een klein programma en voer het uit op uw systeem.
2. [Een WPF- of Windows Forms-programma migreren](migrating.md): wijzig een bestaand project stap voor stap.
3. [OpenAvalon](openavalon.md): wat het biedt, waaronder XAML-compilatie, mobiele en browserhosts, toegankelijkheid en afdrukken.
4. [De OpenAvalon-pakketten gebruiken](use-openavalon.md): voeg de pakketbron toe en schakel de XAML-brongenerator in.

## Waaruit het bestaat {#what-it-is-made-of}

OpenAvalon voert WPF-programma’s en Windows Forms-programma’s uit op Windows, macOS en Linux, en WPF-programma’s op iOS, Android en in de browser, in WebAssembly. Een programma kan WPF, Windows Forms of beide gebruiken. De grafische engine eronder tekent met Metal, Vulkan of Direct3D 12, en in de browser met WebGPU. Normaal kiest u de onderdelen niet zelf: de `OpenAvalon.Sdk` brengt ze mee.

OpenAvalon wordt onderhouden door LeXtudio, net als OpenDevelop. De eigen code valt onder de [MIT-licentie](https://github.com/lextudio/openavalon/blob/main/LICENSE); de [kennisgevingen van derden](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) vermelden de opgenomen projecten en hun licenties.

## Waar het vandaan komt {#where-it-comes-from}

OpenAvalon brengt de code van drie open-source projecten van Wiesław Šoltés samen: LibreWPF, LibreWinForms en ProGPU. Ze vallen onder de MIT-licentie, en we zijn er dankbaar voor. LeXtudio voegt eigen ontwerpwerk en patches toe, neemt nieuw werk van deze projecten over, biedt zijn wijzigingen aan hen terug aan en publiceert pakketten die bij elkaar passen.

## Vergeleken met WPF en Windows Forms van Microsoft {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Systemen | Windows | Windows, macOS en Linux |
| Staat | Ondersteund product | Preview |
| Onderdeel van de .NET SDK | Ja | Nee, het projectbestand noemt het pakket `OpenAvalon.Sdk` |
| Afdrukken en toegankelijkheid | Ja | Verschillen per distributie en platform; zie [OpenAvalon](openavalon.md) |

OpenDevelop werkt met beide. Overweeg voor een nieuw project te beginnen met `OpenAvalon.Sdk`, ook als het programma eerst voor Windows is: het werkt het best met OpenDevelop. De projectsjablonen zijn inbegrepen, de ontwerpweergave werkt op Windows, macOS en Linux, en het programma kan later op de andere systemen draaien. [Uw eerste OpenAvalon-programma](first-program.md) toont hoe u begint.

Kies de versie van Microsoft als u een ondersteund product nodig hebt in plaats van een preview. De ontwerpweergave van een project dat haar gebruikt, is alleen op Windows beschikbaar.

## Hulp krijgen {#getting-help}

Vragen, ideeën en foutmeldingen zijn allemaal welkom als [GitHub-issues in OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), of ze nu over de IDE of over OpenAvalon gaan. Vermeld de pakketversie, het besturingssysteem en de architectuur, en een klein programma dat het probleem reproduceert.
