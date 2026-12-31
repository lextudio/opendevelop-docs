---
description: Debug een .NET-programma in OpenDevelop. Onderbrekingspunten, stappen, variabelen, controle-expressies, koppelen aan een proces en startprofielen, met de sneltoetsen.
---

# Foutopsporing

Deze pagina gebruikt een klein programma. Wilt u meedoen, maak dan een console-app zoals in [Uw eerste project](first-project.md) en vervang de inhoud van `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [C# leren](walkthroughs/learn-csharp.md), [Uw eerste consoleprogramma](walkthroughs/first-console-program.md), [Een TypeScript-programma schrijven](walkthroughs/first-node-program.md), [Geavanceerde foutopsporing](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Stoppen op een regel {#stop-at-a-line}

1. Klik in de marge links van `total += i;`, of plaats de cursor op de regel en druk op F9. Een rode markering geeft het onderbrekingspunt aan.
2. Druk op F5. Het programma start en stopt voordat het die regel uitvoert.
3. Bekijk het venster **Lokale variabelen**: `total` is 0 en `i` is 1.
   ![Het programma is gestopt op het onderbrekingspunt en het venster toont de variabelen](../../manual/images/debugging.png)

4. Druk op F10 om de regel uit te voeren. `total` wordt 1.
5. Druk op F5 om door te gaan totdat het onderbrekingspunt weer wordt bereikt, of op Shift+F5 om het programma te beëindigen.

## Opdrachten {#commands}

| Wat u wilt doen | Opdracht | Sneltoets |
|---|---|---|
| Starten in de debugger | **Foutopsporing > Uitvoeren** | F5 |
| Starten zonder de debugger | **Foutopsporing > Uitvoeren zonder foutopsporing** | Ctrl+F5 (Alt+F5 op macOS) |
| Een onderbrekingspunt instellen of verwijderen | **Foutopsporing > Onderbrekingspunt aan/uit** | F9 |
| De regel uitvoeren | **Foutopsporing > Stap over** | F10 |
| Naar de methode gaan die de regel aanroept | **Foutopsporing > Stap in** | F11 |
| De methode afmaken en in de aanroeper stoppen | **Foutopsporing > Stap uit** | Shift+F11 |
| Uitvoeren tot het volgende onderbrekingspunt | **Foutopsporing > Foutopsporing voortzetten** | F5 |
| Een actief programma stoppen waar het is | **Foutopsporing > Onderbreken** | |
| Het programma beëindigen | **Foutopsporing > Proces stoppen** | Shift+F5 |
| De foutopsporing beëindigen en het programma laten doorgaan | **Foutopsporing > Loskoppelen** | |

Zolang het programma is gestopt, bevat het contextmenu van de editor ook **Uitvoeren tot de cursor** en **Huidige instructie instellen**.

Vanaf 6.0.1 voert Ctrl+F10 (Cmd+F10 op macOS) tijdens het opsporen van fouten uit tot de regel van de cursor. Ook vanaf 6.0.1 blijven documenten in eigen vensters en tabbladgroepen op hun plaats wanneer het opsporen van fouten begint of eindigt, en gaat het toetsenbord terug naar het document.

## Onderbrekingspunten die meer doen {#breakpoints-that-do-more}

Klik met de rechtermuisknop op een onderbrekingspunt om te wijzigen wanneer het stopt:

- **Voorwaardelijk**: alleen als een expressie waar is, zoals `i == 2`.
- **Aantal treffers**: alleen wanneer de regel een aantal keren is bereikt. Schrijf `5`, `>=5`, of `%3` voor elke derde keer.
- **Logboek**: niet stoppen, maar een bericht naar de uitvoer schrijven.

Het venster **Onderbrekingspunten** bevat alle onderbrekingspunten. U kunt er daar een uitschakelen zonder het kwijt te raken.

## Het programma bekijken {#look-at-the-program}

Deze vensters staan in het menu **Weergave > Foutopsporing**:

| Venster | Toont |
|---|---|
| **Lokale variabelen** | De variabelen van de huidige methode |
| **Controle** | Expressies die u invoert |
| **Aanroepstack** | De aanroepen die naar de huidige regel hebben geleid; dubbelklik op een aanroep om ernaartoe te gaan |
| **Threads** | De threads van het programma |
| **Console** | Evalueert een expressie die u typt |
| **Geladen modules** | De assembly’s die zijn geladen |

## Kiezen wat F5 start {#choose-what-f5-starts}

F5 start het startproject, dat u instelt met **Project > Als startproject instellen**. De lijst op de werkbalk Foutopsporing bevat de profielen uit de `Properties/launchSettings.json` van dat project, die argumenten, omgevingsvariabelen en URL’s instellen. Bij een project met meerdere doelplatformen bepaalt de lijst ook welk platform wordt uitgevoerd.

Een map die u [zonder oplossing opent](projects.md#open-a-folder), kan worden gedebugd via de `.vscode/launch.json` ervan. Ik heb één `node`-configuratie geprobeerd: de knop **Uitvoeren** op de werkbalk startte het programma met de `args` en het stopte op een onderbrekingspunt. Hiervoor is Node.js nodig. Andere configuratietypen zijn niet geprobeerd.

## Iets debuggen dat al wordt uitgevoerd {#debug-something-that-already-runs}

**Foutopsporing > Koppelen aan proces** verbindt de debugger met een actief .NET-programma. **Foutopsporing > Fouten opsporen in uitvoerbaar bestand** start een programma dat geen deel uitmaakt van de oplossing. U kunt ook koppelen terwijl u al een programma debugt.

Kies een van deze opdrachten om de foutopsporing te beëindigen:

| Opdracht | Een programma waaraan u hebt gekoppeld | Een programma dat OpenDevelop heeft gestart |
|---|---|---|
| **Foutopsporing > Proces stoppen** | Gaat door | Eindigt |
| **Foutopsporing > Loskoppelen** | Gaat door | Gaat door |

Beide werken op alle programma’s die u debugt. Een gekoppeld programma gaat ook door wanneer u OpenDevelop sluit. Ik heb de twee opdrachten op macOS geprobeerd met console-apps, niet op Windows of Linux, en het sluiten van OpenDevelop heb ik niet geprobeerd.

**Foutopsporing > Opnieuw koppelen aan proces** koppelt weer aan het laatste programma, ook wanneer dat intussen opnieuw is gestart. Ik heb dit geprobeerd met een console-app op macOS.

## Meerdere programma’s debuggen {#debug-several-programs}

De debugger kan meer dan één programma tegelijk debuggen, bijvoorbeeld meerdere [startprojecten](projects.md#the-startup-project), de services van een [Aspire](aspire.md)-app, of een proces waaraan u tijdens de foutopsporing koppelt. Wanneer één programma stopt, worden de andere ook onderbroken, en **Doorgaan** laat ze allemaal doorgaan. Wilt u de andere laten doorgaan, schakel dan **Alle programma's onderbreken wanneer een ervan stopt** uit in **Extra > Opties > Foutopsporing**. Dit onderbreken heb ik niet geprobeerd.

De debuggervensters, **Doorgaan** en de stapopdrachten volgen één programma. U kiest het in de lijst met processen op de werkbalk Foutopsporing, of door erop te dubbelklikken in het venster **Processen**. Als een ander programma stopt terwijl u een gestopt programma bekijkt, toont de IDE het nadat u bent doorgegaan.

**Stoppen** beëindigt de foutopsporing van alle programma’s. De programma’s waaraan u hebt gekoppeld, gaan door.

Ik heb twee startprojecten en twee services van een Aspire-app geprobeerd op macOS met Apple silicon, via de automatisering van de IDE: beide programma’s stonden in de lijst, elk kon worden gekozen en **Stoppen** beëindigde ze. Ik heb ook aan een tweede programma gekoppeld: **Stoppen** beëindigde het gestarte programma en het gekoppelde ging door. Ik heb niet geprobeerd wat er gebeurt als een ander programma stopt terwijl u er een bekijkt.

## In een pakket stappen {#step-into-a-package}

De debugger kan de broncode van een NuGet-pakket openen via SourceLink, wanneer het pakket vastlegt waar de broncode staat. De broncode wordt gedownload wanneer u in het pakket stapt of een van de frames ervan selecteert. Ik heb dit niet geprobeerd.

## Code debuggen die geen broncode heeft {#decompiled-code}

U kunt een bibliotheek debuggen zonder de broncode. OpenDevelop decompileert deze naar C#.

1. Onderbreek het programma, bijvoorbeeld op een onderbrekingspunt.
2. Het venster **Aanroepstack** laat de frames van bibliotheken weg. Klik er met de rechtermuisknop in en kies **Externe code tonen**. Het gedecompileerde frame waarin het programma is gestopt, staat altijd in de lijst.
3. Dubbelklik op een frame van de bibliotheek. Het gedecompileerde bestand wordt geopend bij de instructie die wordt uitgevoerd.
4. Stel onderbrekingspunten in dat bestand in, bekijk de lokale variabelen of voer stappen uit.

Het tabblad heeft een slot en **[decompiled]** achter de naam, en de bibliotheek verschijnt in het venster **Projecten**. U kunt de code lezen, maar niet wijzigen. Het programma stopt ook op de onderbrekingspunten wanneer u het opnieuw start. Wanneer de debugger de oorspronkelijke symbolen en broncode van de bibliotheek vindt, toont hij die en decompileert hij niet.

U kunt ook met de rechtermuisknop op een bibliotheek in het venster **Geladen modules** klikken en **Gedecompileerde code openen** kiezen. Zie [Een assembly lezen zonder de broncode](assemblies.md).

**Stap in** gaat alleen naar de code van een bibliotheek wanneer **'Alleen mijn code' gebruiken bij het stappen** is uitgeschakeld in **Extra > Opties > Foutopsporing**. De optie is standaard ingeschakeld en dan blijft **Stap in** in uw eigen code. Is de optie uitgeschakeld, dan stopt de debugger ook in kleine hulpmethoden van .NET; met **Stap uit** komt u terug.

Een grote bibliotheek kost bij het eerste gebruik tijd: de kernbibliotheek van .NET duurde 20 tot 25 seconden op mijn computer en meer dan twee minuten op een trage virtuele machine. De statusbalk toont de voortgang en **Annuleren** stopt het decompileren. De code is dan niet beschikbaar totdat u de foutopsporing opnieuw start.

Als er geen code wordt geopend:

- **Code zonder symbolen decompileren tijdens foutopsporing** is misschien uitgeschakeld in **Extra > Opties > Decompiler**. De statusbalk meldt dit dan.
- Sommige bibliotheken hebben geen vermelding in de debugmap (debug directory), en OpenDevelop kan er geen symbolen voor maken. Het venster **Uitvoer** meldt dit.

Ik heb dit geprobeerd op macOS en Linux, en de ontwikkelaars op Windows, met bibliotheken van .NET en Newtonsoft.Json.

## C# en C++ samen debuggen {#native-code}

Op Windows x64 kan één foutopsporingssessie een C#-programma en de C++-bibliotheken omvatten die het aanroept.

1. Bouw de C++-bibliotheek met foutopsporingsinformatie en bewaar het `.pdb`-bestand.
2. Open de opties van het C#-project met **Project > Projectopties**. Selecteer op de pagina **Foutopsporing** de optie **Ook native code debuggen (C++, op Windows x64)**. Deze is standaard uitgeschakeld.
3. Stel onderbrekingspunten in de `.cs`- en `.cpp`-bestanden in en druk op F5.

Het venster **Aanroepstack** toont dan de aanroepen van beide talen in één lijst. De lokale variabelen en parameters van C++-functies worden met hun structuren getoond, en **Stap in**, **Stap over** en **Stap uit** gaan van C# naar C++ en terug.

De optie is de eigenschap `EnableUnmanagedDebugging` van het project. Wilt u deze voor slechts één startprofiel inschakelen, schrijf dan dit in `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Wat niet kan:

