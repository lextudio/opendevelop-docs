<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Spara versioner med Git

Se vad du har ändrat, committa det och hitta det igen i historiken.

Det här är genomgången **Spara versioner med Git** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Öppna en lagringsplats {#open}

Öppna en lösning vars mapp är en Git-lagringsplats. För en ny lösning kör du först de här kommandona i panelen "Terminal":

```bash
git init
dotnet new gitignore
```

## 2. Ändra en fil {#change}

Ändra några rader i redigeraren och spara filen. Marginalen visar vilka rader som är nya eller ändrade.

## 3. Se dina ändringar {#changes}

Panelen "Git-ändringar" listar filerna du har ändrat. Dubbelklicka på en fil för att jämföra den med den senaste committen.

Knapp i IDE:n: **Visa Git-ändringar**

## 4. Committa {#commit}

Stagea filerna som hör ihop med plusknappen i panelen "Git-ändringar". Skriv kort vad du har gjort och välj "Commit". Markera sedan steget som klart.

## 5. Se historiken {#history}

Git Workbench visar alla commits och grenar. Markera en commit för att se vad den ändrade.

Knapp i IDE:n: **Öppna Git Workbench**

## 6. Arbeta på en gren {#branch}

På en gren kan du prova något utan att röra huvudversionen. Högerklicka på den senaste committen i Git Workbench och skapa en gren. Dubbelklicka på namnet på en annan gren för att gå tillbaka till den. Markera sedan steget som klart.

## Läs mer {#read-more}

- [Git](../../../manual/git.md)
