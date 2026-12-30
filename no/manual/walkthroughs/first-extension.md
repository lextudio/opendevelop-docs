<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Skriv et enkelt tillegg

Legg til en egen kommando i menyen "Verktøy" i OpenDevelop.

Dette er gjennomgangen **Skriv et enkelt tillegg** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett tilleggsprosjektet {#create}

Velg "OpenDevelop Extension", skriv inn et navn og opprett løsningen.

Knapp i IDE-en: **Ny løsning**

## 2. Se på kommandoen {#look}

Åpne HelloCommand.cs fra panelet "Prosjekter". \[Contribution\] forteller byggingen at klassen tilfører IDE-en noe. CommandConfiguration inneholder navnet på kommandoen og menyen den hører til. ExecuteCommandAsync kjøres når brukeren velger kommandoen.

## 3. Endre meldingen {#change}

Erstatt "Hello from" i ExecuteCommandAsync med en egen tekst.

## 4. Prøv tillegget {#run}

Trykk på F5. Et nytt OpenDevelop starter med tillegget ditt og med egne innstillinger. Velg kommandoen din i menyen "Verktøy" der.

Knapp i IDE-en: **Start feilsøking**

## 5. Feilsøk tillegget {#breakpoint}

Klikk i margen til venstre for linjen som begynner med "string document" for å sette et bruddpunkt, og velg kommandoen din i det andre OpenDevelop igjen. Det første viser hvor det stoppet.

## 6. Gå videre {#more}

Veiledningen viser hvordan du legger til verktøyvinduer, alternativer, redigeringsfunksjoner og tekster på flere språk, og hvordan du publiserer tillegget ditt.

[Åpne veiledningen](../../../extensibility/getting-started.md)
