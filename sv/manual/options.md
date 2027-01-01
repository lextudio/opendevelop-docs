# Fönstret Inställningar

**Verktyg > Inställningar** öppnar fönstret med OpenDevelops inställningar. Ett träd till vänster listar sidorna, grupperade i kategorier, och sidan som du markerar visas till höger. I den här handboken betyder **Verktyg > Inställningar > Textredigerare > Allmänt**: öppna fönstret, markera **Textredigerare** och sedan **Allmänt**.

Vilka sidor du ser beror på ditt system och på vilka [tillägg](addins.md) du har. **macOS-fönster** finns till exempel bara på macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Lär känna OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Allmänt {#general}

| Sida | Vad den anger |
|---|---|
| **UI-språk** | Språket i menyer och fönster. Från 6.0.1 har varje språk sitt eget namn i listan. Från och med 6.0.2 ger en [knapp på menyraden](installation.md#language-of-the-ide) samma val. |
| **Utseende** | Den visuella stilen, statusraden och verktygsfälten, och var dokumentflikarna sitter. |
| **IDE-tema** | Det ljusa, mörka eller blå temat för fönstren. Se [Teckensnitt, färger och teman](appearance.md). |
| **Tangentbord** | Kortkommandona, och från 6.0.1 tangentschemat. Se [Kortkommandon](shortcuts.md). |
| **Projekt och lösningar** | Hur projekt byggs. Se [Bygga](building.md#build-options). |
| **.NET SDK** | Det SDK som bygger, felsöker och testar dina projekt. Se [Installera OpenDevelop](installation.md#choose-the-net-sdk). |
| **Läs in/spara** | Inläsning av användardata, upptäckt av ändringar gjorda utanför utvecklingsmiljön, standardkodningen för filer och om borttagna filer hamnar i [papperskorgen](projects.md#delete). |
| **Utdatafönster** | Format, radbrytning och teckensnitt i panelen **Utdata**. |
| **Uppgiftslista** | De kommentarstaggar som panelen **Uppgiftslista** samlar in. |
| **Uppdateringar** | Sökning efter nyare versioner. Se [Installera OpenDevelop](installation.md#updates). |

Ett nytt **UI-språk** slår igenom utan omstart på menyraden, panelernas titlar, statusraden, sammansättningsbläddraren och panelen **Chatt**. Jag växlade mellan engelska, förenklad kinesiska och japanska på macOS. Några få texter behåller det gamla språket tills du startar om, till exempel meddelandet om Begränsat läge som redan visas i statusraden och totalsumman i panelen **Enhetstester**.

**macOS-fönster** och **Terminal** beskrivs i [Teckensnitt, färger och teman](appearance.md). Kategorin har även **Förhandsfunktioner**.

## Kodning {#coding}

**Kodgenerering**, **Redigera standardfilhuvuden** och **Kodmallar**. Mallarna beskrivs i [Redigera kod](editor.md#code-templates).

## Textredigerare {#text-editor}

**Kodkomplettering**, **Allmänt**, **Markeringar och linjaler** och **Beteende** beskrivs i [Redigera kod](editor.md#display-options). **Syntaxtema** och **Syntaxmarkering** beskrivs i [Teckensnitt, färger och teman](appearance.md). Kategorin har även **Teckensnitt och färger**, **XML-alternativ**, **XML-scheman** och **WPF-redigerare**.

## Verktyg {#tools}

**iOS-signering**, **Android-signering** och **Windows-signering** förvarar dina team, nycklar och certifikat. Se [Publicera ett program](publishing.md#signing) och [Signera en iOS-app](ios-apps.md#sign-the-app).

**Externa verktyg** listar program som du startar från OpenDevelop. **Tjänstreferenser** anger sökvägen till det verktyg som skapar tjänstreferenser. **Enhetstester** har alternativen för [panelen Enhetstester](unit-testing.md).

## Pakethantering {#package-management}

**Allmänt** och **Paketkällor**. Se [Bygga](building.md#packages).

## Tillägg {#addins}

**Allmänt** och **Betrodda lagringsplatser**. Se [Tillägg](addins.md).

## Felsökning {#debugging}

**Allmänt** kan tillämpa Hot Reload-ändringar varje gång du sparar; se [Felsökning](debugging.md#change-code-while-it-runs). Kategorin har även **Symboler**.

## Designers och versionshantering {#designers-and-version-control}

**Windows Forms-designer** har sidorna **Allmänt**, **Rutnätsalternativ** och **Lokaliseringsmodell**. **Designyta** har alternativen för WPF-designern, och **Git AddIn** alternativen för Git-kommandona. Se [Visuella designers](designers.md) och [Git](git.md).
