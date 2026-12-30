<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Skriv ett enkelt tillägg

Lägg till ett eget kommando på menyn "Verktyg" i OpenDevelop.

Det här är genomgången **Skriv ett enkelt tillägg** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa tilläggsprojektet {#create}

Välj "OpenDevelop Extension", ange ett namn och skapa lösningen.

Knapp i IDE:n: **Ny lösning**

## 2. Titta på kommandot {#look}

Öppna HelloCommand.cs från panelen "Projekt". \[Contribution\] talar om för bygget att klassen lägger till något i IDE:n. CommandConfiguration har kommandots namn och dess meny. ExecuteCommandAsync körs när användaren väljer det.

## 3. Ändra meddelandet {#change}

Byt ut "Hello from" i ExecuteCommandAsync mot en egen text.

## 4. Prova tillägget {#run}

Tryck på F5. En andra OpenDevelop startar med ditt tillägg och med egna inställningar. Välj ditt kommando på dess meny "Verktyg".

Knapp i IDE:n: **Starta felsökning**

## 5. Felsök tillägget {#breakpoint}

Klicka i marginalen till vänster om raden som börjar med "string document" för att sätta en brytpunkt och välj kommandot i den andra OpenDevelop igen. Den första visar var körningen stannade.

## 6. Gå vidare {#more}

Guiden visar hur du lägger till verktygsfönster, inställningar, redigeringsfunktioner och texter på flera språk och hur du publicerar ditt tillägg.

[Öppna guiden](../../../extensibility/getting-started.md)
