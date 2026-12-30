<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Merga grenar i Git

Arbeta på två grenar, merga dem och lös en konflikt.

Det här är genomgången **Merga grenar i Git** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Öppna en lagringsplats att öva i {#open}

Öppna en lösning i en Git-lagringsplats där du kan prova saker och där allt är committat. Genomgången "Spara versioner med Git" visar hur man skapar en.

## 2. Skapa en gren {#branch}

Högerklicka på den senaste committen, välj "Skapa gren" och ge grenen namnet idea. OpenDevelop visar i grafen vilken gren du är på.

Knapp i IDE:n: **Öppna Git Workbench**

## 3. Committa på grenen {#first}

Se till att idea är utcheckad. Om den inte är det dubbelklickar du på dess namn i grafen. Ändra en rad i en fil, spara den och committa den i panelen "Git-ändringar".

Markera sedan steget som klart.

## 4. Ändra samma rad på huvudgrenen {#second}

Dubbelklicka på huvudgrenens namn i grafen. Filen har sin gamla text igen. Ändra samma rad på ett annat sätt, spara och committa.

Markera sedan steget som klart.

## 5. Merga {#merge}

Högerklicka på idea i grafen och välj "Merga in i aktuell gren". Båda grenarna har ändrat samma rad, så Git kan inte avgöra vad som gäller och panelen "Git-ändringar" visar en konflikt. Med "Avbryt åtgärden" skulle du komma tillbaka till där du var.

Markera sedan steget som klart.

## 6. Lös konflikten {#resolve}

Dubbelklicka på filen i panelen "Git-ändringar". De två versionerna finns överst och resultatet finns under dem. Välj "Vänster", "Höger" eller "Båda", eller skriv raden själv. Välj sedan "Markera som löst" och därefter "Fortsätt" i panelen "Git-ändringar".

Markera sedan steget som klart.

## 7. Titta på resultatet {#look}

Grafen visar hur de två grenarna går ihop. Du behöver inte idea längre: högerklicka på namnet för att ta bort grenen. Dina commits finns kvar.

Knapp i IDE:n: **Öppna Git Workbench**

## Läs mer {#read-more}

- [Git](../../../manual/git.md)
