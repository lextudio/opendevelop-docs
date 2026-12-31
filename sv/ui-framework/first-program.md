# Ditt första OpenAvalon-program {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Den här sidan skapar ett litet fönster och kör det. Stegen är desamma på Windows, macOS och Linux.

Du behöver OpenDevelop 6.0.0 eller nyare och .NET 10 SDK eller ett senare; se [Installera OpenDevelop](../manual/installation.md). Paketen kommer från nuget.org, så det finns inget annat att konfigurera. [OpenAvalon](openavalon.md) berättar vad ramverket är.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Ditt första WPF-program](../manual/walkthroughs/first-wpf-program.md), [Visa data i ett WPF-fönster](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Skapa projektet {#create-the-project}

1. Välj **Arkiv > Nytt > Lösning**.
2. Skriv `openavalon` i sökrutan och markera OpenAvalons **WPF Application** för C#.
3. Ange projektnamnet `HelloWpf` och välj en plats.
4. Ställ in alternativet **Framework** på den .NET-version som du har.
5. Välj **Skapa**.

## Använd ett Microsoft WPF-projekt i stället {#switch-to-librewpf}

Den andra mallen **WPF Application** skapar ett projekt för Microsofts WPF, som bara körs på Windows. En rad ändrar det: högerklicka på projektet i panelen **Projekt**, välj **Redigera projektfil** och ändra den första raden från `<Project Sdk="Microsoft.NET.Sdk">` till:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Numret efter snedstrecket är versionen. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) listar nyare. [Migrera ett program](migrating.md) har mer om detta.

## Lägg till text {#add-some-text}

Öppna `MainWindow.xaml` och ersätt de sista raderna, från `Title` och framåt, med dessa:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Bygg och kör {#build-and-run}

1. Välj **Bygg > Bygg lösning**. Det första bygget laddar ned paketen, vilket kan ta några minuter.
2. Markera fliken **Design** för `MainWindow.xaml`. Den visar fönstret med din text:

   ![Designvyn visar fönstret med dess text](../../ui-framework/images/first-program.png)

3. Välj **Felsök > Kör utan felsökare**. Fönstret öppnas.

Före det första bygget kan redigeraren markera WPF-typer och andra namn som fel. Bygget laddar ned paketen och skapar den saknade koden, och sedan försvinner markeringarna.

## Nästa steg {#next-steps}

- [Migrera ett program som du redan har](migrating.md).
- [Redigera kod](../manual/editor.md) och [Felsökning](../manual/debugging.md) fungerar som för alla andra projekt.

Jag provade ett projekt från den här mallen i en testversion av 6.0.0 på macOS med Apple silicon och .NET 11, genom utvecklingsmiljöns automatisering: det öppnades i designern och startade. Jag skapade projektet på kommandoraden, inte i dialogrutan. Med OpenAvalon 12.0.0-preview.242 har jag bara byggt det på macOS. På Windows byggdes och startades ett nytt projekt med 12.0.0-preview.225. Jag har inte provat Linux.
