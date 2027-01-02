# Aspire

[Aspire](https://aspire.dev/) starter et sett med tjenester fra ett C#-prosjekt, **AppHost**. Aspire-tillegget oppretter slike apper og kjører dem fra OpenDevelop, med ditt eget kommandolinjeverktøy `aspire`.

> **Nytt og i forhåndsversjon.** Tillegget er en del av utgivelsen `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) og virker med OpenDevelop 6.0.0 og nyere. Installer det fra **Tilleggsadministrasjon**, slik [Ekstra tillegg](extra-addins.md) beskriver.

## Hva du trenger {#what-you-need}

- **Aspire CLI**. Se [hvordan du installerer det](https://aspire.dev/get-started/install-cli/). Jeg brukte versjon 17.0.2.
- .NET SDK.
- Docker eller Podman bare for ressurser som kjører i beholdere, for eksempel en Redis-hurtigbuffer.

OpenDevelop leter etter `aspire` i banen i **Verktøy > Alternativer > Verktøy > Aspire**, deretter i variabelen `OD_ASPIRE`, deretter i `PATH` og de vanlige installasjonsmappene. CLI-en bruker den .NET SDK-en du har valgt i **Verktøy > Alternativer > .NET SDK**. I en mappe du ikke klarerer, kjører verken **Legg til Aspire-støtte**, **Kjør** eller **Legg til en integrasjon**.

## Starte med Aspire {#start-with-aspire}

**En ny app.** Velg **Fil > Ny Aspire-app**, eller den samme knappen i Aspire-vinduet. Oppgi en mappe og et navn. OpenDevelop oppretter startløsningen for Aspire (en AppHost, tjenestestandarder, en webgrensesnittdel og et API), åpner den og gjør AppHost til oppstartsprosjekt. Første gang lastes også malene ned.

**En eksisterende løsning.** Velg **Legg til Aspire-støtte** i hurtigmenyen til løsningen eller til et webprosjekt, og velg prosjektene Aspire skal starte. Et nytt AppHost-prosjekt legges til i løsningen og blir oppstartsprosjekt. Hvis løsningen allerede har en AppHost, legges prosjektene til i den. Tjenesteprosjektene dine endres ikke. For å koble én tjeneste til en annen bruker du `WithReference` i kildekoden til AppHost selv.

## Kjøre med F5 {#run-with-f5}

Med AppHost som oppstartsprosjekt starter **F5** AppHost og .NET-tjenestene i den fra IDE-en, uten kommandoen `aspire`. Beholdere og andre programmer startes fortsatt av Aspire.

- Feilsøkeren kobler seg til hver tjeneste som har et stoppunkt, eller som bruker et bibliotek som har det, fra programmet starter. Den feilsøker AppHost hvis AppHost har et stoppunkt. Uten noe stoppunkt feilsøkes ingenting, og Aspire-vinduet sier det.
- For å feilsøke bare ett prosjekt høyreklikker du på det i Aspire-vinduet og velger **Feilsøk dette prosjektet med F5**.
- Når mer enn ett program feilsøkes, se [Feilsøke flere programmer](debugging.md#debug-several-programs).
- **Ctrl+F5** kjører alt uten feilsøkeren. **Shift+F5** stopper AppHost og alle tjenestene.
- En tjeneste utenfor løsningen, eller en enkelt C#-fil, kjører, men feilsøkes ikke.
- Nettleseren åpner seg ikke av seg selv. Bruk **Åpne Aspire-instrumentbordet** i Aspire-vinduet.
- Utdataene fra AppHost ligger i panelet Utdata, kategorien **Aspire**. Hvis du feilsøker AppHost, har feilsøkingsutdataene dem også, med påloggingstokenet til instrumentbordet. Fjern tokenet før du deler disse utdataene.

## Aspire-vinduet {#the-aspire-window}

Åpne det med **Verktøy > Aspire**. Linjen under verktøylinjen viser CLI-versjonen, AppHost og om den kjører.

| Knapp eller menyelement | Hva det gjør |
|---|---|
| **Kjør** | Kjører `aspire run` i terminalen. Listen viser deretter ressursene med tilstand, helse og endepunkter. |
| **Stopp** | Stopper AppHost og ressursene. |
| **Koble til feilsøkeren** | Kobler til det merkede .NET-prosjektet. Stoppunktene virker fra da av, ikke fra programmet starter. |
| **Følg loggene til den merkede ressursen** | Åpner en terminalfane med loggene. |
| **Legg til en integrasjon** | Kjører `aspire add` i terminalen. |
| **Kontroller miljøet** | Kjører `aspire doctor` og viser resultatet i en melding. |
| **Åpne Aspire-instrumentbordet** | Åpner instrumentbordet i nettleseren din. |

Hurtigmenyen til en ressurs kan også åpne den i nettleseren og starte, stoppe, omstarte eller bygge den på nytt.

## Utviklingssertifikatet for HTTPS {#the-https-development-certificate}

**Kjør** endrer aldri hva datamaskinen din stoler på. Hvis terminalen sier at utviklingssertifikatet for HTTPS ikke er klarert, og du vil klarere det, kjører du dette selv. Systemet spør om passordet ditt.

```bash
aspire certs trust
```

## Hemmeligheter {#secrets}

Kommandoen `aspire describe` skriver ut hele miljøet for hver ressurs, hemmeligheter inkludert. Les utdataene før du kopierer dem inn i en feilrapport.

## Hva som ble prøvd {#what-was-tried}

På macOS med Apple silicon, en testversjon av 6.0.0 og Aspire CLI 17.0.2, uten en beholderkjøretid, gjennom automatiseringen i IDE-en. Kontrollene ligger i `tests/check-aspire.py`.

- **Legg til Aspire-støtte** på en løsning med to webprosjekter, **Kjør**, tilkobling av feilsøkeren og stopp ved et stoppunkt, og **Stopp**.
- **Fil > Ny Aspire-app**, kjørt som en kommando og ikke klikket med musen.
- **Følg logger** og **Legg til en integrasjon** åpnet terminalfanene sine. Jeg leste ikke loggene og la ikke til noen integrasjon.

Med en senere testversjon ble også F5 med et stoppunkt i hver av to tjenester prøvd: Begge ble feilsøkt og stoppet på sin linje, og **Stopp** avsluttet dem. Resten av [Kjøre med F5](#run-with-f5) ble ikke prøvd.

Ikke prøvd: knappen for en ny app, menyen for et enkelt prosjekt, knappene for instrumentbordet og endepunktene, resultatet av **Kontroller miljøet**, start og stopp av enkeltressurser, alternativsiden, ressurser i beholdere, Windows og Linux.