- Het werkt alleen op Windows x64. Op andere systemen wordt alleen de C#-code gedebugd.
- Het is bedoeld voor programma’s die u met F5 start, niet voor **Koppelen aan proces**.
- U kunt de waarden van C++-variabelen bekijken, maar niet wijzigen. Een controle-expressie kan alleen variabelen, leden en elementen noemen, zoals `a.b->c[1]`.
- Een onderbrekingspunt in C++-code kan geen voorwaarde hebben.
- Hot Reload is uitgeschakeld. De uitvoer **Foutopsporing** meldt dit.
- Het programma eindigt wanneer u de foutopsporing stopt. U kunt het niet ontkoppelen.
- C++-code zonder symbolen heeft geen broncode om in te stoppen.

C++/CLI-bibliotheken, die met `/clr` worden gebouwd, hebben de optie niet nodig: hun beheerde code wordt net als C# gedebugd.

De ontwikkelaars hebben dit in de IDE geprobeerd op Windows x64, met een testversie van 6.0.0 en de bijbehorende debugger. Ik heb het niet geprobeerd.

Wilt u de C++-bibliotheek ook in OpenDevelop openen en bouwen, zie dan [C++-projecten](cpp-projects.md).

## Code wijzigen terwijl het programma wordt uitgevoerd {#change-code-while-it-runs}

