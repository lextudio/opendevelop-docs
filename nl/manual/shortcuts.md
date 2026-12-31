# Sneltoetsen

Vanaf 6.0.1 kiest u een toetsenschema in **Extra > Opties > Algemeen > Toetsenbord**, bij **Schema**:

- **Visual Studio** is de standaard, ook na een update. De toetsen ervan staan in de eerste tabellen, vanaf [Bestanden](#files).
- **[SharpDevelop](#sharpdevelop)** heeft de toetsen van 6.0.0. Kies dit schema om ze terug te krijgen.
- **[Rider](#rider)** heeft de toetsen van dat programma.

Sneltoetsen die u zelf hebt gewijzigd, blijven behouden. Op dezelfde pagina kunt u elke sneltoets wijzigen en uw toetsen als eigen schema opslaan.

Een komma betekent de ene toets na de andere, een puntkomma scheidt twee toetsen die hetzelfde doen, en `/` scheidt de opdrachten van een rij. Een streepje betekent dat er geen toets is. Toetsenborden en bureaubladomgevingen kunnen sommige toetsen zelf gebruiken: zie [macOS](#macos), [Linux](#linux) en [Windows](#windows).

## Bestanden {#files}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Een bestand maken | **Bestand > Nieuw > Bestand** | Ctrl+N | Cmd+N |
| Een oplossing maken | **Bestand > Nieuw > Oplossing** | Ctrl+Shift+N | Cmd+Shift+N |
| Een nieuw item aan een project toevoegen | **Toevoegen > Nieuw item** | Ctrl+Shift+A | Cmd+Shift+A |
| Een bestaand bestand aan een project toevoegen | **Toevoegen > Bestaand item** | Alt+Shift+A | Cmd+Option+A |
| Een bestand openen | **Bestand > Openen > Bestand** | Ctrl+O | Cmd+O |
| Een project of oplossing openen | **Bestand > Openen > Project/Oplossing** | Ctrl+Shift+O | Cmd+Shift+O |
| Opslaan | **Bestand > Opslaan** | Ctrl+S | Cmd+S |
| Alles opslaan | **Bestand > Alles opslaan** | Ctrl+Shift+S | Cmd+Shift+S |
| Het bestand sluiten | **Bestand > Sluiten > Bestand** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| De oplossing sluiten | **Bestand > Sluiten > Oplossing** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Het bestand opnieuw van schijf laden | **Bestand > Bestand opnieuw laden** | – | – |
| Afdrukken | **Bestand > Afdrukken** | Ctrl+P | Cmd+P |

## Bewerken {#editing}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Ongedaan maken, opnieuw | **Bewerken > Ongedaan maken**, **Bewerken > Opnieuw** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Knippen, kopiëren, plakken | **Bewerken > Knippen**, **Kopiëren**, **Plakken** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Plakken uit de klembordgeschiedenis | **Bewerken > Invoegen > Plakken uit klembordring** | Ctrl+Shift+V | Cmd+Shift+V |
| Een nieuwe GUID invoegen | **Bewerken > Invoegen > Nieuwe GUID invoegen** | Ctrl+Shift+G | Cmd+Shift+G |
| Alles selecteren | **Bewerken > Alles selecteren** | Ctrl+A | Cmd+A |
| De regel verwijderen | **Regel verwijderen** | Ctrl+Shift+L | Cmd+Shift+L |
| De selectie omgeven met code | **Bewerken > Indeling > Omgeven met** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| De selectie als opmerking markeren | **Bewerken > Indeling > Regio als opmerking markeren** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Inspringen | **Bewerken > Indeling > Inspringen** | Ctrl+I | Cmd+I |
| Opnieuw opmaken | **Bewerken > Indeling > Opnieuw opmaken** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| De using-instructies verwijderen en sorteren | **Using-instructies verwijderen en sorteren** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Snelle oplossingen weergeven | Het gloeilampje | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Het blok bij de cursor in- of uitvouwen | **Bewerken > Vouwen > In- of uitvouwen** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| Alle blokken in- of uitvouwen | **Bewerken > Vouwen > Alles in- of uitvouwen** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| De hoofdteksten van methoden invouwen | **Bewerken > Vouwen > Alleen definities weergeven** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## Zoeken en navigeren {#search-and-navigation}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Zoeken | **Zoeken > Zoeken** | Ctrl+Shift+F | Cmd+Shift+F |
| De volgende overeenkomst zoeken | **Zoeken > Volgende zoeken** | F3 | F3 |
| Vervangen | **Zoeken > Vervangen** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| Naar een regel, type of bestand gaan | **Zoeken > Ga naar** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Naar de definitie gaan | **Zoeken > Ga naar definitie** | F12 | F12 |
| Naar de definitie van het type gaan | **Ga naar typedefinitie** | – | – |
| Alle toepassingen vinden | **Zoeken > Verwijzingen zoeken** | Shift+F12 | Shift+F12 |
| De aanroepers zoeken | **Aanroepers zoeken** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Naar de implementatie gaan | **Zoeken > Ga naar implementatie** | Ctrl+F12 | Cmd+F12 |
| Afgeleide symbolen zoeken | **Zoeken > Afgeleide symbolen zoeken** | F6 | F6 |
| Basissymbolen zoeken | **Zoeken > Basissymbolen zoeken** | Alt+Home | Option+Home |
| Naar de bijbehorende accolade gaan | **Zoeken > Ga naar bijbehorende accolade** | Ctrl+] | Cmd+] |
| Teruggaan, vooruitgaan | **Terug navigeren**, **Vooruit navigeren** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| De naam van een symbool wijzigen | **Zoeken > Naam wijzigen** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Een bladwijzer instellen of verwijderen | **Zoeken > Bladwijzer aan/uit** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Naar de volgende of vorige bladwijzer gaan | **Zoeken > Volgende bladwijzer**, **Vorige bladwijzer** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Alle bladwijzers verwijderen | **Zoeken > Alle bladwijzers verwijderen** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Bouwen en foutopsporing {#building-and-debugging}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| De oplossing bouwen | **Bouwen > Oplossing bouwen** | Ctrl+Shift+B | Cmd+Shift+B |
| De oplossing herbouwen | **Bouwen > Oplossing herbouwen** | Alt+F8 | Option+F8 |
| Het geselecteerde project bouwen of herbouwen | De opdrachten voor het project in het menu **Bouwen** | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Een lopende build stoppen | **Bouwen > Bouwen afbreken** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Uitvoeren, of na een stop doorgaan | **Foutopsporing > Uitvoeren**, **Foutopsporing voortzetten** | F5 / F5 | F5 / F5 |
| Uitvoeren zonder de debugger | **Foutopsporing > Uitvoeren zonder foutopsporing** | Ctrl+F5 | Option+F5 |
| De laatste build uitvoeren | **Foutopsporing > Laatste build uitvoeren** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Het programma stoppen | **Foutopsporing > Proces stoppen** | Shift+F5 | Shift+F5 |
| Het programma onderbreken | **Foutopsporing > Onderbreken** | Ctrl+Alt+Break | Cmd+Option+Break |
| Koppelen aan een actief programma | **Foutopsporing > Koppelen aan proces** | Ctrl+Alt+P | Cmd+Option+P |
| Codewijzigingen toepassen op het actieve programma | **Hot Reload-wijzigingen toepassen** | Alt+F10 | Option+F10 |
| Stap over, in, uit | **Foutopsporing > Stap over**, **Stap in**, **Stap uit** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| In één aanroep van de regel stappen | **Stap in specifieke aanroep** | Shift+Alt+F11 | Shift+Option+F11 |
| Een onderbrekingspunt instellen of verwijderen | **Foutopsporing > Onderbrekingspunt aan/uit** | F9 | F9 |
| Uitvoeren tot de regel van de cursor tijdens het opsporen van fouten (vanaf 6.0.1) | **Uitvoeren tot de cursor** | Ctrl+F10 | Cmd+F10 |
| Uitvoeren tot de regel van de cursor en onderbrekingspunten negeren | **Uitvoeren tot cursor afdwingen** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| De instructie van een andere regel als volgende uitvoeren | **Huidige instructie instellen** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| Teruggaan naar de regel die als volgende wordt uitgevoerd | **Volgende instructie weergeven** | Alt+Num * | Option+Num * |
| Een waarde bekijken terwijl het programma stilstaat | **Quick Watch** | Shift+F9 | Shift+F9 |
| Code verzenden naar [C# of F# Interactive](interactive.md) | **Bewerken > Verzenden naar C# Interactive**, **Verzenden naar F# Interactive** | Alt+Enter | Option+Enter |
| Een expressie controleren | **Foutopsporing > Controle-expressie toevoegen** | Ctrl+F7 | Cmd+F7 |

Vanaf 6.0.1 opent Shift+F10 of de menutoets het contextmenu in het venster **Projecten** en in de vensters van het foutopsporingsprogramma. In de editor opent het menu bij de cursor.

## Vensters {#windows-and-pads}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Het venster Eigenschappen weergeven | **Weergave > Eigenschappen** | F4 | F4 |
| Het venster Projecten weergeven | **Weergave > Projecten** | Ctrl+Alt+L | Cmd+Option+L |
| Het venster Hulpprogramma's weergeven | **Weergave > Hulpprogramma's** | Ctrl+Alt+X | Cmd+Option+X |
| Het venster Uitvoer weergeven | **Weergave > Uitvoer** | Ctrl+Alt+O | Cmd+Option+O |
| Het venster Overzicht weergeven | **Weergave > Overzicht** | Ctrl+Alt+T | Cmd+Option+T |
| De Foutenlijst weergeven | **Weergave > Foutenlijst** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| De Takenlijst weergeven | **Weergave > Takenlijst** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Het venster Zoekresultaten weergeven | **Weergave > Hulpprogramma's > Zoekresultaten** | – | – |
| Het venster Bladwijzers weergeven | **Weergave > Hulpprogramma's > Bladwijzers** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Het venster Unittests weergeven | **Weergave > Hulpprogramma's > Unittests** | – | – |
| Het venster Git-wijzigingen weergeven | **Weergave > Git-wijzigingen** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| De Git Workbench openen | **Git Workbench** | – | – |
| De vensters van de debugger weergeven: Onderbrekingspunten, Aanroepstack, Threads | **Weergave > Foutopsporing** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| De vensters van de debugger weergeven: Geladen modules, Registers, Disassembly | **Weergave > Foutopsporing** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| De vensters van de debugger weergeven: Processen, Console | **Weergave > Foutopsporing** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| De terminal weergeven | **Weergave > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Een andere terminal starten | **Weergave > Nieuwe terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Naar het volgende of vorige tabblad gaan | **Venster > Volgend venster**, **Vorig venster** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| Een voorbeeldtabblad open houden | **Venster > Tabblad open houden** | Ctrl+Alt+Home | Cmd+Option+Home |
| Volledig scherm | **Volledig scherm** | Alt+Shift+Enter | Option+Shift+Enter |
| De code van een Windows Forms-ontwerp weergeven | **Code weergeven** | F7 | F7 |
| De opties openen | **Extra > Opties** | – | – |
| Contexthelp | **Help > Contexthelp** | F1 | F1 |
| Help-onderwerpen | **Help > Help-onderwerpen** | Alt+F1 | Option+F1 |

## Schema SharpDevelop {#sharpdevelop}

Dit zijn de toetsen van 6.0.0.

### Bestanden {#sd-files}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Een bestand maken | **Bestand > Nieuw > Bestand** | Ctrl+N | Cmd+N |
| Een oplossing maken | **Bestand > Nieuw > Oplossing** | Ctrl+Shift+N | Cmd+Shift+N |
| Een bestand openen | **Bestand > Openen > Bestand** | Ctrl+O | Cmd+O |
| Een project of oplossing openen | **Bestand > Openen > Project/Oplossing** | Ctrl+Shift+O | Cmd+Shift+O |
| Opslaan | **Bestand > Opslaan** | Ctrl+S | Cmd+S |
| Alles opslaan | **Bestand > Alles opslaan** | Ctrl+Shift+S | Cmd+Shift+S |
| Het bestand sluiten | **Bestand > Sluiten > Bestand** | Ctrl+F4 | Cmd+F4 |
| De oplossing sluiten | **Bestand > Sluiten > Oplossing** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Het bestand opnieuw van schijf laden | **Bestand > Bestand opnieuw laden** | Ctrl+Shift+U | Cmd+Shift+U |
| Afdrukken | **Bestand > Afdrukken** | Ctrl+P | Cmd+P |

### Bewerken {#sd-editing}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Ongedaan maken, opnieuw | **Bewerken > Ongedaan maken**, **Bewerken > Opnieuw** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Knippen, kopiëren, plakken | **Bewerken > Knippen**, **Kopiëren**, **Plakken** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Plakken uit de klembordgeschiedenis | **Bewerken > Invoegen > Plakken uit klembordring** | Ctrl+Shift+V | Cmd+Shift+V |
| Een nieuwe GUID invoegen | **Bewerken > Invoegen > Nieuwe GUID invoegen** | Ctrl+Shift+G | Cmd+Shift+G |
| Alles selecteren | **Bewerken > Alles selecteren** | Ctrl+A | Cmd+A |
| De regel verwijderen | **Regel verwijderen** | Ctrl+D | Cmd+D |
| De selectie omgeven met code | **Bewerken > Indeling > Omgeven met** | Ctrl+J | Cmd+J |
| De selectie als opmerking markeren | **Bewerken > Indeling > Regio als opmerking markeren** | Ctrl+/ | Cmd+/ |
| Inspringen | **Bewerken > Indeling > Inspringen** | Ctrl+I | Cmd+I |
| Opnieuw opmaken | **Bewerken > Indeling > Opnieuw opmaken** | Ctrl+Shift+I | Cmd+Shift+I |
| Snelle oplossingen weergeven | Het gloeilampje | Ctrl+T | Cmd+T |
| Het blok bij de cursor in- of uitvouwen | **Bewerken > Vouwen > In- of uitvouwen** | Ctrl+Shift+M | Cmd+Shift+M |
| Alle blokken in- of uitvouwen | **Bewerken > Vouwen > Alles in- of uitvouwen** | Ctrl+Shift+L | Cmd+Shift+L |
| De hoofdteksten van methoden invouwen | **Bewerken > Vouwen > Alleen definities weergeven** | Ctrl+Shift+P | Cmd+Shift+P |

### Zoeken en navigeren {#sd-search-and-navigation}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Zoeken | **Zoeken > Zoeken** | Ctrl+Shift+F | Cmd+Shift+F |
| De volgende overeenkomst zoeken | **Zoeken > Volgende zoeken** | F3 | F3 |
| Vervangen | **Zoeken > Vervangen** | Ctrl+H | Control+H |
| Naar een regel, type of bestand gaan | **Zoeken > Ga naar** | Ctrl+G | Cmd+G |
| Naar de definitie gaan | **Zoeken > Ga naar definitie** | Ctrl+Enter | Cmd+Enter |
| Alle toepassingen vinden | **Zoeken > Verwijzingen zoeken** | F12 | F12 |
| Naar de implementatie gaan | **Zoeken > Ga naar implementatie** | Ctrl+F12 | Cmd+F12 |
| Afgeleide symbolen zoeken | **Zoeken > Afgeleide symbolen zoeken** | F6 | F6 |
| Basissymbolen zoeken | **Zoeken > Basissymbolen zoeken** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| Naar de bijbehorende accolade gaan | **Zoeken > Ga naar bijbehorende accolade** | Ctrl+B | Cmd+B |
| De naam van een symbool wijzigen | **Zoeken > Naam wijzigen** | Ctrl+R | Cmd+R |
| Een bladwijzer instellen of verwijderen | **Zoeken > Bladwijzer aan/uit** | Ctrl+M | Control+M |
| Naar de volgende of vorige bladwijzer gaan | **Zoeken > Volgende bladwijzer**, **Vorige bladwijzer** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Bouwen en fouten opsporen {#sd-building-and-debugging}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| De oplossing bouwen | **Bouwen > Oplossing bouwen** | F8 | F8 |
| De oplossing herbouwen | **Bouwen > Oplossing herbouwen** | Alt+F8 | Option+F8 |
| Het geselecteerde project bouwen of herbouwen | De opdrachten voor het project in het menu **Bouwen** | F9 / Alt+F9 | F9 / Option+F9 |
| Een lopende build stoppen | **Bouwen > Bouwen afbreken** | Pause | Pause |
| Uitvoeren, of na een stop doorgaan | **Foutopsporing > Uitvoeren**, **Foutopsporing voortzetten** | F5 / F5 | F5 / F5 |
| Uitvoeren zonder de debugger | **Foutopsporing > Uitvoeren zonder foutopsporing** | Ctrl+F5 | Control+F5 |
| De laatste build uitvoeren | **Foutopsporing > Laatste build uitvoeren** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Het programma stoppen | **Foutopsporing > Proces stoppen** | Shift+F5 | Shift+F5 |
| Stap over, in, uit | **Foutopsporing > Stap over**, **Stap in**, **Stap uit** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| In één aanroep van de regel stappen | **Stap in specifieke aanroep** | Shift+Alt+F11 | Shift+Option+F11 |
| Een onderbrekingspunt instellen of verwijderen | **Foutopsporing > Onderbrekingspunt aan/uit** | F7 | F7 |
| Uitvoeren tot de regel van de cursor tijdens het opsporen van fouten (vanaf 6.0.1) | **Uitvoeren tot de cursor** | Ctrl+F10 | Cmd+F10 |
| Uitvoeren tot de regel van de cursor en onderbrekingspunten negeren | **Uitvoeren tot cursor afdwingen** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Een waarde bekijken terwijl het programma stilstaat | **Quick Watch** | Shift+F9 | Shift+F9 |
| Code verzenden naar [C# of F# Interactive](interactive.md) | **Bewerken > Verzenden naar C# Interactive**, **Verzenden naar F# Interactive** | Alt+Enter | Option+Enter |
| Een expressie controleren | **Foutopsporing > Controle-expressie toevoegen** | Ctrl+F7 | Cmd+F7 |

### Vensters en deelvensters {#sd-windows-and-pads}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Het venster Eigenschappen weergeven | **Weergave > Eigenschappen** | F4 | F4 |
| De terminal weergeven | **Weergave > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Een andere terminal starten | **Weergave > Nieuwe terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Naar het volgende of vorige tabblad gaan | **Venster > Volgend venster**, **Vorig venster** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| Een voorbeeldtabblad open houden | **Venster > Tabblad open houden** | Ctrl+Alt+Home | Cmd+Option+Home |
| Contexthelp | **Help > Contexthelp** | F1 | F1 |
| Help-onderwerpen | **Help > Help-onderwerpen** | Alt+F1 | Option+F1 |

## Schema Rider {#rider}

Alleen de opdrachten die in dit schema een toets hebben, worden vermeld.

### Bestanden {#rider-files}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Een bestand maken | **Bestand > Nieuw > Bestand** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Een bestand openen | **Bestand > Openen > Bestand** | Ctrl+O | Cmd+O |
| Een project of oplossing openen | **Bestand > Openen > Project/Oplossing** | Ctrl+Shift+O | Cmd+Shift+O |
| Opslaan | **Bestand > Opslaan** | Ctrl+S | Cmd+S |
| Alles opslaan | **Bestand > Alles opslaan** | Ctrl+Shift+S | Cmd+Shift+S |
| Het bestand sluiten | **Bestand > Sluiten > Bestand** | Ctrl+F4 | Cmd+F4 |
| De oplossing sluiten | **Bestand > Sluiten > Oplossing** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Afdrukken | **Bestand > Afdrukken** | Ctrl+P | Cmd+P |

### Bewerken {#rider-editing}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Ongedaan maken, opnieuw | **Bewerken > Ongedaan maken**, **Bewerken > Opnieuw** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Knippen, kopiëren, plakken | **Bewerken > Knippen**, **Kopiëren**, **Plakken** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Plakken uit de klembordgeschiedenis | **Bewerken > Invoegen > Plakken uit klembordring** | Ctrl+Shift+V | Cmd+Shift+V |
| Een nieuwe GUID invoegen | **Bewerken > Invoegen > Nieuwe GUID invoegen** | Ctrl+Shift+G | Cmd+Shift+G |
| Alles selecteren | **Bewerken > Alles selecteren** | Ctrl+A | Cmd+A |
| De selectie omgeven met code | **Bewerken > Indeling > Omgeven met** | Ctrl+Alt+T | Cmd+Option+T |
| De selectie als opmerking markeren | **Bewerken > Indeling > Regio als opmerking markeren** | Ctrl+/ | Cmd+/ |
| Inspringen | **Bewerken > Indeling > Inspringen** | Ctrl+Alt+I | Cmd+Option+I |
| Opnieuw opmaken | **Bewerken > Indeling > Opnieuw opmaken** | Ctrl+Alt+L | Cmd+Option+L |
| Snelle oplossingen weergeven | Het gloeilampje | Alt+Enter | Option+Enter |
| Het blok bij de cursor in- of uitvouwen | **Bewerken > Vouwen > In- of uitvouwen** | Ctrl+. | Cmd+. |
| Alle blokken in- of uitvouwen | **Bewerken > Vouwen > Alles in- of uitvouwen** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| De hoofdteksten van methoden invouwen | **Bewerken > Vouwen > Alleen definities weergeven** | Ctrl+Shift+P | Cmd+Shift+P |

### Zoeken en navigeren {#rider-search-and-navigation}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Zoeken | **Zoeken > Zoeken** | Ctrl+Shift+F | Cmd+Shift+F |
| De volgende overeenkomst zoeken | **Zoeken > Volgende zoeken** | F3 | F3 |
| Vervangen | **Zoeken > Vervangen** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| Naar een regel, type of bestand gaan | **Zoeken > Ga naar** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| Naar de definitie gaan | **Zoeken > Ga naar definitie** | Ctrl+B | Cmd+B |
| Naar de definitie van het type gaan | **Ga naar typedefinitie** | Ctrl+Shift+B | Cmd+Shift+B |
| Alle toepassingen vinden | **Zoeken > Verwijzingen zoeken** | Alt+F7 | Option+F7 |
| Naar de implementatie gaan | **Zoeken > Ga naar implementatie** | Ctrl+Alt+B | Cmd+Option+B |
| Afgeleide symbolen zoeken | **Zoeken > Afgeleide symbolen zoeken** | F6 | F6 |
| Basissymbolen zoeken | **Zoeken > Basissymbolen zoeken** | Ctrl+U | Cmd+U |
| Naar de bijbehorende accolade gaan | **Zoeken > Ga naar bijbehorende accolade** | Ctrl+Shift+M | Cmd+Shift+M |
| Teruggaan, vooruitgaan | **Terug navigeren**, **Vooruit navigeren** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| De naam van een symbool wijzigen | **Zoeken > Naam wijzigen** | Shift+F6 | Shift+F6 |
| Een bladwijzer instellen of verwijderen | **Zoeken > Bladwijzer aan/uit** | F11 | F11 |

### Bouwen en fouten opsporen {#rider-building-and-debugging}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| De oplossing bouwen | **Bouwen > Oplossing bouwen** | Ctrl+F9 | Cmd+F9 |
| Een lopende build stoppen | **Bouwen > Bouwen afbreken** | Pause | Pause |
| Uitvoeren, of na een stop doorgaan | **Foutopsporing > Uitvoeren**, **Foutopsporing voortzetten** | Shift+F9 / F9 | Shift+F9 / F9 |
| Uitvoeren zonder de debugger | **Foutopsporing > Uitvoeren zonder foutopsporing** | Shift+F10 | Shift+F10 |
| De laatste build uitvoeren | **Foutopsporing > Laatste build uitvoeren** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Het programma stoppen | **Foutopsporing > Proces stoppen** | Ctrl+F2 | Cmd+F2 |
| Koppelen aan een actief programma | **Foutopsporing > Koppelen aan proces** | Ctrl+Alt+F5 | – |
| Stap over, in, uit | **Foutopsporing > Stap over**, **Stap in**, **Stap uit** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| In één aanroep van de regel stappen | **Stap in specifieke aanroep** | Shift+F7 | Shift+F7 |
| Een onderbrekingspunt instellen of verwijderen | **Foutopsporing > Onderbrekingspunt aan/uit** | Ctrl+F8 | Cmd+F8 |
| Uitvoeren tot de regel van de cursor tijdens het opsporen van fouten (vanaf 6.0.1) | **Uitvoeren tot de cursor** | Alt+F9 | Option+F9 |
| Uitvoeren tot de regel van de cursor en onderbrekingspunten negeren | **Uitvoeren tot cursor afdwingen** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Een waarde bekijken terwijl het programma stilstaat | **Quick Watch** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Code verzenden naar [C# of F# Interactive](interactive.md) | **Bewerken > Verzenden naar C# Interactive**, **Verzenden naar F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Een expressie controleren | **Foutopsporing > Controle-expressie toevoegen** | Ctrl+F7 | Cmd+F7 |

### Vensters en deelvensters {#rider-windows-and-pads}

| Om dit te doen | Opdracht | Windows, Linux | macOS |
|---|---|---|---|
| Het venster Eigenschappen weergeven | **Weergave > Eigenschappen** | F4 | F4 |
| Het venster Projecten weergeven | **Weergave > Projecten** | Alt+1 | Cmd+1 |
| Het venster Uitvoer weergeven | **Weergave > Uitvoer** | Alt+4 | Cmd+4 |
| Het venster Overzicht weergeven | **Weergave > Overzicht** | Alt+7 | Cmd+7 |
| De Foutenlijst weergeven | **Weergave > Foutenlijst** | Alt+6 | Cmd+6 |
| Het venster Zoekresultaten weergeven | **Weergave > Hulpprogramma's > Zoekresultaten** | Alt+3 | Cmd+3 |
| Het venster Bladwijzers weergeven | **Weergave > Hulpprogramma's > Bladwijzers** | Shift+F11 | Shift+F11 |
| Het venster Unittests weergeven | **Weergave > Hulpprogramma's > Unittests** | Alt+Shift+8 | Cmd+Shift+8 |
| Het venster Git-wijzigingen weergeven | **Weergave > Git-wijzigingen** | Alt+0 | Cmd+0 |
| De Git Workbench openen | **Git Workbench** | Alt+9 | Cmd+9 |
| De vensters van de debugger weergeven: Onderbrekingspunten, Aanroepstack, Threads | **Weergave > Foutopsporing** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| De terminal weergeven | **Weergave > Terminal** | Alt+F12 | Option+F12 |
| Een andere terminal starten | **Weergave > Nieuwe terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Naar het volgende of vorige tabblad gaan | **Venster > Volgend venster**, **Vorig venster** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| Een voorbeeldtabblad open houden | **Venster > Tabblad open houden** | Ctrl+Alt+Home | Cmd+Option+Home |
| De opties openen | **Extra > Opties** | Ctrl+Alt+S | Cmd+Option+S |
| Contexthelp | **Help > Contexthelp** | F1 | F1 |
| Help-onderwerpen | **Help > Help-onderwerpen** | Alt+F1 | Option+F1 |

## macOS {#macos}

In de tabellen noemt de kolom macOS de toetsen zoals een Mac ze noemt. De Control-toets werkt overal waar Command werkt, dus een toets waarvan macOS de combinatie met Command zelf houdt, is met Control geschreven.

- De F-toetsen bedienen de Mac totdat u Fn ingedrukt houdt of in de toetsenbordinstellingen van macOS **Gebruik de toetsen F1, F2 enz. als standaardfunctietoetsen** inschakelt.
- macOS toont met F11 het bureaublad. Wijzig die toets in de toetsenbordinstellingen of geef de opdracht een andere toets.
- Een Mac-toetsenbord heeft geen Pause- of Break-toets.

## Linux {#linux}

Linux heeft dezelfde toetsen als Windows. De desktopomgeving kan een toets afvangen voordat OpenDevelop hem ontvangt. Op Ubuntu opent Ctrl+Alt+T bijvoorbeeld een terminal, kan Ctrl+Alt+L het scherm vergrendelen, komt Ctrl+Alt+F10 niet aan, kunnen Ctrl+Alt+Left en Ctrl+Alt+Right van werkruimte wisselen, en verplaatsen, vergroten en maximaliseren Alt+F7, Alt+F8 en Alt+F10 vensters. Geef de opdracht een andere toets via **Extra > Opties > Algemeen > Toetsenbord**, of wijzig de toets van de desktop.

## Windows {#windows}

AltGr met een letter typt altijd het bijbehorende teken. Gebruik voor een sneltoets met Ctrl+Alt de linker Alt-toets.
