# Projekttyper och språk

**Arkiv > Nytt > Lösning** öppnar fönstret Nytt projekt. Dess mallar kommer från det .NET SDK som är valt under **Verktyg > Inställningar > Allmänt > .NET SDK**, så listan är den som `dotnet new list` visar för det SDK:t. Mallar som du lägger till med `dotnet new install` visas också.

Fönstret har två steg: först väljer du en mall, sedan namnger och konfigurerar du projektet. Den här sidan beskriver fönstret i OpenDevelop 6.0 på macOS. Äldre versioner hade en enda sida.

## Steg 1: välj en mall {#step-1-choose-a-template}

![Det första steget i fönstret Nytt projekt, med sökningen begränsad till Console App](../../manual/images/new-project.png)

Varje mall listas med sin ikon, sin beskrivning och en rad med sina språk och taggar, till exempel `C# · F# · VB · Common · Console`. Raden under listan anger hur många mallar som visas.

- **Sökrutan.** Skriv en del av ett namn, ett kortnamn, en beskrivning eller en tagg, till exempel `console` eller `blazor`. Rutan visar kortkommandot Ctrl+E, som jag inte har provat. Med `console` löd raden ”1 av 238 mall(ar) matchar.” När utvecklingsmiljön körs på ett annat språk har SDK:ts mallar namn på det språket om SDK:t har dem. Rutan hittar då inte det engelska namnet, men fortfarande kortnamnet, till exempel `console`, `classlib`, `xunit` eller `webapi`.
- **Vänstra sidan.** **Projekttyp** begränsar listan till en grupp: **Konsol**, **Skrivbord**, **Webb**, **Mobil**, **Bibliotek**, **Test**, **Moln och tjänster**, **AI** eller **Övrigt**. **Plattform** begränsar den till mallarna för **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** eller **Tizen**. **Alla projekttyper** visar allt; i det bygge som användes för den här sidan var det 55 poster. När du har skapat ett projekt listar en post **Senaste** överst de mallar som du har använt. Fönstret kommer också ihåg den grupp som du valde senast.
- **Språkrutan.** Rutan bredvid sökfältet filtrerar efter språk. Den börjar på **Alla språk**. Jag kunde inte kontrollera vilka val den erbjuder, eftersom testverktyget inte kan läsa dess öppna lista.

Markera en mall och välj **Nästa**.

## Steg 2: konfigurera projektet {#step-2-set-up-the-project}

![Det andra steget i fönstret Nytt projekt för Console App](../../manual/images/new-project-configure.png)

Titeln anger mallen och dess språk, till exempel ”Konfigurera ditt nya projekt: Console App (C#)”.

1. Ange **Projektnamn** och kontrollera **Plats**, särskilt första gången. **Lösningsnamn** följer projektnamnet om du inte ändrar det. Raden längst ned, **Skapa i**, visar mappen som kommer att skapas.
2. Låt **Skapa katalog för lösningen** vara markerat för att lägga lösningsfilen i en egen mapp.
3. **Språk** visar mallens språk, med .NET-versionen, till exempel `C# (.NET 10)`.
4. Ange **Mallalternativ** om du behöver. De är mallens egna alternativ. Console App erbjuder till exempel **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** och **Enable native AOT publish**. **Fler mallalternativ (avancerat)** tar alla andra alternativ så som du skulle skriva dem efter `dotnet new`.
5. Välj **Skapa**. Med ett tomt projektnamn är knappen inaktiverad. **Tillbaka** går tillbaka till det första steget.

När jag valde **Skapa** skrev OpenDevelop `HelloWorld.slnx` och projektmappen. Innan det öppnade lösningen frågade det om jag litar på mappen; se [Ditt första projekt](first-project.md#open-a-project-you-already-have).

## Projekt som inte är .NET-projekt {#folder-projects}

Från 6.0.1 kan Nytt projekt också skapa ett projekt som en lösning inte kan innehålla, till exempel ett Lazarus-projekt. OpenDevelop har själv ingen sådan mall; den kommer från ett tillägg, eller så har du lagt till den med `dotnet new install`.

För en sådan mall skriver OpenDevelop ingen lösning och döljer lösningens fält. Det nya projektet öppnas som en mapp, som med [Öppna en mapp](projects.md#open-a-folder). Låt **Skapa katalog för projektet** vara markerat för att lägga projektet i en mapp med dess namn; annars hamnar filerna direkt på platsen. Mallarna visas inte när du lägger till ett projekt i en öppen lösning.

Om du skriver en sådan mall ger du den taggen `"opens": "folder"` i dess `template.json`.

## Vilken mall för vilken uppgift {#which-template-for-which-job}

| Du vill ha | Leta efter |
|---|---|
| Ett kommandoradsprogram | **Console App** |
| Ett bibliotek för att dela kod | **Class Library** |
| Ett skrivbordsprogram för Windows | **WPF Application** eller **Windows Forms App**; se [UI-ramverk](../ui-framework/README.md) |
| En WPF-app för Windows, macOS och Linux | **WPF Application (OpenAvalon)**. Provat på macOS: den byggs, startar med F5 och öppnas i designern |
| En webbplats eller tjänst | **ASP.NET Core**-mallar, **Blazor Web App**, **Web API**, **Worker Service** |
| Tester | **xUnit**-, **MSTest**- eller **NUnit**-testprojekt; se [Enhetstestning](unit-testing.md) |
| En telefonapp eller plattformsoberoende app | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Från 6.0.1 står mallarna för Microsofts WPF och Windows Forms sist i listan på macOS och Linux, är märkta **Endast Windows** och anger den OpenAvalon-mall som körs överallt. När du skapar ett sådant projekt där frågar OpenDevelop om `EnableWindowsTargeting` ska läggas till, vilket projektet behöver för att byggas utanför Windows. **Avbryt** går tillbaka till fönstret.

Designerna för WPF och Windows Forms beskrivs i [Visuella designers](designers.md).
