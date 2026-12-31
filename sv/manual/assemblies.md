# Läs en sammansättning utan dess källkod {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop visar ett kompilerat .NET-program eller -bibliotek som C#-kod. Använd det för att se hur ett bibliotek som du använder fungerar, eller för att titta in i ett program som du har byggt. Dekompilatorn är motorn i [ILSpy](https://github.com/icsharpcode/ILSpy).

En sammansättning öppnas som ett skrivskyddat projekt i panelen **Projekt**. Panelen **Sammansättningar** från tidigare versioner är borta. För fler funktioner i dekompilatorn, såsom **Analysera**, metadatatabeller och jämförelser, se [Använd OpenDevelop som ersättning för ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Titta in i kod utan källkoden](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Öppna en sammansättning {#open-an-assembly}

1. Välj **Arkiv > Öppna > Sammansättning...**.
2. Markera en eller flera `.dll`- eller `.exe`-filer, ett NuGet-paket (`.nupkg`) eller ett program som har publicerats som en enda fil.

Du behöver ingen lösning för detta. Om en är öppen visas sammansättningen bredvid dess projekt.

Ett paket kan innehålla samma bibliotek för flera versioner av .NET. OpenDevelop frågar då vilka **Sammansättningar att öppna**, och den för den nyaste .NET-versionen är redan markerad. Om du öppnar två av dem har båda samma namn i panelen **Projekt**; de första raderna i varje fil anger vilken den kommer från.

### Andra vägar in {#other-ways-in}

- **Arkiv > Öppna > Öppna från körande process...** listar de .NET-program som körs under ditt konto. Markera ett för att se dess sammansättningar och lägg sedan till dem du vill ha, eller välj **Lägg till startsammansättning**.
- **Arkiv > Öppna > Öppna sammansättning från GAC...** finns endast i Windows.
- **Gå till definition** på en typ eller medlem i ett bibliotek öppnar dess kod när det inte finns någon källkod.
- Medan du felsöker kan du öppna en ram som saknar källkod. Se [Felsök kod som saknar källkod](debugging.md#decompiled-code).

De sammansättningar som du själv har öppnat öppnas igen vid nästa start. Det gör inte de som OpenDevelop öppnade för en definition. För att stänga en högerklickar du på den i panelen **Projekt** och väljer **Stäng**.

## Hitta en typ eller en medlem {#find-a-type}

Expandera sammansättningen i panelen **Projekt** för att se dess namnrymder. Expandera en namnrymd för att se dess typer, och en typ för att se dess medlemmar. En typ har också **Bastyper** och, om andra typer kan ärva från den, **Härledda typer**.

- Klicka en gång på en typ eller medlem för att se vilken fil som har dess kod. Mappen **Source** öppnas, och en ram markerar filen. Det du klickade på förblir markerat, och ingen fil öppnas.
- Dubbelklicka på en typ eller medlem för att öppna dess kod på rätt rad.
- Högerklicka på den och välj **Visa i källkoden** för att gå till filen i panelen. Samma meny har **Analysera**, **Decompile to new tab** och **Save Code...**.

Mappen **Source** har sammansättningens alla C#-filer, en för varje typ, och är stängd från början. Filen som du har i redigeraren markeras även där.

<a id="the-toolbar"></a>

## Läs koden {#read-the-code}

Öppna en typ, eller en fil i **Source**. Dess flik har ett lås och **[dekompilerad]** efter namnet. Du kan läsa och kopiera koden, men inte ändra den.

De första raderna anger var koden kommer från: sammansättningen och dess version, filen eller paketet, och versionerna av dekompilatormotorn och OpenDevelop. När sammansättningen har en PDB behåller de lokala variablerna namnen från dess källkod.

- **Gå till definition** och **Hitta referenser** fungerar som i din egen kod. **Hitta referenser** går också mellan din kod och en öppen sammansättning, i båda riktningarna.
- **Hitta bassymboler** och **Hitta härledda symboler** listar typerna ovanför och nedanför en typ.
- **Sök i Microsoft Docs...** öppnar dokumentationen för en .NET-typ eller -medlem i din webbläsare.
- **Visa IL** öppnar [IL-koden](ilspy.md#read-il) för en typ eller metod.

Dessa objekt finns på menyn som ett högerklick på ett namn öppnar. Första gången kan menyn sakna **Gå till definition**, **Hitta referenser** och de två efter dem, eftersom OpenDevelop fortfarande slår upp namnet. Öppna menyn igen.

## Spara den som ett projekt {#save-as-a-project}

Högerklicka på sammansättningen i panelen **Projekt**, välj **Spara som C#-projekt...** och markera sedan en mapp. OpenDevelop skapar i den en mapp med sammansättningens namn. Om den mappen finns och inte är tom sparas ingenting. För att spara flera sammansättningar tillsammans markerar du dem och väljer **Spara som lösning...**.

Ett meddelande anger hur många delar som inte kunde dekompileras. Även resurser sparas, och kompilerad XAML blir `.xaml`-filer igen.

Den sparade koden är en början, och den går kanske inte att bygga utan ändringar. Projektet för ett .NET Standard-bibliotek kan referera till filer i .NET-körmiljön på din dator. Om det inte går att bygga ersätter du dessa referenser med de NuGet-paket som biblioteket använder.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Inställningar {#options}

**Verktyg > Inställningar > Dekompilator** anger C#-versionen och kodens stil. Efter **OK** dekompileras de öppna sammansättningarna på nytt. Se [dekompilatorns inställningar](ilspy.md#options).

Avmarkera **Dekompilera kod utan symboler vid felsökning** om du inte vill ha dekompilerad kod under en felsökningssession.

## Provat och inte provat {#tried-and-not-tried}

Jag provade dessa steg på macOS och Linux med Newtonsoft.Json, Serilog, .NET-biblioteken och egna program, mest genom utvecklingsmiljöns automatisering. På Windows har utvecklarna provat att öppna från GAC och från en körande process.

Jag provade typerna och medlemmarna i panelen **Projekt** med Newtonsoft.Json i en testversion av 6.0.0 på macOS, genom automatiseringen, inte med en riktig mus.
