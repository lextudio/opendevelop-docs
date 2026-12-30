<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Publiser et tillegg

Pakk tillegget ditt, test pakken og la andre installere det fra GitHub.

Dette er gjennomgangen **Publiser et tillegg** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Åpne tillegget ditt {#open}

Åpne løsningen til et tillegg som virker. Gjennomgangen "Skriv et enkelt tillegg" viser hvordan du skriver et.

## 2. Pakk tillegget {#pack}

Høyreklikk på prosjektet, velg "Åpne i terminal" og skriv inn denne kommandoen:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

Mappen bin/odaddin inneholder nå en fil med navnet på prosjektet som slutter på .odaddin.

Merk deretter trinnet som fullført.

## 3. Test pakken {#test}

Åpne "Verktøy > Tilleggsadministrasjon", velg "Installer fra arkiv" og velg filen. Start OpenDevelop på nytt og prøv tillegget slik brukerne dine kommer til å gjøre.

Merk deretter trinnet som fullført.

## 4. Publiser tillegget på GitHub {#release}

Legg koden i et offentlig GitHub-repositorium. Opprett en utgivelse der med taggen v1.0.0 og legg ved filen, på nettstedet eller med GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Taggen må stemme med versjonen av pakken.

Merk deretter trinnet som fullført.

## 5. Fortell andre hvordan de installerer det {#users}

Brukerne skriver inn ditt repositorium som owner/name i "Verktøy > Alternativer > Tillegg > Klarerte repositorier". Etterpå tilbyr "Tilleggsadministrasjon" tillegget ditt og oppdateringene av det. Et tillegg har alle rettighetene til brukeren, så fortell hvem du er.

Merk deretter trinnet som fullført.

## 6. Lær mer {#more}

Veiledningen viser reglene for versjoner og de andre måtene å publisere på.

[Åpne veiledningen](../../../extensibility/publishing.md)

## Les mer {#read-more}

- [AddIns](../../../manual/addins.md)
