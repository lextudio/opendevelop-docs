# Redigere kode

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Les og forbedre kode](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Fullføring {#completion}

I C#- og Visual Basic-filer, og i andre språk med språkstøtte, åpnes en liste med forslag mens du skriver. Fortsett å skrive for å begrense den, bruk piltastene for å flytte deg og trykk på Tab eller Enter for å sette inn den merkede oppføringen.

![Listen med forslag etter at plants. er skrevet i en C#-fil](../../manual/images/completion.png)

- Ctrl+mellomrom åpner listen selv.
- Ctrl+Shift+mellomrom viser parameterne til metoden du kaller.

**Verktøy > Alternativer > Tekstredigeringsprogram > Kodefullføring** bestemmer når listen åpnes, og hvilke taster som setter inn en oppføring.

Listen forteller deg også mer, som på bildet:

- Ved siden av et navn ser du parameterne, og i enden av raden typen eller navneområdet. Bokstavene du har skrevet, er fete, og et foreldet medlem er gjennomstreket.
- Knappene under listen viser bare noen typer oppføringer, for eksempel metoder eller typer. Pek på en knapp for å se hvilken type.
- **Ikke importert** viser eller skjuler oppføringene der filen din ennå ikke bruker navneområdet. OpenDevelop husker dette valget.
- En tast som `.` eller `(` setter bare inn oppføringen der språket tillater det. Der du skriver et nytt navn, for eksempel parameteren til et lambda-uttrykk, setter bare Tab og Enter inn en.
- I språk med en språkserver kan Tab erstatte hele ordet ved markøren, hvis serveren støtter det.

Hvor mye du ser, avhenger av språket. Bildet er fra Windows. Jeg har ikke prøvd knappene og tastene ennå.

## Hint mens du leser {#hints-while-you-read}

Redigeringsprogrammet viser mer av det språket vet. Dette virker i C# og i alle språk der språkserveren tilbyr det.

![C#-kode med innebygde hint, et uthevet symbol og sammenfoldingsmerker i margen](../../manual/images/editor-language.png)

- **Innebygde hint** er små, grå tekster i linjen. De navngir parameteren en verdi går til (`scale:`, `label:`), og typen `var` står for (`: double`). De er med på bildet ovenfor.
- **Uthevede forekomster**: Sett markøren på et symbol, så får de andre bruksstedene i filen en bakgrunn.
- **Parameterhjelp** åpnes når du skriver et komma i et kall, og parameteren du står på, er fet. Utgivelsesmerknadene sier at den også åpnes på `(` og med Ctrl+Shift+mellomrom, og at den lister opp overlastingene til en metode.

  ![Parameterhjelp for Square.Area, med den andre parameteren i fet skrift](../../manual/images/parameter-help.png)

- **Sammenfolding** følger strukturen i koden, se [Sammenfolding](#folding).

Innebygde hint kan slås av i **Verktøy > Alternativer > Tekstredigeringsprogram > Markører og linjaler**, med **Vis innebygde parameter- og typehint**. **Uthev symboler** på samme side slår av forekomstene.

## Lyspære {#light-bulb}

Når OpenDevelop kan rette eller forbedre koden ved markøren, viser det en lyspære. Klikk på den for å se forslagene. De kommer fra Roslyn og fra analysene i prosjektet ditt.

## Navigere {#moving-around}

| Gå til | Kommando | Hurtigtast |
|---|---|---|
| En linje, en type eller en fil | **Søk > Gå til** | Ctrl+G |
| Definisjonen av et symbol | **Søk > Gå til definisjon** | F12, eller Ctrl+klikk |
| Implementasjonen av et grensesnittmedlem | **Søk > Gå til implementasjon** | Ctrl+F12 |
| Typen til en variabel eller et medlem | **Søk > Gå til typedefinisjon** | |
| Alle bruksstedene til et symbol | **Søk > Finn referanser** | Shift+F12 |
| Stedene som kaller en metode | **Søk > Finn kallere** | |
| Metodene en metode kaller | **Søk > Finn kalte funksjoner** | |
| Avledede typer og overstyringer | **Søk > Finn avledede symboler** | F6 |
| Basistyper og basismedlemmer | **Søk > Finn basissymboler** | Alt+Home |
| Den samsvarende klammeparentesen | **Søk > Gå til samsvarende parentes** | Ctrl+] |
| Den neste fanen | **Vindu > Neste vindu** | Ctrl+Tab |

**Søk > Gå til** (Ctrl+G) lister også opp symbolene i løsningen, for eksempel typer og metoder, et øyeblikk etter at du har skrevet. Kallerne og de kalte metodene vises i panelet **Søkeresultater**. Gå til implementasjon og Gå til typedefinisjon hopper til stedet. Hva de gjør når det er flere steder, ble ikke prøvd.

I en stor løsning kan **Finn referanser** ta ett minutt eller mer. Statuslinjen viser at det kjører, og **Avbryt**-knappen der avslutter det.

### Hvor ofte noe brukes {#openlens}

I C# og Visual Basic sier en linje over hver type og hvert medlem hvor ofte det brukes, for eksempel «3 references». Dette er OpenLens. Klikk på den for listen over stedene. Tellingen slutter på «99+ references», som i Visual Studio. Listen har fortsatt alle, men i en stor løsning kan det ta ett minutt eller mer å åpne den; statuslinjen viser at søket kjører.

Et bokmerke markerer en linje du vil komme tilbake til. Ctrl+K, Ctrl+K setter eller fjerner et, og Ctrl+K, Ctrl+N og Ctrl+K, Ctrl+P går til det neste og det forrige. Panelet **Bokmerker** lister opp alle.

## Dra og slipp {#drag-and-drop}

Du kan bruke musen mellom OpenDevelop og andre programmer:

- Slipp en fil på redigeringsprogrammet for å åpne den.
- Dra merket tekst til et annet program, eller tekst fra et annet program inn i redigeringsprogrammet. Escape avbryter draingen.

Dette ble prøvd på Windows, og det ble også kopiering av tekst til Notepad og tilbake. Jeg prøvde det ikke på macOS og Linux.

## Sette inn og overskrive {#insert-and-overwrite}

Statuslinjen viser **INS** mens skriving setter inn tekst, og **OVR** mens den overskriver teksten etter markøren. Insert-tasten bytter mellom de to, som i Visual Studio. Mac-tastaturer har ingen Insert-tast. Jeg har ikke prøvd dette ennå.

## Finn og erstatt {#find-and-replace}

**Søk > Finn** (Ctrl+Shift+F) og **Søk > Erstatt** (Ctrl+H) søker i merkingen, det gjeldende dokumentet, alle åpne dokumenter, prosjektet eller løsningen. De godtar ren tekst, jokertegn og regulære uttrykk. **Finn alle** lister opp alle treff i panelet **Søkeresultater**. F3 går til neste treff.

## Gi nytt navn {#rename}

Sett markøren på et symbol og velg **Søk > Gi nytt navn**, eller trykk på Ctrl+R, Ctrl+R. Dette endrer symbolet overalt i løsningen, i motsetning til finn og erstatt, som bare sammenligner tekst.

Fra OpenDevelop 6.0.2 skriver du det nye navnet i en boks oppå det gamle i redigeringsprogrammet. Under boksen finner du valgene **Gi overlastinger nytt navn** (vises for medlemmer, for eksempel metoder), **Ta med kommentarer** og **Ta med strenger**; de er slått av til å begynne med. Trykk Enter for å gi nytt navn. Trykk Escape eller klikk et annet sted for å avbryte. Hvis et navn ikke kan brukes, blir boksen rød, viser årsaken og forblir åpen. Tidligere versjoner spør etter det nye navnet i en dialogboks. Et navn fra .NET eller fra en pakke, for eksempel `Console`, kan ikke gis nytt navn, og statuslinjen sier fra om det.

## Formatering {#formatting}

Menyen **Rediger > Format** rykker inn, formaterer på nytt og kommenterer ut kode, endrer store og små bokstaver, sorterer linjer og konverterer mellom tabulatorer og mellomrom. Hurtigmenyen i redigeringsprogrammet har også kommandoer for å kommentere ut, rykke inn og formatere koden på nytt.

**Formater på nytt** (Ctrl+K, Ctrl+D) virker også i prosjektfiler og andre XML-filer. Den formaterer merkingen, eller hele filen hvis ingenting er merket. Den endrer bare blanktegnene mellom markeringene. En fil som ikke er velformet XML, forblir som den er, og panelet Feil sier hvorfor. Jeg prøvde hele filen fra hurtigmenyen i en `.xml`-fil, på macOS med Apple silicon, men ikke en merking, en prosjektfil eller hurtigtasten.

Redigeringsprogrammet kan gjøre dette når du lagrer. I **Verktøy > Alternativer > Tekstredigeringsprogram > Virkemåte**, under **Lagring**, velger du **Formater dokumentet ved Lagre og Lagre alle**. Alternativet ved siden av fjerner og sorterer `using`-direktiver ved lagring. Begge er av til å begynne med. Jeg prøvde formatering med **Fil > Lagre** på en C#-fil; jeg prøvde ikke `using`-alternativet.

### EditorConfig {#editorconfig}

Hvis mappen til en fil, eller en over, har en `.editorconfig`-fil, henter redigeringsprogrammet disse innstillingene fra den:

- innrykksstilen, innrykksstørrelsen og tabulatorbredden;
- `insert_final_newline` og `trim_trailing_whitespace`, når du lagrer.

En innstilling i filen går foran den samme innstillingen i **Verktøy > Alternativer**. Etter at du har endret en `.editorconfig`-fil, velger du **Rediger > Format > EditorConfig: Last inn på nytt**. **Rediger > Format > EditorConfig: Vis gjeldende innstillinger** viser hva som gjelder for den åpne filen.

## Store filer {#large-files}

En fil på over 3 000 000 tegn åpnes med meldingen **Stor fil**. Ifølge meldingen virker syntaksfarging, søk, redigering og fullføring med Ctrl+mellomrom fortsatt, mens semantisk farging, diagnostikk underveis, OpenLens, innebygde hint, sammenfolding og fullføring mens du skriver er slått av for den filen. Jeg kontrollerte bare at meldingen vises, og at filen har syntaksfarging.

## Store løsninger {#large-solutions}

Etter at du har åpnet en løsning med mange prosjekter, tar det en stund før feil og referanseantall vises, særlig på en treg datamaskin. Fullføringen venter ikke på dem: OpenDevelop stopper tellingen mens det lager listen. Utviklerne prøvde dette med løsningen til selve OpenDevelop på Ubuntu, på en datamaskin med fire prosessorer: Fullføringslisten kom etter ett til to sekunder mens tellingen pågikk, og feil kom og gikk innen 20 sekunder.

## Skrive kinesisk, japansk eller koreansk {#typing-chinese-japanese-or-korean}

Tekst du setter sammen med en inndatametode på macOS eller Linux, er understreket til du godtar den. Ett **Angre** fjerner da hele teksten. Jeg prøvde ikke dette.

## Ulagrede filer {#unsaved-files}

OpenDevelop spør om hver endrede fil når du lukker det, også om en som ikke hører til noen åpen løsning. Jeg prøvde det med to tekstfiler, gjennom automatiseringen i IDE-en på macOS: Å avbryte holdt IDE-en åpen, og å lagre skrev begge filene.

OpenDevelop kopierer også ulagret tekst med noen sekunders mellomrom. Etter et krasj eller strømbrudd tilbyr neste oppstart å gjenopprette den. Fra OpenDevelop 6.0.2 åpner **Gjenopprett** også løsningen eller mappen på nytt og legger deretter teksten inn i filene.

## Sammenfolding {#folding}

Klikk på merket til venstre for en blokk for å folde den sammen. Ctrl+M, Ctrl+M gjør det samme for blokken ved markøren, og Ctrl+M, Ctrl+L for alle blokker. **Rediger > Sammenfolding > Vis bare definisjoner** folder sammen metodekroppene.

## Kodemaler {#code-templates}

En kodemal er et kort ord som står for et stykke kode. Skriv ordet og trykk på Tab for å sette inn koden. Du kan endre malene og legge til egne i **Verktøy > Alternativer > Koding > Kodemaler**.

## Visningsalternativer {#display-options}

**Verktøy > Alternativer > Tekstredigeringsprogram** har sidene for redigeringsprogrammet:

- **Generelt**: linjenumre, minikartet, tekstbryting, sammenfolding og referanseantallene over typer og medlemmer. Minikartet viser hele filen i høyre kant, mellom teksten og det loddrette rullefeltet. Det er av som standard.
- **Markører og linjaler**: mellomrom, tabulatorer, den gjeldende linjen, en kolonnelinjal, uthevede symboler og innebygde hint.
- **Virkemåte**: tabulatorer, innrykk og musehjulet.

Om skrifter og farger, se [Skrifter, farger og temaer](appearance.md).

## Hva som ble prøvd {#what-was-tried}

I en testversjon av 6.0.0 på macOS med Apple silicon, gjennom automatiseringen i IDE-en. Kontrollene ligger i `tests/check-features.py`.

I et C#-konsollprosjekt:

- de tre innebygde hintene på bildet ovenfor, de uthevede bruksstedene til `area` og sammenfoldingen av de to klassene og `Main`;
- parameterhjelp etter at et komma ble skrevet (`double Square.Area(int scale, string label)`, med `string label` som aktiv parameter), og etter at `(` ble skrevet i et kall av en metode med to overlastinger, der begge ble listet opp;
- symbolet `Square` i **Gå til**;
- **Gå til implementasjon** fra `IShape.Area` til `Square.Area`, **Gå til typedefinisjon** fra en variabel til klassen, og **Finn kallere** (ett sted funnet);
- **Finn kalte funksjoner** på `Main`: to steder funnet, `Calc.Add` og konstruktøren til `Calc`; `Console.WriteLine` ble ikke listet opp;
- minikartet var av til å begynne med og vistes etter at jeg slo det på.

I et Visual Basic-konsollprosjekt: Fullføring etter `name.` listet opp 122 oppføringer, inkludert `Chars`; informasjonen ved pekeren på `name` sa `(local variable) name As String`; lyspæren tilbød 7 handlinger på en linje, for eksempel **Extract method**; og byggefeilen `'Len' is not a member of 'String'` var også markert i redigeringsprogrammet. Verken innebygde hint eller uthevede bruksteder vistes i Visual Basic.

Med HTML-språkserveren (`vscode-langservers-extracted`, se [HTML IntelliSense](html-intellisense.md)): Koblingene `other.html` og `x.png` ble funnet, sammenfolding virket, begge taggene i et element ble uthevet, informasjonen ved pekeren på `div` beskrev elementet, **Formater dokument** rykket inn med tabulatorer, og fullføringslisten åpnet seg etter at `<` ble skrevet. Serveren tilbød ingen hurtigrettinger: IDE-en svarte at den ikke håndterer kodehandlinger.

Ikke prøvd: Ctrl+Shift+mellomrom, å slå av de innebygde hintene og uthevingene, andre språkservere, Windows og Linux. Automatiseringen har ingen måte å trykke på den hurtigtasten på eller å endre de alternativene på, og jeg klikket ikke gjennom vinduene for hånd. Lyspæren har ingen ramme.
