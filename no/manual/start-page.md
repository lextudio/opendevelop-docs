# Startsiden og Hjelp-menyen

**Startside** åpnes når OpenDevelop starter uten en løsning eller fil å åpne. Den viser løsningene du har åpnet før. Menyen **Hjelp** har lenkene til nettsidene for prosjektet, oppdateringskontrollen og Om-vinduet.

Disse delene er prøvd med testversjoner av 6.0.0 på Windows og på macOS (Apple silicon).

## Startsiden {#the-start-page}

![Startsiden med fire nylige løsninger](../../manual/images/start-page.png)

Siden er en fane i dokumentområdet med disse delene:

- Et banner med logoen, produktnavnet, ordene **The .NET Workbench** og, til høyre, versjonen.
- Boksen **Velg prosjekt**. Den viser de nylige løsningene dine. Hver oppføring viser navnet, datoen for den siste endringen og banen. Løsninger som ikke lenger finnes på disken, utelates.
- Knappene **Åpne løsning**, **Ny løsning** og **Åpne GitHub-repositorium...** under listen. Hvis du har logget på [GitHub](../../manual/github.md), står navnet ditt ved siden av dem.
- Delen **Lær**. Den viser de første [gjennomgangene](walkthroughs.md) som du ikke har fullført, så mange som det er plass til i vinduet. Velg en for å åpne trinnene i panelet **Gjennomganger**, eller **Alle gjennomganger** for å se hele listen. **Skjul** fjerner delen. Hvis du vil ha den tilbake, velger du **Hjelp > Gjennomganger** og merker av for **Vis på startsiden** nederst i panelet.
- Nederst, merknaden om opphavsrett og opplysningen om at OpenDevelop er lisensiert under MIT-lisensen.

### Åpne siden igjen {#open-the-page-again}

Velg **Vis > Vis startside**. Siden åpnes ved oppstart bare når ikke noe annet er lastet inn. Ifølge programkoden regnes en løsning eller en fil som du angir på kommandolinjen, som lastet inn, og da vises ingen startside; jeg prøvde ikke dette. Jeg fant ingen innstilling som slår av siden.

### Åpne en nylig løsning {#open-a-recent-solution}

Klikk på navnet på løsningen, eller merk oppføringen og trykk på Enter. Løsningen åpnes, og startsiden lukkes av seg selv. Hvis du ikke har klarert mappen ennå, spør OpenDevelop først om du [stoler på opphavspersonene](../../manual/workspace-trust.md).

Et høyreklikk på en oppføring åpner en meny med to kommandoer:

- **Åpne filens mappe i Utforsker** viser mappen til løsningen i filbehandleren i systemet ditt.
- **Fjern fra listen over nylige prosjekter** tar oppføringen ut av listen. Filene i løsningen blir værende.

### Ikke prøvd {#not-tried}

**Åpne filens mappe i Utforsker**, siden etter at du har logget på GitHub, og siden på Linux.

## Hjelp-menyen {#the-help-menu}

Menyen har disse oppføringene:

| Oppføring | Hva den gjør |
|---|---|
| Kontekstavhengig hjelp (F1) | Nedtonet i testen, der ingenting var åpent. Ellers ikke prøvd. |
| Hjelpeemner (Alt+F1) | Åpner `https://github.com/lextudio/OpenDevelop/blob/master/README.md` i nettleseren din, ifølge menydefinisjonen. Jeg klikket ikke på den. |
| Gjennomganger | Åpner panelet med alle [gjennomgangene](walkthroughs.md). |
| Web | En liste over lenker, se nedenfor. |
| Se etter oppdateringer… | Ser etter en nyere utgivelse. Se [Installasjon](installation.md#updates). |
| Om... | Åpner Om-vinduet. |

OpenDevelop har ingen egen hjelpeviser: Oppføringen **Hjelpeemner** åpner en nettside.

### Undermenyen Web {#the-web-submenu}

Lenkene er OpenDevelop på GitHub, Dokumentasjon, Nedlastinger, Rapporter et problem, Bidra, Merknader om tredjepartskomponenter og Støtt OpenDevelop, og deretter prosjektene som OpenDevelop bygger på: AvalonEdit, AvalonDock, ILSpy, LibreWPF og SharpDbg. Oppføringene og nettadressene deres kommer fra menydefinisjonen. Jeg åpnet dem ikke.

### Om-vinduet {#the-about-window}

**Hjelp > Om...** åpner **Om OpenDevelop**. Fanen **Om** forteller hva OpenDevelop er, og viser versjonen, .NET-versjonen, operativsystemet, kulturen, om prosessen er 32- eller 64-biters, og hvor mye minne som brukes. Fanen **Versjonsinformasjon** ble ikke åpnet. Under fanene viser vinduet versjonen og opphavsretten. Oppgi opplysningene i dette vinduet når du rapporterer et problem; se [Problemløsing](troubleshooting.md).
