---
description: Skapa, bygg och kör din första C#-konsolapp i OpenDevelop, och öppna ett projekt som du redan har.
---

# Ditt första projekt

På den här sidan skapar du en konsolapp, bygger den och kör den.

Den handlar om versionen som du installerar. [Webbversionen](web.md) kör färre typer av projekt och har [egna steg](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Öppna ett projekt som du redan har](walkthroughs/open-existing-project.md), [Lär dig C#](walkthroughs/learn-csharp.md), [Ditt första konsolprogram](walkthroughs/first-console-program.md), [Lär dig Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Skapa projektet {#create-the-project}

1. Välj **Arkiv > Nytt > Lösning**. Fönstret Nytt projekt öppnas. Det kan ta en stund innan listan med mallar är fylld.
2. Skriv `console` i sökrutan, markera **Console App** och välj **Nästa**. Mallarna kommer från .NET SDK, så mallar som du har installerat med `dotnet new install` finns också i listan.
3. Ange projektnamnet `HelloWorld` och välj en plats. Lösningen får samma namn om du inte ändrar det.
4. Låt **Skapa katalog för lösningen** vara markerat och välj **Skapa**.

OpenDevelop skapar en lösningsfil, `HelloWorld.slnx`, och en mapp för projektet, och öppnar lösningen. Panelen **Projekt** visar innehållet, och `Program.cs` öppnas i redigeraren. Om den inte gör det dubbelklickar du på den där; jag har inte provat det här steget i den slutliga versionen.

![Den nya lösningen i panelen Projekt och Program.cs i redigeraren](../../manual/images/first-project.png)

En mall kan ha egna alternativ, till exempel vilket ramverk som ska vara mål. De finns i fönstrets andra steg, bredvid namnet. [Projekttyper och språk](templates.md) beskriver båda stegen.

## Bygg och kör {#build-and-run}

1. Välj **Bygg > Bygg lösning** eller tryck på Ctrl+Shift+B (Cmd+Shift+B på macOS). Panelen **Utdata** visar vad bygget gör. Om det hittar fel i koden visas de i panelen **Fellista**; dubbelklicka på ett fel för att gå till det.
2. Välj **Felsök > Kör utan felsökare** eller tryck på Ctrl+F5 (Alt+F5 på macOS). Programmet startar.
3. Tryck på F5 för att i stället köra det i felsökaren. [Felsökning](debugging.md) visar vad du kan göra där.

## Öppna ett projekt som du redan har {#open-a-project-you-already-have}

Välj **Arkiv > Öppna > Projekt/lösning** och markera en lösning eller en projektfil. Projekten måste vara i [SDK-stil](projects.md#sdk-style); konvertera äldre projekt först.

Om mappen är ny för OpenDevelop frågar programmet först om du litar på den. När du bygger ett projekt, öppnar en designer eller kör en analysator kan kod från mappen köras, så välj **Lita på mappen** endast om du vet var den kommer ifrån. Välj annars **Begränsat läge**: du kan läsa och redigera filerna, med enkel färgning, men inte bygga, köra, felsöka eller testa.

**Verktyg > Förtroende för arbetsyta** visar mapparna som du litar på, och där kan du lita på den öppna mappen eller återkalla förtroendet.

En lösning som du skapar i OpenDevelop är betrodd: jag skapade ett konsolprojekt och byggde det direkt.

## Lägg till i lösningen {#add-to-the-solution}

- En ny fil eller mapp: högerklicka på projektet i panelen **Projekt** och använd dess meny **Lägg till**.
- Ett annat projekt: högerklicka på lösningen och välj **Lägg till**.
- Ett NuGet-paket: välj **Projekt > Hantera paket**.

Om lösningen har flera projekt som kan köras markerar du det som ska startas i panelen **Projekt** och väljer **Projekt > Ange som uppstartsprojekt**.
