# Aspire

[Aspire](https://aspire.dev/) startar en uppsättning tjänster från ett C#-projekt, **AppHost**. Aspire-tillägget skapar sådana appar och kör dem från OpenDevelop, med ditt eget kommandoradsverktyg `aspire`.

> **Nytt och i förhandsversion.** Tillägget ingår i utgåva `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) och fungerar med OpenDevelop 6.0.0 och senare. Installera det från **Tilläggshanteraren**, enligt beskrivningen i [Extra tillägg](extra-addins.md).

## Vad du behöver {#what-you-need}

- **Aspire CLI**. Se [hur du installerar det](https://aspire.dev/get-started/install-cli/). Jag använde version 17.0.2.
- .NET SDK.
- Docker eller Podman endast för resurser som körs i behållare, till exempel en Redis-cache.

OpenDevelop letar efter `aspire` i sökvägen under **Verktyg > Inställningar > Verktyg > Aspire**, därefter i variabeln `OD_ASPIRE`, därefter i `PATH` och de vanliga installationsmapparna. CLI-verktyget använder det .NET SDK som du har valt under **Verktyg > Inställningar > .NET SDK**. I en mapp som du inte litar på körs inte **Add Aspire Support**, **Kör** och **Add an Integration**.

## Börja med Aspire {#start-with-aspire}

**En ny app.** Välj **Arkiv > New Aspire App...**, eller samma knapp i Aspire-fönstret. Ange en mapp och ett namn. OpenDevelop skapar Aspires startlösning (en AppHost, tjänsternas standardinställningar, en webbklient och ett API), öppnar den och gör AppHost till uppstartsprojekt. Första gången laddas även mallarna ned.

**En befintlig lösning.** Välj **Add Aspire Support...** på snabbmenyn för lösningen, eller för ett webbprojekt, och markera de projekt som Aspire ska starta. Ett nytt AppHost-projekt läggs till i lösningen och blir uppstartsprojekt. Om lösningen redan har en AppHost läggs projekten till i den. Dina tjänsteprojekt ändras inte. För att koppla en tjänst till en annan använder du själv `WithReference` i AppHost-projektets källkod.

## Kör med F5 {#run-with-f5}

Med AppHost som uppstartsprojekt startar **F5** AppHost och dess .NET-tjänster från utvecklingsmiljön, utan kommandot `aspire`. Behållare och andra program startas fortfarande av Aspire.

- Felsökaren ansluter till varje tjänst som har en brytpunkt, eller som använder ett bibliotek som har en, från programmets start. Den felsöker AppHost om AppHost har en brytpunkt. Utan brytpunkter felsöks ingenting, och Aspire-fönstret säger det.
- För att felsöka bara ett projekt högerklickar du på det i Aspire-fönstret och väljer **Debug This Project on F5**.
- När fler än ett program felsöks, se [Felsök flera program](debugging.md#debug-several-programs).
- **Ctrl+F5** kör allt utan felsökaren. **Shift+F5** stoppar AppHost och alla tjänster.
- En tjänst som ligger utanför lösningen, eller en enda C#-fil, körs men felsöks inte.
- Webbläsaren öppnas inte av sig själv. Använd **Open the Aspire Dashboard** i Aspire-fönstret.
- AppHost-projektets utdata finns i panelen Utdata, kategorin **Aspire**. Om du felsöker AppHost finns den även i felsökningsutdatan, med instrumentpanelens inloggningstoken. Ta bort token innan du delar den utdatan.

## Aspire-fönstret {#the-aspire-window}

Öppna det med **Verktyg > Aspire...**. Raden under verktygsfältet visar CLI-versionen, AppHost och om den körs.

| Knapp eller menyobjekt | Vad det gör |
|---|---|
| **Kör** | Kör `aspire run` i terminalen. Listan visar sedan resurserna med tillstånd, hälsa och slutpunkter. |
| **Stoppa** | Stoppar AppHost och dess resurser. |
| **Attach the Debugger** | Ansluter till det markerade .NET-projektet. Brytpunkter fungerar från och med då, inte från programmets start. |
| **Follow the Selected Resource's Logs** | Öppnar en terminalflik med loggarna. |
| **Add an Integration** | Kör `aspire add` i terminalen. |
| **Check Environment** | Kör `aspire doctor` och visar resultatet i ett meddelande. |
| **Open the Aspire Dashboard** | Öppnar instrumentpanelen i din webbläsare. |

Snabbmenyn för en resurs kan också öppna den i webbläsaren och starta, stoppa, starta om eller bygga om den.

## HTTPS-utvecklingscertifikatet {#the-https-development-certificate}

**Kör** ändrar aldrig vad din dator litar på. Om terminalen säger att HTTPS-utvecklingscertifikatet inte är betrott och du vill lita på det, kör du detta själv. Systemet frågar efter ditt lösenord.

```bash
aspire certs trust
```

## Hemligheter {#secrets}

Kommandot `aspire describe` skriver ut hela miljön för varje resurs, inklusive hemligheter. Läs dess utdata innan du kopierar den till en felrapport.

## Vad som har provats {#what-was-tried}

På macOS med Apple silicon, en testversion av 6.0.0 och Aspire CLI 17.0.2, utan någon körmiljö för behållare, genom utvecklingsmiljöns automatisering. Kontrollerna finns i `tests/check-aspire.py`.

- **Add Aspire Support** på en lösning med två webbprojekt, **Kör**, anslutning av felsökaren och stopp vid en brytpunkt, och **Stoppa**.
- **Arkiv > New Aspire App**, körd som ett kommando och inte klickad med musen.
- **Follow Logs** och **Add an Integration** öppnade sina terminalflikar. Jag läste inte loggarna och lade inte till någon integration.

Med en senare testversion provades även F5 med en brytpunkt i var och en av två tjänster: båda felsöktes och stannade på sin rad, och **Stoppa** avslutade dem. Resten av [Kör med F5](#run-with-f5) har inte provats.

Inte provat: knappen för en ny app, menyn för ett enskilt projekt, knapparna för instrumentpanel och slutpunkter, resultatet av **Check Environment**, att starta och stoppa enskilda resurser, inställningssidan, resurser i behållare, Windows och Linux.
