# Publicera ett program

När ditt program är redo för andra kan OpenDevelop skapa det som de installerar: en diskavbildning för macOS, ett paket för Windows eller Linux, en Android-app eller en mapp för en webbserver.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Publicera en OpenAvalon-app](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Vad du kan skapa {#formats}

| Resultat | För | Skapas på |
|---|---|---|
| Diskavbildning (`.dmg`) eller program (`.app`, även som `.zip`) | macOS | macOS |
| Paket (`.msix`) | Windows och Microsoft Store | Windows |
| Paket (`.deb`) | Debian och Ubuntu | Linux eller macOS |
| Bundle (`.aab`) eller fil för direktinstallation (`.apk`) | Android och Google Play | Alla system |
| Mapp för en webbserver | Webbläsare | Alla system |

Kommandot finns för program som använder OpenAvalon, för Uno Platform-program för skrivbord och för Android- och webbläsarprojekt. Paketen för Windows och Linux kräver `OpenAvalon.Sdk` 12.0.0-preview.236 eller nyare.

Andra program med fönster får bara formaten för macOS, och bara om de har ett rent ramverk som `net10.0` som mål. Ett projekt för Microsofts WPF eller Windows Forms, med ett mål som `net10.0-windows`, har inte kommandot: använd `dotnet publish` i [terminalen](terminal.md). Ett ASP.NET Core-projekt har [**Publicera till mapp...**](web-projects.md#publish).

## Publicera {#publish}

1. Högerklicka på projektet i panelen **Projekt** och välj **Publicera…**.
2. **Vad som ska skapas:** välj resultatet. Det som inte kan skapas på din dator är grått, med orsaken.
3. **Om programmet:** ange namnet, program-ID:t, till exempel `com.example.notes`, och versionen. För en `.deb` anger du även **Paketansvarig**, som `Name <name@example.com>`. Alla som får paketet kan läsa det. Dessa värden sparas i projektfilen.
4. **Alternativ:** välj processor och [signatur](#signing). Dessa val är dina och ändrar inte projektet.
5. Välj **Mapp för resultatet** och starta. Ett äldre resultat i den mappen behålls.
6. Den sista sidan listar stegen, med en bock och tiden för varje. När det är klart öppnar **Visa i mapp** mappen.

Om det misslyckas visar panelen **Utdata** varför.

Den sista sidan visar även kommandot: det är ett enda `dotnet publish` med egenskaper. Kopiera det för att göra detsamma i ett skript eller i CI. Lösenord ingår inte.

På macOS skapar **Anpassa…** filer i projektet, till exempel `Platforms/macOS/Info.plist`, där du kan lägga till mer information. De används från och med då.

## Behöver du en signatur? {#signing}

En signatur talar om för systemet vem som har gjort programmet. För ett första test klarar du dig utan en egen:

| För | Utan egen signatur | Med en |
|---|---|---|
| macOS | macOS blockerar först nedladdningen. Användarna tillåter den under **Systeminställningar > Integritet och säkerhet** | Den öppnas normalt, efter att Apple har kontrollerat den |
| Windows | Microsoft Store tar emot paketet och signerar det självt. Utanför Store installerar Windows det inte | Windows installerar det där certifikatet är betrott |
| Linux | En `.deb` signeras inte | |
| Android | En nyckel för tester, endast för prov | Google Play tar emot den |

Nycklar och certifikat tillhör dig och inte projektet. De finns under **Verktyg > Inställningar > Verktyg**, på en sida för varje slag. Lösenord förvaras i systemets lager för hemligheter. En Linux-dator utan ett sådant lager frågar efter lösenordet varje gång.

### macOS {#macos}

Du behöver ett betalt medlemskap i Apple Developer Program och en nyckel från App Store Connect. Välj **Lägg till team** bredvid **Signatur** och följ stegen. Nyckeln behöver åtkomsten **Admin**, och Apple erbjuder dess fil bara en gång, så förvara den på en säker plats. OpenDevelop förvarar den i Macens nyckelring. Detta är inte den inloggning med Xcode som [iOS-appar](ios-apps.md#sign-the-app) använder.

Om din Mac ännu inte har något certifikat **Developer ID Application** leder OpenDevelop dig genom begäran. Sedan signerar det programmet, skickar det till Apple för kontroll och bifogar svaret till resultatet.

Stegen på den sista sidan är signering, skapande av diskavbildningen, att skicka den till Apple, att vänta på Apples kontroll och att bifoga svaret. Medan det signerar räknar det filerna, till exempel ”60 / 87”. Apples kontroll tar vanligtvis några minuter, ibland längre.

- Om macOS frågar efter lösenordet till din nyckelring väljer du **Tillåt alltid**. Annars frågar det igen för varje fil.
- macOS kan inte signera ett program som har en mapp med en punkt i namnet bredvid programmet, i `Contents/MacOS`. OpenDevelop säger det redan i början. Sådana mappar hör hemma i `Contents/Resources`.

För ett program som du redan har byggt använder du **Verktyg > Signera Mac-program…**. Det arbetar på en kopia och ändrar inte själva programmet.

### Windows {#windows}

**Windows-signering** listar dina certifikat för kodsignering. Om nyckeln finns på en signeringstoken kan ett fönster för token be om dess PIN-kod.

**Skapa testcertifikat…** skapar ett certifikat som gäller i ett år. OpenDevelop förvarar det i en fil, inte i Windows certifikatarkiv. Windows installerar ett paket signerat med det bara på datorer där certifikatet är betrott: välj **Spara certifikat…**, ta filen dit och lita på det själv. OpenDevelop gör inte det.

För Microsoft Store väljer du **Inte signerat, för Microsoft Store** och anger den **Utgivare** som Partner Center visar.

### Android {#android}

**Android-signering** har dina nycklar. **Lägg till Android-nyckel…** skapar en ny eller tar en från en fil.

::: warning Behåll en kopia av nyckeln
Varje uppdatering av en app kräver samma nyckel som tidigare. Om du förlorar nyckeln eller dess lösenord kanske du inte kan uppdatera appen. Använd **Spara en kopia…**.
:::

Att ta bort en nyckel från listan raderar inte dess fil.

## Vad som har provats {#what-was-tried}

Utvecklarna provade följande före utgivningen av 6.0.0:

| Resultat | Vad som provades |
|---|---|
| `.msix` | Skapat med guiden på Windows x64, inte signerat. Programmet i det startar; paketet installerades inte |
| `.deb` | Skapat med guiden på Ubuntu 26.04 på ARM64, och innehållet kontrollerat. Programmet startar. Installation med `apt` provades inte |
| `.app` och `.zip` | Skapade på macOS med samma kommando, utan certifikat. Programmet startades inte |
| `.apk` | Signerad med en nyckel som OpenDevelop skapade, och kontrollerad med Googles `apksigner`. Inte installerad |
| `.dmg`, `.aab`, mapp för en webbserver | Inte provat |
| Sidorna för Android- och Windows-nycklar | Att lägga till, spara och ta bort en Android-nyckel, på Windows och Ubuntu |

Signering med ett riktigt certifikat från Apple provades en gång i **Signera Mac-program**. Certifikatet fungerade, men macOS avvisade programmet, eftersom det hade en mapp med en punkt i namnet bredvid programmet. Apples kontroll provades inte från det fönstret eller från **Publicera…**.
