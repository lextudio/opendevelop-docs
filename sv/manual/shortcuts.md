# Kortkommandon

Från 6.0.1 väljer du ett tangentschema i **Verktyg > Inställningar > Allmänt > Tangentbord**, under **Tangentschema**:

- **Visual Studio** är standard, även efter en uppdatering. Dess tangenter finns i de första tabellerna, från [Filer](#files) och framåt.
- **[SharpDevelop](#sharpdevelop)** har tangenterna från 6.0.0. Välj det för att få tillbaka dem.
- **[Rider](#rider)** har tangenterna från det programmet.

Kortkommandon som du själv har ändrat behålls. Du kan ändra vilket kortkommando som helst på samma sida och spara dina tangenter som ett eget schema.

Ett komma betyder en tangent efter den andra, ett semikolon skiljer två tangenter som gör samma sak, och `/` skiljer kommandona på en rad. Ett streck betyder att det inte finns någon tangent. Tangentbord och skrivbordsmiljöer kan ta vissa tangenter: se [macOS](#macos), [Linux](#linux) och [Windows](#windows).

## Filer {#files}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Skapa en fil | **Arkiv > Nytt > Fil** | Ctrl+N | Cmd+N |
| Skapa en lösning | **Arkiv > Nytt > Lösning** | Ctrl+Shift+N | Cmd+Shift+N |
| Lägg till ett nytt objekt i ett projekt | **Lägg till > Nytt objekt** | Ctrl+Shift+A | Cmd+Shift+A |
| Lägg till en befintlig fil i ett projekt | **Lägg till > Befintligt objekt** | Alt+Shift+A | Cmd+Option+A |
| Öppna en fil | **Arkiv > Öppna > Fil** | Ctrl+O | Cmd+O |
| Öppna ett projekt eller en lösning | **Arkiv > Öppna > Projekt/lösning** | Ctrl+Shift+O | Cmd+Shift+O |
| Spara | **Arkiv > Spara** | Ctrl+S | Cmd+S |
| Spara alla | **Arkiv > Spara alla** | Ctrl+Shift+S | Cmd+Shift+S |
| Stäng filen | **Arkiv > Stäng > Fil** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Stäng lösningen | **Arkiv > Stäng > Lösning** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Läs in filen från disken igen | **Arkiv > Läs in filen igen** | – | – |
| Skriv ut | **Arkiv > Skriv ut** | Ctrl+P | Cmd+P |

## Redigering {#editing}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Ångra, gör om | **Redigera > Ångra**, **Redigera > Gör om** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Klipp ut, kopiera, klistra in | **Redigera > Klipp ut**, **Kopiera**, **Klistra in** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Klistra in från urklippshistoriken | **Redigera > Infoga > Klistra in från Urklippsringen** | Ctrl+Shift+V | Cmd+Shift+V |
| Infoga en ny GUID | **Redigera > Infoga > Infoga ny GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Markera allt | **Redigera > Välj alla** | Ctrl+A | Cmd+A |
| Ta bort raden | **Ta bort rad** | Ctrl+Shift+L | Cmd+Shift+L |
| Omge markeringen med kod | **Redigera > Format > Omge med** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Kommentera ut markeringen | **Redigera > Format > Kommentera område** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Gör indrag | **Redigera > Format > Gör indrag** | Ctrl+I | Cmd+I |
| Formatera om | **Redigera > Format > Formatera om** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Ta bort och sortera using-direktiven | **Ta bort och sortera using-direktiv** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Visa snabbkorrigeringar | Glödlampan | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Fäll ihop eller ut blocket vid insättningspunkten | **Redigera > Vikning > Växla vikning** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| Fäll ihop eller ut alla block | **Redigera > Vikning > Växla alla vikningar** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Fäll ihop metodkropparna | **Redigera > Vikning > Visa endast definitioner** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## Sökning och navigering {#search-and-navigation}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Sök | **Sök > Sök** | Ctrl+Shift+F | Cmd+Shift+F |
| Sök nästa träff | **Sök > Sök nästa** | F3 | F3 |
| Ersätt | **Sök > Ersätt** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| Gå till en rad, typ eller fil | **Sök > Gå till** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Gå till definitionen | **Sök > Gå till definition** | F12 | F12 |
| Gå till typens definition | **Gå till typdefinition** | – | – |
| Hitta alla användningar | **Sök > Hitta referenser** | Shift+F12 | Shift+F12 |
| Hitta anroparna | **Hitta anropare** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Gå till implementeringen | **Sök > Gå till implementering** | Ctrl+F12 | Cmd+F12 |
| Hitta härledda symboler | **Sök > Hitta härledda symboler** | F6 | F6 |
| Hitta bassymboler | **Sök > Hitta bassymboler** | Alt+Home | Option+Home |
| Gå till matchande klammerparentes | **Sök > Gå till matchande klammerparentes** | Ctrl+] | Cmd+] |
| Gå bakåt, gå framåt | **Navigera bakåt**, **Navigera framåt** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| Byt namn på en symbol | **Sök > Byt namn** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Ange eller ta bort ett bokmärke | **Sök > Växla bokmärke** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Gå till nästa eller föregående bokmärke | **Sök > Nästa bokmärke**, **Föregående bokmärke** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Ta bort alla bokmärken | **Sök > Ta bort alla bokmärken** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Bygga och felsöka {#building-and-debugging}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Bygg lösningen | **Bygg > Bygg lösning** | Ctrl+Shift+B | Cmd+Shift+B |
| Bygg om lösningen | **Bygg > Bygg om lösning** | Alt+F8 | Option+F8 |
| Bygg eller bygg om det markerade projektet | Kommandona för projektet på menyn **Bygg** | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Stoppa ett pågående bygge | **Bygg > Avbryt bygget** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Kör, eller fortsätt efter ett stopp | **Felsök > Kör**, **Fortsätt felsökningen** | F5 / F5 | F5 / F5 |
| Kör utan felsökaren | **Felsök > Kör utan felsökare** | Ctrl+F5 | Option+F5 |
| Kör det senaste bygget | **Felsök > Kör senaste bygge** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stoppa programmet | **Felsök > Stoppa process** | Shift+F5 | Shift+F5 |
| Pausa programmet | **Felsök > Bryt** | Ctrl+Alt+Break | Cmd+Option+Break |
| Anslut till ett program som körs | **Felsök > Anslut till process** | Ctrl+Alt+P | Cmd+Option+P |
| Tillämpa kodändringar på programmet som körs | **Tillämpa Hot Reload-ändringar** | Alt+F10 | Option+F10 |
| Stega över, in, ut | **Felsök > Stega över**, **Stega in**, **Stega ut** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Stega in i ett av anropen på raden | **Stega in i ett visst anrop** | Shift+Alt+F11 | Shift+Option+F11 |
| Ange eller ta bort en brytpunkt | **Felsök > Växla brytpunkt** | F9 | F9 |
| Kör till markörens rad under felsökning (från 6.0.1) | **Kör till markören** | Ctrl+F10 | Cmd+F10 |
| Kör till markörens rad och ignorera brytpunkter | **Framtvinga körning till markören** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Kör instruktionen på en annan rad härnäst | **Ange aktuell instruktion** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| Gå tillbaka till raden som körs härnäst | **Visa nästa instruktion** | Alt+Num * | Option+Num * |
| Titta på ett värde medan programmet är stoppat | **Quick Watch** | Shift+F9 | Shift+F9 |
| Skicka kod till [C# eller F# Interactive](interactive.md) | **Redigera > Skicka till C# Interactive**, **Skicka till F# Interactive** | Alt+Enter | Option+Enter |
| Bevaka ett uttryck | **Felsök > Lägg till bevakningsuttryck** | Ctrl+F7 | Cmd+F7 |

Från 6.0.1 öppnar Skift+F10 eller menytangenten snabbmenyn i panelen **Projekt** och i felsökningspanelerna. I redigeraren öppnas menyn vid markören.

## Fönster och paneler {#windows-and-pads}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Visa panelen Egenskaper | **Visa > Egenskaper** | F4 | F4 |
| Visa panelen Projekt | **Visa > Projekt** | Ctrl+Alt+L | Cmd+Option+L |
| Visa panelen Verktyg | **Visa > Verktyg** | Ctrl+Alt+X | Cmd+Option+X |
| Visa panelen Utdata | **Visa > Utdata** | Ctrl+Alt+O | Cmd+Option+O |
| Visa panelen Disposition | **Visa > Disposition** | Ctrl+Alt+T | Cmd+Option+T |
| Visa Fellistan | **Visa > Fellista** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Visa Uppgiftslistan | **Visa > Uppgiftslista** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Visa panelen Sökresultat | **Visa > Verktyg > Sökresultat** | – | – |
| Visa panelen Bokmärken | **Visa > Verktyg > Bokmärken** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Visa panelen Enhetstester | **Visa > Verktyg > Enhetstester** | – | – |
| Visa panelen Git-ändringar | **Visa > Git-ändringar** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Öppna Git Workbench | **Git Workbench** | – | – |
| Visa felsökarens paneler: Brytpunkter, Anropsstack, Trådar | **Visa > Felsök** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Visa felsökarens paneler: Inlästa moduler, Register, Disassemblering | **Visa > Felsök** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Visa felsökarens paneler: Processer, Konsol | **Visa > Felsök** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Visa terminalen | **Visa > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Starta en till terminal | **Visa > Ny terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Gå till nästa eller föregående flik | **Fönster > Nästa fönster**, **Föregående fönster** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| Behåll en förhandsflik öppen | **Fönster > Behåll fliken öppen** | Ctrl+Alt+Home | Cmd+Option+Home |
| Helskärm | **Helskärm** | Alt+Shift+Enter | Option+Shift+Enter |
| Visa koden för en Windows Forms-design | **Visa kod** | F7 | F7 |
| Öppna inställningarna | **Verktyg > Inställningar** | – | – |
| Kontextuell hjälp | **Hjälp > Kontextuell hjälp** | F1 | F1 |
| Hjälpämnen | **Hjälp > Hjälpämnen** | Alt+F1 | Option+F1 |

## Schemat SharpDevelop {#sharpdevelop}

Detta är tangenterna från 6.0.0.

### Filer {#sd-files}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Skapa en fil | **Arkiv > Nytt > Fil** | Ctrl+N | Cmd+N |
| Skapa en lösning | **Arkiv > Nytt > Lösning** | Ctrl+Shift+N | Cmd+Shift+N |
| Öppna en fil | **Arkiv > Öppna > Fil** | Ctrl+O | Cmd+O |
| Öppna ett projekt eller en lösning | **Arkiv > Öppna > Projekt/lösning** | Ctrl+Shift+O | Cmd+Shift+O |
| Spara | **Arkiv > Spara** | Ctrl+S | Cmd+S |
| Spara alla | **Arkiv > Spara alla** | Ctrl+Shift+S | Cmd+Shift+S |
| Stäng filen | **Arkiv > Stäng > Fil** | Ctrl+F4 | Cmd+F4 |
| Stäng lösningen | **Arkiv > Stäng > Lösning** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Läs in filen från disken igen | **Arkiv > Läs in filen igen** | Ctrl+Shift+U | Cmd+Shift+U |
| Skriv ut | **Arkiv > Skriv ut** | Ctrl+P | Cmd+P |

### Redigering {#sd-editing}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Ångra, gör om | **Redigera > Ångra**, **Redigera > Gör om** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Klipp ut, kopiera, klistra in | **Redigera > Klipp ut**, **Kopiera**, **Klistra in** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Klistra in från urklippshistoriken | **Redigera > Infoga > Klistra in från Urklippsringen** | Ctrl+Shift+V | Cmd+Shift+V |
| Infoga en ny GUID | **Redigera > Infoga > Infoga ny GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Markera allt | **Redigera > Välj alla** | Ctrl+A | Cmd+A |
| Ta bort raden | **Ta bort rad** | Ctrl+D | Cmd+D |
| Omge markeringen med kod | **Redigera > Format > Omge med** | Ctrl+J | Cmd+J |
| Kommentera ut markeringen | **Redigera > Format > Kommentera område** | Ctrl+/ | Cmd+/ |
| Gör indrag | **Redigera > Format > Gör indrag** | Ctrl+I | Cmd+I |
| Formatera om | **Redigera > Format > Formatera om** | Ctrl+Shift+I | Cmd+Shift+I |
| Visa snabbkorrigeringar | Glödlampan | Ctrl+T | Cmd+T |
| Fäll ihop eller ut blocket vid insättningspunkten | **Redigera > Vikning > Växla vikning** | Ctrl+Shift+M | Cmd+Shift+M |
| Fäll ihop eller ut alla block | **Redigera > Vikning > Växla alla vikningar** | Ctrl+Shift+L | Cmd+Shift+L |
| Fäll ihop metodkropparna | **Redigera > Vikning > Visa endast definitioner** | Ctrl+Shift+P | Cmd+Shift+P |

### Sökning och navigering {#sd-search-and-navigation}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Sök | **Sök > Sök** | Ctrl+Shift+F | Cmd+Shift+F |
| Sök nästa träff | **Sök > Sök nästa** | F3 | F3 |
| Ersätt | **Sök > Ersätt** | Ctrl+H | Control+H |
| Gå till en rad, typ eller fil | **Sök > Gå till** | Ctrl+G | Cmd+G |
| Gå till definitionen | **Sök > Gå till definition** | Ctrl+Enter | Cmd+Enter |
| Hitta alla användningar | **Sök > Hitta referenser** | F12 | F12 |
| Gå till implementeringen | **Sök > Gå till implementering** | Ctrl+F12 | Cmd+F12 |
| Hitta härledda symboler | **Sök > Hitta härledda symboler** | F6 | F6 |
| Hitta bassymboler | **Sök > Hitta bassymboler** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| Gå till matchande klammerparentes | **Sök > Gå till matchande klammerparentes** | Ctrl+B | Cmd+B |
| Byt namn på en symbol | **Sök > Byt namn** | Ctrl+R | Cmd+R |
| Ange eller ta bort ett bokmärke | **Sök > Växla bokmärke** | Ctrl+M | Control+M |
| Gå till nästa eller föregående bokmärke | **Sök > Nästa bokmärke**, **Föregående bokmärke** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Bygga och felsöka {#sd-building-and-debugging}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Bygg lösningen | **Bygg > Bygg lösning** | F8 | F8 |
| Bygg om lösningen | **Bygg > Bygg om lösning** | Alt+F8 | Option+F8 |
| Bygg eller bygg om det markerade projektet | Kommandona för projektet på menyn **Bygg** | F9 / Alt+F9 | F9 / Option+F9 |
| Stoppa ett pågående bygge | **Bygg > Avbryt bygget** | Pause | Pause |
| Kör, eller fortsätt efter ett stopp | **Felsök > Kör**, **Fortsätt felsökningen** | F5 / F5 | F5 / F5 |
| Kör utan felsökaren | **Felsök > Kör utan felsökare** | Ctrl+F5 | Control+F5 |
| Kör det senaste bygget | **Felsök > Kör senaste bygge** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stoppa programmet | **Felsök > Stoppa process** | Shift+F5 | Shift+F5 |
| Stega över, in, ut | **Felsök > Stega över**, **Stega in**, **Stega ut** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Stega in i ett av anropen på raden | **Stega in i ett visst anrop** | Shift+Alt+F11 | Shift+Option+F11 |
| Ange eller ta bort en brytpunkt | **Felsök > Växla brytpunkt** | F7 | F7 |
| Kör till markörens rad under felsökning (från 6.0.1) | **Kör till markören** | Ctrl+F10 | Cmd+F10 |
| Kör till markörens rad och ignorera brytpunkter | **Framtvinga körning till markören** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Titta på ett värde medan programmet är stoppat | **Quick Watch** | Shift+F9 | Shift+F9 |
| Skicka kod till [C# eller F# Interactive](interactive.md) | **Redigera > Skicka till C# Interactive**, **Skicka till F# Interactive** | Alt+Enter | Option+Enter |
| Bevaka ett uttryck | **Felsök > Lägg till bevakningsuttryck** | Ctrl+F7 | Cmd+F7 |

### Fönster och paneler {#sd-windows-and-pads}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Visa panelen Egenskaper | **Visa > Egenskaper** | F4 | F4 |
| Visa terminalen | **Visa > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Starta en till terminal | **Visa > Ny terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Gå till nästa eller föregående flik | **Fönster > Nästa fönster**, **Föregående fönster** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| Behåll en förhandsflik öppen | **Fönster > Behåll fliken öppen** | Ctrl+Alt+Home | Cmd+Option+Home |
| Kontextuell hjälp | **Hjälp > Kontextuell hjälp** | F1 | F1 |
| Hjälpämnen | **Hjälp > Hjälpämnen** | Alt+F1 | Option+F1 |

## Schemat Rider {#rider}

Endast de kommandon som har en tangent i det här schemat visas.

### Filer {#rider-files}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Skapa en fil | **Arkiv > Nytt > Fil** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Öppna en fil | **Arkiv > Öppna > Fil** | Ctrl+O | Cmd+O |
| Öppna ett projekt eller en lösning | **Arkiv > Öppna > Projekt/lösning** | Ctrl+Shift+O | Cmd+Shift+O |
| Spara | **Arkiv > Spara** | Ctrl+S | Cmd+S |
| Spara alla | **Arkiv > Spara alla** | Ctrl+Shift+S | Cmd+Shift+S |
| Stäng filen | **Arkiv > Stäng > Fil** | Ctrl+F4 | Cmd+F4 |
| Stäng lösningen | **Arkiv > Stäng > Lösning** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Skriv ut | **Arkiv > Skriv ut** | Ctrl+P | Cmd+P |

### Redigering {#rider-editing}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Ångra, gör om | **Redigera > Ångra**, **Redigera > Gör om** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Klipp ut, kopiera, klistra in | **Redigera > Klipp ut**, **Kopiera**, **Klistra in** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Klistra in från urklippshistoriken | **Redigera > Infoga > Klistra in från Urklippsringen** | Ctrl+Shift+V | Cmd+Shift+V |
| Infoga en ny GUID | **Redigera > Infoga > Infoga ny GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Markera allt | **Redigera > Välj alla** | Ctrl+A | Cmd+A |
| Omge markeringen med kod | **Redigera > Format > Omge med** | Ctrl+Alt+T | Cmd+Option+T |
| Kommentera ut markeringen | **Redigera > Format > Kommentera område** | Ctrl+/ | Cmd+/ |
| Gör indrag | **Redigera > Format > Gör indrag** | Ctrl+Alt+I | Cmd+Option+I |
| Formatera om | **Redigera > Format > Formatera om** | Ctrl+Alt+L | Cmd+Option+L |
| Visa snabbkorrigeringar | Glödlampan | Alt+Enter | Option+Enter |
| Fäll ihop eller ut blocket vid insättningspunkten | **Redigera > Vikning > Växla vikning** | Ctrl+. | Cmd+. |
| Fäll ihop eller ut alla block | **Redigera > Vikning > Växla alla vikningar** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| Fäll ihop metodkropparna | **Redigera > Vikning > Visa endast definitioner** | Ctrl+Shift+P | Cmd+Shift+P |

### Sökning och navigering {#rider-search-and-navigation}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Sök | **Sök > Sök** | Ctrl+Shift+F | Cmd+Shift+F |
| Sök nästa träff | **Sök > Sök nästa** | F3 | F3 |
| Ersätt | **Sök > Ersätt** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| Gå till en rad, typ eller fil | **Sök > Gå till** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| Gå till definitionen | **Sök > Gå till definition** | Ctrl+B | Cmd+B |
| Gå till typens definition | **Gå till typdefinition** | Ctrl+Shift+B | Cmd+Shift+B |
| Hitta alla användningar | **Sök > Hitta referenser** | Alt+F7 | Option+F7 |
| Gå till implementeringen | **Sök > Gå till implementering** | Ctrl+Alt+B | Cmd+Option+B |
| Hitta härledda symboler | **Sök > Hitta härledda symboler** | F6 | F6 |
| Hitta bassymboler | **Sök > Hitta bassymboler** | Ctrl+U | Cmd+U |
| Gå till matchande klammerparentes | **Sök > Gå till matchande klammerparentes** | Ctrl+Shift+M | Cmd+Shift+M |
| Gå bakåt, gå framåt | **Navigera bakåt**, **Navigera framåt** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Byt namn på en symbol | **Sök > Byt namn** | Shift+F6 | Shift+F6 |
| Ange eller ta bort ett bokmärke | **Sök > Växla bokmärke** | F11 | F11 |

### Bygga och felsöka {#rider-building-and-debugging}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Bygg lösningen | **Bygg > Bygg lösning** | Ctrl+F9 | Cmd+F9 |
| Stoppa ett pågående bygge | **Bygg > Avbryt bygget** | Pause | Pause |
| Kör, eller fortsätt efter ett stopp | **Felsök > Kör**, **Fortsätt felsökningen** | Shift+F9 / F9 | Shift+F9 / F9 |
| Kör utan felsökaren | **Felsök > Kör utan felsökare** | Shift+F10 | Shift+F10 |
| Kör det senaste bygget | **Felsök > Kör senaste bygge** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stoppa programmet | **Felsök > Stoppa process** | Ctrl+F2 | Cmd+F2 |
| Anslut till ett program som körs | **Felsök > Anslut till process** | Ctrl+Alt+F5 | – |
| Stega över, in, ut | **Felsök > Stega över**, **Stega in**, **Stega ut** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| Stega in i ett av anropen på raden | **Stega in i ett visst anrop** | Shift+F7 | Shift+F7 |
| Ange eller ta bort en brytpunkt | **Felsök > Växla brytpunkt** | Ctrl+F8 | Cmd+F8 |
| Kör till markörens rad under felsökning (från 6.0.1) | **Kör till markören** | Alt+F9 | Option+F9 |
| Kör till markörens rad och ignorera brytpunkter | **Framtvinga körning till markören** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Titta på ett värde medan programmet är stoppat | **Quick Watch** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Skicka kod till [C# eller F# Interactive](interactive.md) | **Redigera > Skicka till C# Interactive**, **Skicka till F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Bevaka ett uttryck | **Felsök > Lägg till bevakningsuttryck** | Ctrl+F7 | Cmd+F7 |

### Fönster och paneler {#rider-windows-and-pads}

| För att göra detta | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Visa panelen Egenskaper | **Visa > Egenskaper** | F4 | F4 |
| Visa panelen Projekt | **Visa > Projekt** | Alt+1 | Cmd+1 |
| Visa panelen Utdata | **Visa > Utdata** | Alt+4 | Cmd+4 |
| Visa panelen Disposition | **Visa > Disposition** | Alt+7 | Cmd+7 |
| Visa Fellistan | **Visa > Fellista** | Alt+6 | Cmd+6 |
| Visa panelen Sökresultat | **Visa > Verktyg > Sökresultat** | Alt+3 | Cmd+3 |
| Visa panelen Bokmärken | **Visa > Verktyg > Bokmärken** | Shift+F11 | Shift+F11 |
| Visa panelen Enhetstester | **Visa > Verktyg > Enhetstester** | Alt+Shift+8 | Cmd+Shift+8 |
| Visa panelen Git-ändringar | **Visa > Git-ändringar** | Alt+0 | Cmd+0 |
| Öppna Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| Visa felsökarens paneler: Brytpunkter, Anropsstack, Trådar | **Visa > Felsök** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| Visa terminalen | **Visa > Terminal** | Alt+F12 | Option+F12 |
| Starta en till terminal | **Visa > Ny terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Gå till nästa eller föregående flik | **Fönster > Nästa fönster**, **Föregående fönster** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| Behåll en förhandsflik öppen | **Fönster > Behåll fliken öppen** | Ctrl+Alt+Home | Cmd+Option+Home |
| Öppna inställningarna | **Verktyg > Inställningar** | Ctrl+Alt+S | Cmd+Option+S |
| Kontextuell hjälp | **Hjälp > Kontextuell hjälp** | F1 | F1 |
| Hjälpämnen | **Hjälp > Hjälpämnen** | Alt+F1 | Option+F1 |

## macOS {#macos}

I tabellerna anger kolumnen macOS tangenterna med de namn de har på en Mac. Control-tangenten fungerar där Command fungerar, så en tangent vars kombination med Command macOS behåller för sig skrivs med Control.

- F-tangenterna styr datorn tills du håller ned Fn eller slår på **Använd F1, F2 osv. som vanliga funktionstangenter** i tangentbordsinställningarna i macOS.
- macOS visar skrivbordet med F11. Ändra den tangenten i tangentbordsinställningarna eller ge kommandot en annan tangent.
- Ett Mac-tangentbord har ingen Pause- eller Break-tangent.

## Linux {#linux}

Linux har samma tangenter som Windows. Skrivbordsmiljön kan fånga en tangent innan OpenDevelop får den. På Ubuntu öppnar till exempel Ctrl+Alt+T en terminal, Ctrl+Alt+L kan låsa skärmen, Ctrl+Alt+F10 kommer inte fram, Ctrl+Alt+Left och Ctrl+Alt+Right kan byta arbetsyta, och Alt+F7, Alt+F8 och Alt+F10 flyttar, ändrar storlek på och maximerar fönster. Ge kommandot en annan tangent under **Verktyg > Inställningar > Allmänt > Tangentbord**, eller ändra skrivbordets tangent.

## Windows {#windows}

AltGr med en bokstav skriver alltid dess tecken. För ett kortkommando med Ctrl+Alt använder du den vänstra Alt-tangenten.
