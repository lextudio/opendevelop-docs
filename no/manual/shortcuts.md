# Hurtigtaster

Fra 6.0.1 velger du et tastaturoppsett i **Verktøy > Alternativer > Generelt > Tastatur**, under **Tastaturoppsett**:

- **Visual Studio** er standard, også etter en oppdatering. Tastene står i de første tabellene, fra [Filer](#files) og utover.
- **[SharpDevelop](#sharpdevelop)** har tastene fra 6.0.0. Velg det for å få dem tilbake.
- **[Rider](#rider)** har tastene fra det programmet.

Hurtigtaster du har endret selv, beholdes. Du kan endre alle hurtigtaster på den samme siden, og lagre tastene dine som et eget oppsett.

Et komma betyr én tast etter den andre, et semikolon skiller to taster som gjør det samme, og `/` skiller kommandoene i en rad. En strek betyr at det ikke finnes noen tast. Tastaturer og skrivebordsmiljøer kan fange opp noen taster: se [macOS](#macos), [Linux](#linux) og [Windows](#windows).

## Filer {#files}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Opprette en fil | **Fil > Ny > Fil** | Ctrl+N | Cmd+N |
| Opprette en løsning | **Fil > Ny > Løsning** | Ctrl+Shift+N | Cmd+Shift+N |
| Legge til et nytt element i et prosjekt | **Legg til > Nytt element** | Ctrl+Shift+A | Cmd+Shift+A |
| Legge til en eksisterende fil i et prosjekt | **Legg til > Eksisterende element** | Alt+Shift+A | Cmd+Option+A |
| Åpne en fil | **Fil > Åpne > Fil** | Ctrl+O | Cmd+O |
| Åpne et prosjekt eller en løsning | **Fil > Åpne > Prosjekt/løsning** | Ctrl+Shift+O | Cmd+Shift+O |
| Lagre | **Fil > Lagre** | Ctrl+S | Cmd+S |
| Lagre alle | **Fil > Lagre alle** | Ctrl+Shift+S | Cmd+Shift+S |
| Lukke filen | **Fil > Lukk > Fil** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Lukke løsningen | **Fil > Lukk > Løsning** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Laste filen inn fra disken på nytt | **Fil > Oppfrisk fil** | – | – |
| Skrive ut | **Fil > Skriv ut** | Ctrl+P | Cmd+P |

## Redigering {#editing}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Angre, gjøre om | **Rediger > Angre**, **Rediger > Gjør om** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Klippe ut, kopiere, lime inn | **Rediger > Klipp ut**, **Kopier**, **Lim inn** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Lime inn fra utklippstavlehistorikken | **Rediger > Sett inn > Lim inn fra utklippstavlehistorikken** | Ctrl+Shift+V | Cmd+Shift+V |
| Sette inn en ny GUID | **Rediger > Sett inn > Sett inn ny GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Velge alt | **Rediger > Velg alt** | Ctrl+A | Cmd+A |
| Slette linjen | **Slett linje** | Ctrl+Shift+L | Cmd+Shift+L |
| Omslutte merkingen med kode | **Rediger > Format > Omslutt med** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Kommentere ut merkingen | **Rediger > Format > Kommenter område** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Rykke inn | **Rediger > Format > Rykk inn** | Ctrl+I | Cmd+I |
| Formatere på nytt | **Rediger > Format > Formater på nytt** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Fjerne og sortere using-direktivene | **Fjern og sorter using-direktiver** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Vise hurtigreparasjoner | Lyspæren | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Slå sammen eller utvide blokken ved markøren | **Rediger > Sammenfolding > Fold sammen/ut** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| Slå sammen eller utvide alle blokker | **Rediger > Sammenfolding > Fold alle sammen/ut** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Slå sammen metodekroppene | **Rediger > Sammenfolding > Vis bare definisjoner** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## Søk og navigering {#search-and-navigation}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Finne | **Søk > Finn** | Ctrl+Shift+F | Cmd+Shift+F |
| Finne neste treff | **Søk > Finn neste** | F3 | F3 |
| Erstatte | **Søk > Erstatt** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| Gå til en linje, type eller fil | **Søk > Gå til** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Gå til definisjonen | **Søk > Gå til definisjon** | F12 | F12 |
| Gå til definisjonen av typen | **Gå til typedefinisjon** | – | – |
| Finne all bruk | **Søk > Finn referanser** | Shift+F12 | Shift+F12 |
| Finne kallerne | **Finn kallere** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Gå til implementasjonen | **Søk > Gå til implementasjon** | Ctrl+F12 | Cmd+F12 |
| Finne avledede symboler | **Søk > Finn avledede symboler** | F6 | F6 |
| Finne basissymboler | **Søk > Finn basissymboler** | Alt+Home | Option+Home |
| Gå til samsvarende parentes | **Søk > Gå til samsvarende parentes** | Ctrl+] | Cmd+] |
| Gå tilbake, gå forover | **Naviger bakover**, **Naviger forover** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| Gi et symbol nytt navn | **Søk > Gi nytt navn** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Sette eller fjerne et bokmerke | **Søk > Sett/fjern bokmerke** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Gå til neste eller forrige bokmerke | **Søk > Neste bokmerke**, **Forrige bokmerke** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Fjerne alle bokmerker | **Søk > Fjern alle bokmerker** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Bygging og feilsøking {#building-and-debugging}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Bygge løsningen | **Bygg > Bygg løsning** | Ctrl+Shift+B | Cmd+Shift+B |
| Bygge løsningen på nytt | **Bygg > Bygg løsning på nytt** | Alt+F8 | Option+F8 |
| Bygge det merkede prosjektet, eventuelt på nytt | Kommandoene for prosjektet i **Bygg**-menyen | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Stoppe en bygging som kjører | **Bygg > Avbryt bygging** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Kjøre, eller fortsette etter en stopp | **Feilsøking > Kjør**, **Fortsett feilsøking** | F5 / F5 | F5 / F5 |
| Kjøre uten feilsøkeren | **Feilsøking > Kjør uten feilsøker** | Ctrl+F5 | Option+F5 |
| Kjøre siste bygg | **Feilsøking > Kjør siste bygg** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stoppe programmet | **Feilsøking > Stopp prosessen** | Shift+F5 | Shift+F5 |
| Sette programmet på pause | **Feilsøking > Pause** | Ctrl+Alt+Break | Cmd+Option+Break |
| Koble til et program som kjører | **Feilsøking > Koble til prosess** | Ctrl+Alt+P | Cmd+Option+P |
| Bruke kodeendringer på programmet som kjører | **Bruk Hot Reload-endringer** | Alt+F10 | Option+F10 |
| Gå over, inn, ut | **Feilsøking > Gå over**, **Gå inn**, **Gå ut** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Gå inn i ett bestemt kall på linjen | **Gå inn i bestemt kall** | Shift+Alt+F11 | Shift+Option+F11 |
| Sette eller fjerne et stoppunkt | **Feilsøking > Sett/fjern stoppunkt** | F9 | F9 |
| Kjøre til linjen med markøren under feilsøking (fra 6.0.1) | **Kjør til markør** | Ctrl+F10 | Cmd+F10 |
| Kjøre til linjen med markøren og ignorere stoppunkter | **Tving kjøring til markør** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Kjøre setningen på en annen linje som neste | **Sett som gjeldende setning** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| Gå tilbake til linjen som kjøres neste gang | **Vis neste setning** | Alt+Num * | Option+Num * |
| Se på en verdi mens programmet er stoppet | **Quick Watch** | Shift+F9 | Shift+F9 |
| Sende kode til [C# eller F# Interactive](interactive.md) | **Rediger > Send til C# Interactive**, **Send til F# Interactive** | Alt+Enter | Option+Enter |
| Overvåke et uttrykk | **Feilsøking > Legg til overvåkingsuttrykk** | Ctrl+F7 | Cmd+F7 |

Fra 6.0.1 åpner Shift+F10 eller menytasten hurtigmenyen i panelet **Prosjekter** og i feilsøkerpanelene. I redigeringsprogrammet åpnes menyen ved markøren.

## Vinduer og paneler {#windows-and-pads}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Vise panelet Egenskaper | **Vis > Egenskaper** | F4 | F4 |
| Vise panelet Prosjekter | **Vis > Prosjekter** | Ctrl+Alt+L | Cmd+Option+L |
| Vise panelet Verktøy | **Vis > Verktøy** | Ctrl+Alt+X | Cmd+Option+X |
| Vise panelet Utdata | **Vis > Utdata** | Ctrl+Alt+O | Cmd+Option+O |
| Vise panelet Disposisjon | **Vis > Disposisjon** | Ctrl+Alt+T | Cmd+Option+T |
| Vise Feilliste | **Vis > Feilliste** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Vise Oppgaveliste | **Vis > Oppgaveliste** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Vise panelet Søkeresultater | **Vis > Verktøy > Søkeresultater** | – | – |
| Vise panelet Bokmerker | **Vis > Verktøy > Bokmerker** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Vise panelet Enhetstester | **Vis > Verktøy > Enhetstester** | – | – |
| Vise panelet Git-endringer | **Vis > Git-endringer** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Åpne Git Workbench | **Git Workbench** | – | – |
| Vise feilsøkerpanelene: Stoppunkter, Kallstakk, Tråder | **Vis > Feilsøking** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Vise feilsøkerpanelene: Innlastede moduler, Registre, Demontering | **Vis > Feilsøking** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Vise feilsøkerpanelene: Prosesser, Konsoll | **Vis > Feilsøking** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Vise terminalen | **Vis > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Starte en terminal til | **Vis > Ny terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Gå til neste eller forrige fane | **Vindu > Neste vindu**, **Forrige vindu** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| Holde en forhåndsvisningsfane åpen | **Vindu > Behold fanen åpen** | Ctrl+Alt+Home | Cmd+Option+Home |
| Full skjerm | **Full skjerm** | Alt+Shift+Enter | Option+Shift+Enter |
| Vise koden til et Windows Forms-design | **Vis kode** | F7 | F7 |
| Åpne alternativene | **Verktøy > Alternativer** | – | – |
| Kontekstavhengig hjelp | **Hjelp > Kontekstavhengig hjelp** | F1 | F1 |
| Hjelpeemner | **Hjelp > Hjelpeemner** | Alt+F1 | Option+F1 |

## Oppsettet SharpDevelop {#sharpdevelop}

Dette er tastene fra 6.0.0.

### Filer {#sd-files}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Opprette en fil | **Fil > Ny > Fil** | Ctrl+N | Cmd+N |
| Opprette en løsning | **Fil > Ny > Løsning** | Ctrl+Shift+N | Cmd+Shift+N |
| Åpne en fil | **Fil > Åpne > Fil** | Ctrl+O | Cmd+O |
| Åpne et prosjekt eller en løsning | **Fil > Åpne > Prosjekt/løsning** | Ctrl+Shift+O | Cmd+Shift+O |
| Lagre | **Fil > Lagre** | Ctrl+S | Cmd+S |
| Lagre alle | **Fil > Lagre alle** | Ctrl+Shift+S | Cmd+Shift+S |
| Lukke filen | **Fil > Lukk > Fil** | Ctrl+F4 | Cmd+F4 |
| Lukke løsningen | **Fil > Lukk > Løsning** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Laste filen inn fra disken på nytt | **Fil > Oppfrisk fil** | Ctrl+Shift+U | Cmd+Shift+U |
| Skrive ut | **Fil > Skriv ut** | Ctrl+P | Cmd+P |

### Redigering {#sd-editing}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Angre, gjøre om | **Rediger > Angre**, **Rediger > Gjør om** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Klippe ut, kopiere, lime inn | **Rediger > Klipp ut**, **Kopier**, **Lim inn** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Lime inn fra utklippstavlehistorikken | **Rediger > Sett inn > Lim inn fra utklippstavlehistorikken** | Ctrl+Shift+V | Cmd+Shift+V |
| Sette inn en ny GUID | **Rediger > Sett inn > Sett inn ny GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Velge alt | **Rediger > Velg alt** | Ctrl+A | Cmd+A |
| Slette linjen | **Slett linje** | Ctrl+D | Cmd+D |
| Omslutte merkingen med kode | **Rediger > Format > Omslutt med** | Ctrl+J | Cmd+J |
| Kommentere ut merkingen | **Rediger > Format > Kommenter område** | Ctrl+/ | Cmd+/ |
| Rykke inn | **Rediger > Format > Rykk inn** | Ctrl+I | Cmd+I |
| Formatere på nytt | **Rediger > Format > Formater på nytt** | Ctrl+Shift+I | Cmd+Shift+I |
| Vise hurtigreparasjoner | Lyspæren | Ctrl+T | Cmd+T |
| Slå sammen eller utvide blokken ved markøren | **Rediger > Sammenfolding > Fold sammen/ut** | Ctrl+Shift+M | Cmd+Shift+M |
| Slå sammen eller utvide alle blokker | **Rediger > Sammenfolding > Fold alle sammen/ut** | Ctrl+Shift+L | Cmd+Shift+L |
| Slå sammen metodekroppene | **Rediger > Sammenfolding > Vis bare definisjoner** | Ctrl+Shift+P | Cmd+Shift+P |

### Søk og navigering {#sd-search-and-navigation}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Finne | **Søk > Finn** | Ctrl+Shift+F | Cmd+Shift+F |
| Finne neste treff | **Søk > Finn neste** | F3 | F3 |
| Erstatte | **Søk > Erstatt** | Ctrl+H | Control+H |
| Gå til en linje, type eller fil | **Søk > Gå til** | Ctrl+G | Cmd+G |
| Gå til definisjonen | **Søk > Gå til definisjon** | Ctrl+Enter | Cmd+Enter |
| Finne all bruk | **Søk > Finn referanser** | F12 | F12 |
| Gå til implementasjonen | **Søk > Gå til implementasjon** | Ctrl+F12 | Cmd+F12 |
| Finne avledede symboler | **Søk > Finn avledede symboler** | F6 | F6 |
| Finne basissymboler | **Søk > Finn basissymboler** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| Gå til samsvarende parentes | **Søk > Gå til samsvarende parentes** | Ctrl+B | Cmd+B |
| Gi et symbol nytt navn | **Søk > Gi nytt navn** | Ctrl+R | Cmd+R |
| Sette eller fjerne et bokmerke | **Søk > Sett/fjern bokmerke** | Ctrl+M | Control+M |
| Gå til neste eller forrige bokmerke | **Søk > Neste bokmerke**, **Forrige bokmerke** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Bygging og feilsøking {#sd-building-and-debugging}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Bygge løsningen | **Bygg > Bygg løsning** | F8 | F8 |
| Bygge løsningen på nytt | **Bygg > Bygg løsning på nytt** | Alt+F8 | Option+F8 |
| Bygge det merkede prosjektet, eventuelt på nytt | Kommandoene for prosjektet i **Bygg**-menyen | F9 / Alt+F9 | F9 / Option+F9 |
| Stoppe en bygging som kjører | **Bygg > Avbryt bygging** | Pause | Pause |
| Kjøre, eller fortsette etter en stopp | **Feilsøking > Kjør**, **Fortsett feilsøking** | F5 / F5 | F5 / F5 |
| Kjøre uten feilsøkeren | **Feilsøking > Kjør uten feilsøker** | Ctrl+F5 | Control+F5 |
| Kjøre siste bygg | **Feilsøking > Kjør siste bygg** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stoppe programmet | **Feilsøking > Stopp prosessen** | Shift+F5 | Shift+F5 |
| Gå over, inn, ut | **Feilsøking > Gå over**, **Gå inn**, **Gå ut** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Gå inn i ett bestemt kall på linjen | **Gå inn i bestemt kall** | Shift+Alt+F11 | Shift+Option+F11 |
| Sette eller fjerne et stoppunkt | **Feilsøking > Sett/fjern stoppunkt** | F7 | F7 |
| Kjøre til linjen med markøren under feilsøking (fra 6.0.1) | **Kjør til markør** | Ctrl+F10 | Cmd+F10 |
| Kjøre til linjen med markøren og ignorere stoppunkter | **Tving kjøring til markør** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Se på en verdi mens programmet er stoppet | **Quick Watch** | Shift+F9 | Shift+F9 |
| Sende kode til [C# eller F# Interactive](interactive.md) | **Rediger > Send til C# Interactive**, **Send til F# Interactive** | Alt+Enter | Option+Enter |
| Overvåke et uttrykk | **Feilsøking > Legg til overvåkingsuttrykk** | Ctrl+F7 | Cmd+F7 |

### Vinduer og paneler {#sd-windows-and-pads}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Vise panelet Egenskaper | **Vis > Egenskaper** | F4 | F4 |
| Vise terminalen | **Vis > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Starte en terminal til | **Vis > Ny terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Gå til neste eller forrige fane | **Vindu > Neste vindu**, **Forrige vindu** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| Holde en forhåndsvisningsfane åpen | **Vindu > Behold fanen åpen** | Ctrl+Alt+Home | Cmd+Option+Home |
| Kontekstavhengig hjelp | **Hjelp > Kontekstavhengig hjelp** | F1 | F1 |
| Hjelpeemner | **Hjelp > Hjelpeemner** | Alt+F1 | Option+F1 |

## Oppsettet Rider {#rider}

Bare kommandoene som har en tast i dette oppsettet, er oppført.

### Filer {#rider-files}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Opprette en fil | **Fil > Ny > Fil** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Åpne en fil | **Fil > Åpne > Fil** | Ctrl+O | Cmd+O |
| Åpne et prosjekt eller en løsning | **Fil > Åpne > Prosjekt/løsning** | Ctrl+Shift+O | Cmd+Shift+O |
| Lagre | **Fil > Lagre** | Ctrl+S | Cmd+S |
| Lagre alle | **Fil > Lagre alle** | Ctrl+Shift+S | Cmd+Shift+S |
| Lukke filen | **Fil > Lukk > Fil** | Ctrl+F4 | Cmd+F4 |
| Lukke løsningen | **Fil > Lukk > Løsning** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Skrive ut | **Fil > Skriv ut** | Ctrl+P | Cmd+P |

### Redigering {#rider-editing}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Angre, gjøre om | **Rediger > Angre**, **Rediger > Gjør om** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Klippe ut, kopiere, lime inn | **Rediger > Klipp ut**, **Kopier**, **Lim inn** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Lime inn fra utklippstavlehistorikken | **Rediger > Sett inn > Lim inn fra utklippstavlehistorikken** | Ctrl+Shift+V | Cmd+Shift+V |
| Sette inn en ny GUID | **Rediger > Sett inn > Sett inn ny GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Velge alt | **Rediger > Velg alt** | Ctrl+A | Cmd+A |
| Omslutte merkingen med kode | **Rediger > Format > Omslutt med** | Ctrl+Alt+T | Cmd+Option+T |
| Kommentere ut merkingen | **Rediger > Format > Kommenter område** | Ctrl+/ | Cmd+/ |
| Rykke inn | **Rediger > Format > Rykk inn** | Ctrl+Alt+I | Cmd+Option+I |
| Formatere på nytt | **Rediger > Format > Formater på nytt** | Ctrl+Alt+L | Cmd+Option+L |
| Vise hurtigreparasjoner | Lyspæren | Alt+Enter | Option+Enter |
| Slå sammen eller utvide blokken ved markøren | **Rediger > Sammenfolding > Fold sammen/ut** | Ctrl+. | Cmd+. |
| Slå sammen eller utvide alle blokker | **Rediger > Sammenfolding > Fold alle sammen/ut** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| Slå sammen metodekroppene | **Rediger > Sammenfolding > Vis bare definisjoner** | Ctrl+Shift+P | Cmd+Shift+P |

### Søk og navigering {#rider-search-and-navigation}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Finne | **Søk > Finn** | Ctrl+Shift+F | Cmd+Shift+F |
| Finne neste treff | **Søk > Finn neste** | F3 | F3 |
| Erstatte | **Søk > Erstatt** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| Gå til en linje, type eller fil | **Søk > Gå til** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| Gå til definisjonen | **Søk > Gå til definisjon** | Ctrl+B | Cmd+B |
| Gå til definisjonen av typen | **Gå til typedefinisjon** | Ctrl+Shift+B | Cmd+Shift+B |
| Finne all bruk | **Søk > Finn referanser** | Alt+F7 | Option+F7 |
| Gå til implementasjonen | **Søk > Gå til implementasjon** | Ctrl+Alt+B | Cmd+Option+B |
| Finne avledede symboler | **Søk > Finn avledede symboler** | F6 | F6 |
| Finne basissymboler | **Søk > Finn basissymboler** | Ctrl+U | Cmd+U |
| Gå til samsvarende parentes | **Søk > Gå til samsvarende parentes** | Ctrl+Shift+M | Cmd+Shift+M |
| Gå tilbake, gå forover | **Naviger bakover**, **Naviger forover** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Gi et symbol nytt navn | **Søk > Gi nytt navn** | Shift+F6 | Shift+F6 |
| Sette eller fjerne et bokmerke | **Søk > Sett/fjern bokmerke** | F11 | F11 |

### Bygging og feilsøking {#rider-building-and-debugging}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Bygge løsningen | **Bygg > Bygg løsning** | Ctrl+F9 | Cmd+F9 |
| Stoppe en bygging som kjører | **Bygg > Avbryt bygging** | Pause | Pause |
| Kjøre, eller fortsette etter en stopp | **Feilsøking > Kjør**, **Fortsett feilsøking** | Shift+F9 / F9 | Shift+F9 / F9 |
| Kjøre uten feilsøkeren | **Feilsøking > Kjør uten feilsøker** | Shift+F10 | Shift+F10 |
| Kjøre siste bygg | **Feilsøking > Kjør siste bygg** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stoppe programmet | **Feilsøking > Stopp prosessen** | Ctrl+F2 | Cmd+F2 |
| Koble til et program som kjører | **Feilsøking > Koble til prosess** | Ctrl+Alt+F5 | – |
| Gå over, inn, ut | **Feilsøking > Gå over**, **Gå inn**, **Gå ut** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| Gå inn i ett bestemt kall på linjen | **Gå inn i bestemt kall** | Shift+F7 | Shift+F7 |
| Sette eller fjerne et stoppunkt | **Feilsøking > Sett/fjern stoppunkt** | Ctrl+F8 | Cmd+F8 |
| Kjøre til linjen med markøren under feilsøking (fra 6.0.1) | **Kjør til markør** | Alt+F9 | Option+F9 |
| Kjøre til linjen med markøren og ignorere stoppunkter | **Tving kjøring til markør** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Se på en verdi mens programmet er stoppet | **Quick Watch** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Sende kode til [C# eller F# Interactive](interactive.md) | **Rediger > Send til C# Interactive**, **Send til F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Overvåke et uttrykk | **Feilsøking > Legg til overvåkingsuttrykk** | Ctrl+F7 | Cmd+F7 |

### Vinduer og paneler {#rider-windows-and-pads}

| For å gjøre dette | Kommando | Windows, Linux | macOS |
|---|---|---|---|
| Vise panelet Egenskaper | **Vis > Egenskaper** | F4 | F4 |
| Vise panelet Prosjekter | **Vis > Prosjekter** | Alt+1 | Cmd+1 |
| Vise panelet Utdata | **Vis > Utdata** | Alt+4 | Cmd+4 |
| Vise panelet Disposisjon | **Vis > Disposisjon** | Alt+7 | Cmd+7 |
| Vise Feilliste | **Vis > Feilliste** | Alt+6 | Cmd+6 |
| Vise panelet Søkeresultater | **Vis > Verktøy > Søkeresultater** | Alt+3 | Cmd+3 |
| Vise panelet Bokmerker | **Vis > Verktøy > Bokmerker** | Shift+F11 | Shift+F11 |
| Vise panelet Enhetstester | **Vis > Verktøy > Enhetstester** | Alt+Shift+8 | Cmd+Shift+8 |
| Vise panelet Git-endringer | **Vis > Git-endringer** | Alt+0 | Cmd+0 |
| Åpne Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| Vise feilsøkerpanelene: Stoppunkter, Kallstakk, Tråder | **Vis > Feilsøking** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| Vise terminalen | **Vis > Terminal** | Alt+F12 | Option+F12 |
| Starte en terminal til | **Vis > Ny terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Gå til neste eller forrige fane | **Vindu > Neste vindu**, **Forrige vindu** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| Holde en forhåndsvisningsfane åpen | **Vindu > Behold fanen åpen** | Ctrl+Alt+Home | Cmd+Option+Home |
| Åpne alternativene | **Verktøy > Alternativer** | Ctrl+Alt+S | Cmd+Option+S |
| Kontekstavhengig hjelp | **Hjelp > Kontekstavhengig hjelp** | F1 | F1 |
| Hjelpeemner | **Hjelp > Hjelpeemner** | Alt+F1 | Option+F1 |

## macOS {#macos}

I tabellene oppgir kolonnen macOS tastene med navnene de har på en Mac. Control-tasten virker der Command virker, så en tast som macOS holder av sammen med Command, er skrevet med Control.

- F-tastene styrer Mac-en til du holder Fn nede eller slår på **Bruk tastene F1, F2 osv. som standard funksjonstaster** i tastaturinnstillingene i macOS.
- macOS viser skrivebordet med F11. Endre den tasten i tastaturinnstillingene, eller gi kommandoen en annen tast.
- Et Mac-tastatur har ingen Pause- eller Break-tast.

## Linux {#linux}

Linux har de samme tastene som Windows. Skrivebordsmiljøet kan fange en tast før OpenDevelop får den. På Ubuntu åpner for eksempel Ctrl+Alt+T en terminal, Ctrl+Alt+L kan låse skjermen, Ctrl+Alt+F10 kommer ikke frem, Ctrl+Alt+Left og Ctrl+Alt+Right kan bytte arbeidsområde, og Alt+F7, Alt+F8 og Alt+F10 flytter, endrer størrelse på og maksimerer vinduer. Gi kommandoen en annen tast under **Verktøy > Alternativer > Generelt > Tastatur**, eller endre tasten i skrivebordsmiljøet.

## Windows {#windows}

AltGr med en bokstav skriver alltid tegnet. For en snarvei med Ctrl+Alt bruker du Alt-tasten til venstre.
