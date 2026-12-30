<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Publiser en OpenAvalon-app

Lag en pakke av programmet ditt som andre kan installere.

Dette er gjennomgangen **Publiser en OpenAvalon-app** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Åpne eller opprett programmet {#create}

Åpne OpenAvalon-prosjektet ditt, eller velg Fil > Ny > Løsning og deretter "OpenAvalon WPF Application".

## 2. Se at det virker {#run}

Trykk på F5 og prøv programmet. Lukk det etterpå.

## 3. Start veiviseren {#wizard}

Velg prosjektet i panelet "Prosjekter" og trykk på denne knappen, eller høyreklikk på prosjektet og velg "Publiser". Velg hva andre skal få: en .msix-pakke lages på Windows, en .app eller .dmg på macOS, en .deb-pakke på Linux og macOS.

Knapp i IDE-en: **Publiser**

## 4. Beskriv programmet {#about}

Skriv inn navnet, program-ID-en og versjonen. ID-en er den samme for alle versjoner, for eksempel com.example.myapp. Disse verdiene lagres i prosjektfilen. For en Linux-pakke må du også skrive inn vedlikeholderen.

## 5. Bestem om pakken skal signeres {#sign}

En signert pakke installeres uten advarsel. Til det trenger du et sertifikat for Windows, eller en Developer ID fra Apple for macOS. Du kan utelate signaturen mens du prøver veiviseren.

## 6. Hent pakken {#result}

Den siste siden bygger pakken. "Vis i mappe" tar deg til filen. Siden viser også kommandoen, som du kan bruke i egne skript.

## 7. Prøv den på en annen datamaskin {#try}

Installer pakken på en datamaskin uten .NET SDK. Øk versjonen før du publiserer på nytt.

## Les mer {#read-more}

- [Publish a program](../../../manual/publishing.md)
