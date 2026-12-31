<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Öppna ett projekt som du redan har

Ta med en lösning eller en mapp från en annan redigerare och bygg och kör den sedan.

Det här är genomgången **Öppna ett projekt som du redan har** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Öppna projektet {#open}

Välj en lösning (.sln eller .slnx) eller en projektfil. OpenDevelop arbetar med projekt i SDK-stil: deras första rad anger en Sdk. Äldre projekt måste konverteras först.

Knapp i IDE:n: **Öppna projekt/lösning**

## 2. Bestäm om du litar på det {#trust}

När ett projekt byggs kan kod från dess mapp köras, så OpenDevelop frågar först. Välj "Lita på mappen" om du vet varifrån koden kommer. I "Begränsat läge" kan du läsa och redigera men inte bygga eller köra. Med "Verktyg > Förtroende för arbetsyta" ändrar du ditt beslut. Markera sedan steget som klart.

## 3. Bygg projektet {#build}

Tryck på F8. Om något är fel visas det i panelen "Fellista". Dubbelklicka på en post för att gå till stället. Om .NET SDK saknas eller är fel väljer du en annan i "Verktyg > Inställningar > .NET SDK". Markera sedan steget som klart.

## 4. Kör det {#run}

Om lösningen har flera program högerklickar du på det som ska startas i panelen "Projekt" och väljer "Ange som uppstartsprojekt". Tryck sedan på F5.

Knapp i IDE:n: **Starta felsökning**

## 5. Eller öppna en mapp {#folder}

"Arkiv > Öppna > Öppna mapp" öppnar en mapp utan lösning, precis som andra redigerare gör. Panelen "Projekt" visar dess filer, och ett Node.js-program eller en webbsida i .vscode/launch.json kan startas. Markera sedan steget som klart.

## 6. Gå vidare {#more}

Handboken berättar mer om lösningar, mappar och äldre projekt.

[Öppna handboken](../projects.md)

## Läs mer {#read-more}

- [Ditt första projekt](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
