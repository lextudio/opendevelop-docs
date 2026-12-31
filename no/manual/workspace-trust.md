# Hvorfor OpenDevelop spør om du stoler på en mappe

Når du åpner en løsning fra en mappe som er ny for det, spør OpenDevelop om du stoler på den mappen. Denne siden forklarer hvorfor. Hvordan du svarer, står i [Ditt første prosjekt](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Åpne et prosjekt du allerede har](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Å åpne et prosjekt kan kjøre koden i det {#opening-a-project-can-run-its-code}

En løsning er mer enn tekst. Flere ting en IDE gjør med den, kjører kode som fulgte med løsningen:

| Arbeid | Kjører kode fra mappen fordi |
|---|---|
| Gjenoppretting og bygging | MSBuild kjører målene og oppgavene prosjektfilene navngir |
| Kodeanalyse | Roslyn-analysatorer og kildegeneratorer lastes inn i IDE-en |
| Kjøring, feilsøking og testing | Programmet og testene i det startes |
| Designere | Designvisningen laster inn prosjektets assemblyer og kjører konstruktørene til kontrollene |
| Språktjenester | Fullføring og feil trenger referansene, noe som starter språkvertene |
| Terminal | Et skall starter i mappen |

En mappe fra en ukjent kilde kan derfor gjøre hva som helst på datamaskinen din så snart en av disse starter.

## Begrenset modus {#restricted-mode}

Hvis du ikke stoler på mappen, åpner OpenDevelop løsningen i begrenset modus. Ingenting av arbeidet ovenfor kjører: Du kan lese og redigere filene, bare med fargene fra grammatikken, og ingenting bygges eller startes. Terminalen sier det på statuslinjen. **Gjenopprett pakker** og **Kjør uten feilsøker** kontrollerer også tilliten.

En tillitsbeslutning dekker mappen og alt under den. OpenDevelop lar deg ikke stole på en hel stasjon eller brukermappen din, fordi det ville dekke altfor mye.