**Foutopsporing > Hot Reload starten** start het programma met Hot Reload, als het soort project dit ondersteunt. Bewerk de code en kies **Foutopsporing > Hot Reload-wijzigingen toepassen**. Via **Extra > Opties > Foutopsporing > Algemeen** kunnen wijzigingen ook bij elke keer opslaan worden toegepast. Hot Reload is uitgeschakeld wanneer u [ook C++-code debugt](#native-code).

Hot Reload voor C# werkt ook na **Foutopsporing > Koppelen aan proces**, als het programma is gestart met de omgevingsvariabele `DOTNET_MODIFIABLE_ASSEMBLIES=debug` en de build in de uitvoermap van uw project is. Ik heb dit op macOS geprobeerd met een console-app: een wijziging die niet was opgeslagen, werd toegepast. Op Linux is het niet uitgevoerd. Wanneer het programma geen wijzigingen kan overnemen, bijvoorbeeld omdat de variabele ontbreekt, bevat de uitvoer **Foutopsporing** een regel die begint met “No Hot Reload:” en de reden geeft. Zie voor containers [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Meer vensters en opdrachten {#more-debugger-windows}

Ik heb dit deel geprobeerd in een testversie van 6.0.0 op macOS met Apple silicon, met een kleine console-app, via de automatisering van de IDE. Wat ik niet heb geprobeerd, is aangegeven. De eigen tests van het project voor deze functies worden op Windows en macOS uitgevoerd. Op Linux wordt alleen de basisfoutopsporing gecontroleerd.

**Meer vensters.** **Auto**, **Parallelle stacks**, **Geheugen**, **Registers** en **Disassembly** zijn nieuw. **Snel controleren** (Shift+F9) evalueert een expressie en volgt deze terwijl u stappen uitvoert. In het venster **Threads** kunt u threads bevriezen, van thread wisselen en de threads markeren die u wilt terugvinden; het markeren heb ik niet geprobeerd.

- **Taken** toont de onvoltooide taken van het programma: de `async`-methoden die bij een `await` wachten en de taken die een thread uitvoert. Met de lijst boven in **Parallelle stacks** wisselt u tussen threads en taken.
- **Parallelle controle** toont de waarden van uw expressies in elke aanroep van de huidige methode, in alle threads.
- **Stacktrace-verkenner** neemt een stacktrace die u plakt, bijvoorbeeld uit een logboek. Dubbelklik op een regel om naar de code ervan in de geopende oplossing te gaan. Een pad van een andere computer wordt aan de hand van de bestandsnaam gevonden.
- **Live visuele structuur** en **Live eigenschappenverkenner** tonen de elementen van een actief WPF-programma en hun eigenschappen. Start het programma met Hot Reload. Met **Element selecteren** kunt u op een element in het programma klikken om het in de structuur te vinden, en u kunt daar een lokale waarde wijzigen. Zolang het programma is onderbroken, tonen ze niets nieuws. Deze twee heb ik niet geprobeerd.

  Vanaf 6.0.1 verschijnen er twee knoppen hiervoor wanneer u de Hot Reload-badge in de titelbalk van het actieve programma aanwijst. **Live visuele structuur** haalt de IDE met dat venster naar voren, en **Element selecteren** start of beëindigt het aanwijzen van een element.

Het venster **Registers** bevat ook de vectorregisters en de besturingsregisters voor drijvende komma: `V0` tot en met `V31` op ARM64 en `XMM0` tot en met `XMM15` op x64. Een 32-bits x86-programma heeft er geen. Ze worden alleen getoond zolang het bovenste frame van de aanroepstack is geselecteerd. De knopinfo van een vectorregister geeft het weer als doubles, floats en gehele getallen. Ik heb `V0` tot en met `V31` gezien op macOS met Apple silicon; x64 is niet geprobeerd.

**Consoleprogramma’s in de terminal.** Een consoleprogramma dat u debugt, wordt uitgevoerd in het venster **Terminal**, waar u de invoer kunt typen. Het venster blijft op de voorgrond tijdens de foutopsporing en nadat het programma is geëindigd. Wilt u de uitvoer in plaats daarvan in de uitvoer **Foutopsporing**, schakel dan **Consoleprogramma's uitvoeren in het venster Terminal, dat hun invoer ontvangt** uit in **Extra > Opties > Foutopsporing**. Als het programma niet kon worden gestart, komt in plaats daarvan de uitvoer **Foutopsporing** op de voorgrond, met de reden. Een programma dat niet kan worden gestart, heb ik niet geprobeerd.

Op macOS en Linux draait ook een consoleprogramma dat u zonder foutopsporing start (Ctrl+F5, op macOS Alt+F5) in het deelvenster **Terminal**, volgens dezelfde optie. Op Windows houdt het een eigen consolevenster. **Proces stoppen** (Shift+F5) is niet beschikbaar voor zo'n programma: druk op Ctrl+C in het tabblad ervan of sluit het tabblad.

**Een waarde wijzigen.** Geef in het venster **Lokale variabelen** een lokale variabele een nieuwe waarde. U kunt daar ook de leden en matrixelementen van een uitgevouwen waarde wijzigen. Het wijzigen in **Controle**, **Snel controleren** en de knopinfo is niet geprobeerd.

**Een waarde zoeken.** **Lokale variabelen**, **Auto** en **Controle** hebben een zoekbalk die naar een naam, een waarde of een type zoekt, ook in uitgevouwen waarden. De zoekbalk is verborgen totdat u deze nodig hebt: druk op Ctrl+F (Cmd+F op macOS) in het venster, of klik met de rechtermuisknop naast de rijen en kies **Zoeken** in het menu. Met Escape sluit u de zoekbalk en worden alle waarden weer getoond. **Waarden hexadecimaal tonen** in het contextmenu van een waarde wijzigt hoe alle getallen worden weergegeven.

**Verzamelingen.** De visualizer van een lijst of een matrix toont één rij voor elk item en één kolom voor elk van de leden ervan. U kunt de rijen filteren en sorteren en ze naar een CSV-bestand exporteren. Ik heb dit niet geprobeerd.

**Onderbrekingspunten die meer doen.** Klik met de rechtermuisknop op een onderbrekingspunt om het **Tijdelijk** te maken, zodat het wordt verwijderd zodra het programma erop is gestopt, om het met **Filter** tot een thread of proces te beperken, of om het met **Wachten op** op een ander onderbrekingspunt te laten wachten. Geef onderbrekingspunten **Labels** om ze te groeperen in het venster **Onderbrekingspunten**. Met het selectievakje van een groep schakelt u alle onderbrekingspunten ervan in of uit. **Onderbrekingspunten exporteren** en **Onderbrekingspunten importeren** slaan ze op in een bestand en lezen ze weer in. **Filter** en **Wachten op** heb ik niet geprobeerd.

**Door het programma gaan.** **Uitvoeren tot cursor afdwingen** gaat naar de regel met de cursor en negeert de onderbrekingspunten onderweg. **Volgende instructie weergeven** gaat terug naar de instructie die als volgende wordt uitgevoerd, nadat u andere code hebt bekeken. De werkbalk **Foutopsporing** toont de threads en de stackframes zolang het programma is onderbroken. Van deze drie heb ik alleen de eerste geprobeerd.

**Een tweede exemplaar.** **Foutopsporing > Nieuw exemplaar starten** in het contextmenu van een project start het nogmaals, naast de programma’s die u al debugt.

**Broncodegeneratoren.** Een generator- of analyzerproject met een `DebugRoslynComponent`-startprofiel start met F5, en onderbrekingspunten erin worden bereikt. Ik heb dit niet geprobeerd.

**Onderbrekingspunten en stappen.** Een functieonderbrekingspunt stopt in een methode op basis van de naam: **Foutopsporing > Nieuw functieonderbrekingspunt**. Een momentopnamepunt legt de variabelen vast zonder het programma te stoppen, in het venster **Momentopnamen**. **Foutopsporing > Stap in specifieke aanroep** toont de aanroepen op de regel, en u kiest in welke u wilt stappen. **Run to Click** toont een pijl naast een regel zolang het programma is onderbroken; na een klik wordt het programma tot daar uitgevoerd. De optie die de andere threads onderbroken houdt terwijl u stappen uitvoert, is niet geprobeerd.

**In de editor.** Zolang het programma is onderbroken, verschijnen de waarden van de variabelen in kleine gekleurde ballonnen achter de regels die ze gebruiken: blauwgrijs voor een waarde, oranje voor een waarde die sinds de vorige stop is veranderd en lichtgroen voor de tijd die een stap duurde. Een waarde die niet in de breedte van de editor past, wordt ingekort of weggelaten; een bredere editor toont dus meer. Wilt u de waarden niet zien, schakel dan **Waarden van variabelen aan het regeleinde tonen tijdens foutopsporing** uit in **Extra > Opties > Foutopsporing**.

PerfTips tonen hoelang een stap duurde, en een gegevenstip kan aan de regel worden vastgemaakt. Voor JSON-tekenreeksen is er een visualizer die ze als structuur toont. De visualizers voor HTML en afbeeldingen zijn niet geprobeerd.

**Uitzonderingen.** Wanneer een uitzondering het programma stopt, toont een kaart onder de regel het type en het bericht, in plaats van een dialoogvenster.

**Bibliotheken.** De debugger zoekt de oorspronkelijke symbolen van een bibliotheek in uw symboolmappen en, als u dat inschakelt, op symboolservers. Hij toont de oorspronkelijke broncode voordat hij terugvalt op [decompileren](#decompiled-code). Ik heb dit geprobeerd met Newtonsoft.Json. Broncode die in een PDB is ingesloten, wordt ook getoond; dat is niet geprobeerd.

**Geheugendumps.** **Foutopsporing > Geheugendump debuggen** opent een dumpbestand, zodat u de threads, stacks en variabelen ervan kunt lezen. De dump moet van hetzelfde besturingssysteem en dezelfde architectuur komen als de IDE. Ik heb een dump geopend die de .NET-runtime schreef toen een programma crashte (`DOTNET_DbgEnableMiniDump=1`), en een die ik op een onderbrekingspunt had opgeslagen met **Foutopsporing > Dump opslaan als**.

**Alleen mijn code.** De optie in **Extra > Opties > Foutopsporing** is in het begin ingeschakeld. Is de optie uitgeschakeld, dan gaat **Stap in** [bibliotheken in](#decompiled-code).

## Als een onderbrekingspunt niet wordt bereikt {#if-a-breakpoint-is-not-hit}

- Bouw de configuratie Debug. Release-code is geoptimaliseerd, waardoor een regel misschien niet meer zelfstandig bestaat.
- Bouw opnieuw als de code sinds de laatste build is gewijzigd.
