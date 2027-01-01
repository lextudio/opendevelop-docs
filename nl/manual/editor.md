# Code bewerken

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Code lezen en verbeteren](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Voltooiing {#completion}

In C#- en Visual Basic-bestanden, en in andere talen met taalondersteuning, verschijnt tijdens het typen een lijst met suggesties. Typ door om haar te beperken, gebruik de pijltoetsen om te bewegen en druk op Tab of Enter om de geselecteerde vermelding in te voegen.

![De lijst met suggesties na het typen van plants. in een C#-bestand](../../manual/images/completion.png)

- Ctrl+Space opent de lijst zelf.
- Ctrl+Shift+Space toont de parameters van de methode die u aanroept.

**Extra > Opties > Teksteditor > Codeaanvulling** bepaalt wanneer de lijst wordt geopend en welke toetsen een vermelding invoegen.

De lijst vertelt u ook meer, zoals in de afbeelding:

- Naast een naam ziet u de parameters, en aan het einde van de rij het type of de naamruimte. De letters die u hebt getypt zijn vet, en een verouderd lid is doorgestreept.
- De knoppen onder de lijst tonen alleen bepaalde soorten vermeldingen, zoals methoden of typen. Wijs een knop aan om de soort te zien.
- **Niet geïmporteerd** toont of verbergt de vermeldingen waarvan uw bestand de naamruimte nog niet gebruikt. OpenDevelop onthoudt deze keuze.
- Een toets zoals `.` of `(` voegt de vermelding alleen in waar de taal dat toestaat. Waar u een nieuwe naam typt, zoals de parameter van een lambda, voegen alleen Tab en Enter er een in.
- In talen met een taalserver kan Tab het hele woord bij de cursor vervangen, als de server dat ondersteunt.

Hoeveel u ziet, hangt af van de taal. De afbeelding is van Windows. De knoppen en de toetsen heb ik nog niet uitgeprobeerd.

## Hints tijdens het lezen {#hints-while-you-read}

De editor toont meer van wat de taal weet. Dit werkt in C# en in elke taal waarvan de taalserver het biedt.

![C#-code met inlayhints, een gemarkeerd symbool en vouwmarkeringen in de marge](../../manual/images/editor-language.png)

- **Inlayhints** zijn kleine grijze teksten in de regel. Ze noemen de parameter waar een waarde naartoe gaat (`scale:`, `label:`) en het type waar `var` voor staat (`: double`). Ze staan in de afbeelding hierboven.
- **Gemarkeerde voorkomens**: zet de cursor op een symbool en de andere keren dat het in het bestand wordt gebruikt krijgen een achtergrond.
- **Parameterhulp** wordt geopend wanneer u een komma in een aanroep typt, en de parameter waar u bent is vet. In de releaseopmerkingen staat dat ze ook op `(` en met Ctrl+Shift+Space wordt geopend en de overbelastingen van een methode toont.

  ![Parameterhulp voor Square.Area, met de tweede parameter vet](../../manual/images/parameter-help.png)

- **Vouwen** volgt de structuur van de code, zie [Vouwen](#folding).

Inlayhints kunnen worden uitgeschakeld in **Extra > Opties > Teksteditor > Markeringen en linialen**, met **Inline parameter- en typehints tonen**. **Symbolen markeren** op dezelfde pagina zet de voorkomens uit.

## Gloeilamp {#light-bulb}

Wanneer OpenDevelop de code bij de cursor kan herstellen of verbeteren, toont het een gloeilamp. Klik erop om de suggesties te zien. Ze komen van Roslyn en van de analyzers van uw project.

## Navigeren {#moving-around}

| Ga naar | Opdracht | Sneltoets |
|---|---|---|
| Een regel, type of bestand | **Zoeken > Ga naar** | Ctrl+G |
| De definitie van een symbool | **Zoeken > Ga naar definitie** | F12, of Ctrl+klik |
| De implementatie van een interfacelid | **Zoeken > Ga naar implementatie** | Ctrl+F12 |
| Het type van een variabele of lid | **Zoeken > Ga naar typedefinitie** | |
| Alle keren dat een symbool wordt gebruikt | **Zoeken > Verwijzingen zoeken** | Shift+F12 |
| De plaatsen die een methode aanroepen | **Zoeken > Aanroepers zoeken** | |
| De methoden die een methode aanroept | **Zoeken > Aangeroepen functies zoeken** | |
| Afgeleide typen en overschrijvingen | **Zoeken > Afgeleide symbolen zoeken** | F6 |
| Basistypen en -leden | **Zoeken > Basissymbolen zoeken** | Alt+Home |
| De bijbehorende accolade | **Zoeken > Ga naar bijbehorende accolade** | Ctrl+] |
| Het volgende tabblad | **Venster > Volgend venster** | Ctrl+Tab |

**Zoeken > Ga naar** (Ctrl+G) toont even nadat u typt ook de symbolen van de oplossing, zoals typen en methoden. De aanroepers en de aangeroepen methoden worden getoond in het venster **Zoekresultaten**. Ga naar implementatie en Ga naar typedefinitie springen naar de plek. Wat ze doen wanneer er meerdere plaatsen zijn, is niet uitgeprobeerd.

In een grote oplossing kan **Verwijzingen zoeken** een minuut of langer duren. De statusbalk toont dat het bezig is, en de knop **Annuleren** daar beëindigt het.

### Hoe vaak iets wordt gebruikt {#openlens}

In C# en Visual Basic staat boven elk type en lid een regel die vermeldt hoe vaak het wordt gebruikt, zoals "3 references". Dit is OpenLens. Klik erop voor de lijst met plaatsen. Een telling eindigt bij "99+ references", zoals in Visual Studio. De lijst bevat ze nog steeds allemaal, maar in een grote oplossing kan het openen een minuut of langer duren; de statusbalk toont dat de zoekopdracht loopt.

Een bladwijzer markeert een regel waarnaar u wilt terugkeren. Ctrl+K, Ctrl+K plaatst of verwijdert er een, en Ctrl+K, Ctrl+N en Ctrl+K, Ctrl+P gaan naar de volgende en de vorige. Het venster **Bladwijzers** toont ze allemaal.

## Slepen en neerzetten {#drag-and-drop}

U kunt de muis gebruiken tussen OpenDevelop en andere programma’s:

- Zet een bestand op de editor neer om het te openen.
- Sleep geselecteerde tekst naar een ander programma, of tekst uit een ander programma naar de editor. Escape annuleert het slepen.

Dit is op Windows uitgeprobeerd, evenals het kopiëren van tekst naar Kladblok en terug. Op macOS en Linux heb ik het niet uitgeprobeerd.

## Invoegen en overschrijven {#insert-and-overwrite}

De statusbalk toont **INS** terwijl getypte tekst wordt ingevoegd, en **OVR** terwijl deze de tekst na de cursor overschrijft. De Insert-toets wisselt tussen de twee, zoals in Visual Studio. Mac-toetsenborden hebben geen Insert-toets. Ik heb dit nog niet uitgeprobeerd.

## Zoeken en vervangen {#find-and-replace}

**Zoeken > Zoeken** (Ctrl+Shift+F) en **Zoeken > Vervangen** (Ctrl+H) doorzoeken de selectie, het huidige document, alle geopende documenten, het project of de oplossing. Ze accepteren gewone tekst, jokertekens en reguliere expressies. **Find all** toont elke overeenkomst in het venster **Zoekresultaten**. F3 gaat naar de volgende overeenkomst.

## Naam wijzigen {#rename}

Zet de cursor op een symbool en kies **Zoeken > Naam wijzigen**, of druk op Ctrl+R, Ctrl+R. Dit wijzigt het symbool overal in de oplossing, anders dan zoeken en vervangen, dat alleen tekst vergelijkt.

Vanaf OpenDevelop 6.0.2 typt u de nieuwe naam in een vak boven de oude naam in de editor. Onder het vak staan de keuzes **Overloads hernoemen** (getoond bij leden, zoals methoden), **Opmerkingen opnemen** en **Tekenreeksen opnemen**; ze staan eerst uit. Druk op Enter om de naam te wijzigen. Druk op Escape of klik ergens anders om te annuleren. Als een naam niet kan worden gebruikt, wordt het vak rood, toont het de reden en blijft het open. Eerdere versies vragen de nieuwe naam in een dialoogvenster. Een naam uit .NET of uit een pakket, zoals `Console`, kan niet worden gewijzigd; de statusbalk meldt dat.

## Opmaken {#formatting}

Het menu **Bewerken > Indeling** laat code inspringen, opnieuw opmaken en in commentaar zetten, verandert hoofdletters, sorteert regels en converteert tussen tabs en spaties. Het contextmenu van de editor heeft ook opdrachten om code in commentaar te zetten, te laten inspringen en opnieuw op te maken.

**Opnieuw opmaken** (Ctrl+K, Ctrl+D) werkt ook in projectbestanden en andere XML-bestanden. Het maakt de selectie op, of het hele bestand als niets is geselecteerd. Het wijzigt alleen de witruimte tussen de opmaakcode. Een bestand dat geen goed gevormde XML is, blijft zoals het is, en het venster Fouten zegt waarom. Ik heb het geval voor het hele bestand vanuit het contextmenu uitgeprobeerd in een `.xml`-bestand, op macOS met Apple silicon, maar niet een selectie, een projectbestand of de sneltoets.

De editor kan dit doen wanneer u opslaat. Kies in **Extra > Opties > Teksteditor > Gedrag**, onder **Opslaan**, de optie **Document opmaken bij Opslaan en Alles opslaan**. De optie ernaast verwijdert en sorteert `using`-instructies bij het opslaan. Beide staan eerst uit. Ik heb het opmaken met **Bestand > Opslaan** op een C#-bestand uitgeprobeerd; de optie voor `using` heb ik niet uitgeprobeerd.

### EditorConfig {#editorconfig}

Als de map van een bestand, of een map daarboven, een `.editorconfig`-bestand heeft, neemt de editor daaruit deze instellingen over:

- de inspringstijl, de inspringgrootte en de tabbreedte;
- `insert_final_newline` en `trim_trailing_whitespace`, wanneer u opslaat.

Een instelling in het bestand gaat vóór dezelfde instelling in **Extra > Opties**. Kies na het wijzigen van een `.editorconfig`-bestand **Bewerken > Indeling > EditorConfig: Opnieuw laden**. **Bewerken > Indeling > EditorConfig: Geldende instellingen weergeven** toont wat voor het geopende bestand geldt.

## Grote bestanden {#large-files}

Een bestand van meer dan 3.000.000 tekens wordt geopend met de melding **Groot bestand**. Volgens de melding werken syntaxiskleuring, zoeken, bewerken en voltooiing met Ctrl+Space nog, terwijl semantische kleuring, live diagnostiek, OpenLens, inlayhints, vouwen en voltooiing tijdens het typen voor dat bestand uit staan. Ik heb alleen gecontroleerd dat de melding verschijnt en dat het bestand syntaxiskleuring heeft.

## Grote oplossingen {#large-solutions}

Nadat u een oplossing met veel projecten hebt geopend, duurt het even voordat fouten en verwijzingsaantallen verschijnen, vooral op een trage computer. Voltooiing wacht daar niet op: OpenDevelop stopt met tellen terwijl het de lijst maakt. De ontwikkelaars hebben dit met de oplossing van OpenDevelop zelf op Ubuntu uitgeprobeerd, op een computer met vier processors: de voltooiingslijst verscheen na één tot twee seconden terwijl het tellen doorging, en fouten kwamen en gingen binnen 20 seconden.

## Chinees, Japans of Koreaans typen {#typing-chinese-japanese-or-korean}

Tekst die u met een invoermethode op macOS of Linux samenstelt, is onderstreept totdat u deze accepteert. Eén keer **Ongedaan maken** verwijdert daarna de hele tekst. Dit heb ik niet uitgeprobeerd.

## Niet-opgeslagen bestanden {#unsaved-files}

OpenDevelop vraagt bij het sluiten naar elk gewijzigd bestand, ook naar een bestand dat bij geen geopende oplossing hoort. Ik heb dit uitgeprobeerd met twee tekstbestanden, via de automatisering van de IDE op macOS: annuleren hield de IDE open en opslaan schreef beide bestanden weg.

OpenDevelop kopieert niet-opgeslagen tekst ook om de paar seconden. Na een crash of stroomstoring biedt de volgende start aan die te herstellen. Vanaf OpenDevelop 6.0.2 opent **Herstellen** ook de oplossing of map opnieuw en zet daarna de tekst in de bijbehorende bestanden.

## Vouwen {#folding}

Klik op de markering links van een blok om het in te klappen. Ctrl+M, Ctrl+M doet hetzelfde voor het blok bij de cursor, en Ctrl+M, Ctrl+L voor alle blokken. **Bewerken > Vouwen > Alleen definities weergeven** klapt de methodeteksten in.

## Codesjablonen {#code-templates}

Een codesjabloon is een kort woord dat voor een stuk code staat. Typ het woord en druk op Tab om de code in te voegen. U kunt de sjablonen wijzigen en eigen sjablonen toevoegen in **Extra > Opties > Coderen > Codesjablonen**.

## Weergaveopties {#display-options}

**Extra > Opties > Teksteditor** bevat de pagina’s voor de editor:

- **Algemeen**: regelnummers, de minimap, regelterugloop, vouwen en de verwijzingsaantallen boven typen en leden. De minimap toont het hele bestand aan de rechterrand, tussen de tekst en de verticale schuifbalk. Hij staat standaard uit.
- **Markeringen en linialen**: spaties, tabs, de huidige regel, een kolomliniaal, gemarkeerde symbolen en inlayhints.
- **Gedrag**: tabs, inspringen en het muiswiel.

Zie [Lettertypen, kleuren en thema’s](appearance.md) voor lettertypen en kleuren.

## Wat is uitgeprobeerd {#what-was-tried}

In een testversie van 6.0.0 op macOS met Apple silicon, via de automatisering van de IDE. De controles staan in `tests/check-features.py`.

In een C#-consoleproject:

- de drie inlayhints in de afbeelding hierboven, de gemarkeerde keren dat `area` wordt gebruikt en het vouwen van de twee klassen en van `Main`;
- parameterhulp na het typen van een komma (`double Square.Area(int scale, string label)`, met `string label` als actieve parameter), en na het typen van `(` in een aanroep van een methode met twee overbelastingen, waarbij beide werden getoond;
- het symbool `Square` in **Ga naar**;
- **Ga naar implementatie** van `IShape.Area` naar `Square.Area`, **Ga naar typedefinitie** van een variabele naar zijn klasse, en **Aanroepers zoeken** (één plek gevonden);
- **Aangeroepen functies zoeken** op `Main`: twee plaatsen gevonden, `Calc.Add` en de constructor van `Calc`; `Console.WriteLine` werd niet vermeld;
- de minimap stond bij de start uit en verscheen nadat ik hem had aangezet.

In een Visual Basic-consoleproject: voltooiing na `name.` toonde 122 vermeldingen, waaronder `Chars`; de knopinfo bij `name` zei `(local variable) name As String`; de gloeilamp bood op een regel 7 acties aan, zoals **Methode uitpakken**; en de bouwfout `'Len' is not a member of 'String'` werd ook in de editor gemarkeerd. In Visual Basic verschenen geen inlayhints of gemarkeerde voorkomens.

Met de HTML-taalserver (`vscode-langservers-extracted`, zie [HTML IntelliSense](html-intellisense.md)): de koppelingen `other.html` en `x.png` werden gevonden, vouwen werkte, beide tags van een element werden gemarkeerd, de knopinfo bij `div` beschreef het element, **Format Document** liet inspringen met tabs en de voltooiingslijst werd geopend na het typen van `<`. De server bood geen snelle oplossingen: de IDE antwoordde dat hij codeacties niet verwerkt.

Niet uitgeprobeerd: Ctrl+Shift+Space, de inlayhints en markeringen uitschakelen, andere taalservers, Windows en Linux. De automatisering kan die sneltoets niet indrukken en die opties niet wijzigen, en ik heb niet met de hand door de vensters geklikt. De gloeilamp heeft geen kader.
