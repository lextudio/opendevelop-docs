<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Publicera en OpenAvalon-app

Gör ett paket av ditt program som andra kan installera.

Det här är genomgången **Publicera en OpenAvalon-app** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Öppna eller skapa programmet {#create}

Öppna ditt OpenAvalon-projekt, eller välj "Arkiv > Nytt > Samling" och sedan "OpenAvalon WPF Application".

## 2. Se att det fungerar {#run}

Tryck på F5 och prova programmet. Stäng det sedan.

## 3. Starta guiden {#wizard}

Markera projektet i panelen "Projekt" och tryck på den här knappen, eller högerklicka på projektet och välj "Publicera". Välj vad andra ska få: ett .msix-paket skapas på Windows, en .app eller .dmg på macOS, ett .deb-paket på Linux och macOS.

Knapp i IDE:n: **Publicera**

## 4. Beskriv programmet {#about}

Ange namn, program-ID och version. ID:t är detsamma för alla versioner, till exempel com.example.myapp. Värdena sparas i projektfilen. Ange även paketansvarig för ett Linux-paket.

## 5. Bestäm om signering {#sign}

Ett signerat paket installeras utan varning. För det behöver du ett certifikat för Windows, eller ett Developer ID från Apple för macOS. Du kan hoppa över signaturen medan du provar guiden.

## 6. Hämta paketet {#result}

Den sista sidan bygger paketet. "Visa i mapp" leder till filen. Sidan visar också kommandot, som du kan använda i egna skript.

## 7. Prova det på en annan dator {#try}

Installera paketet på en dator som inte har .NET SDK. Höj versionen innan du publicerar igen.

## Läs mer {#read-more}

- [Publish a program](../../../manual/publishing.md)
