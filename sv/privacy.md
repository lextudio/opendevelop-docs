# Integritet

Den här sidan handlar om webbplatsen [opendevelop.net](https://opendevelop.net), som drivs av LeXtudio Inc. Den handlar inte om programmet OpenDevelop som du installerar. Senast ändrad den 26 december 2026.

## Google Analytics, endast om du godkänner {#google-analytics-only-if-you-accept}

Vi vill veta vilka sidor som läses, så att vi kan förbättra dem. Webbplatsen använder Google Analytics för det, via Google Tag Manager, men först efter att du har valt **Godkänn**. Innan dess, och om du väljer **Avvisa**, kontaktar din webbläsare inte Google för den här webbplatsen, och webbplatsen sätter inga kakor.

Om du godkänner:

- Google får de sidor du öppnar, hur långt du rullar och de länkar och nedladdningar du väljer, tillsammans med typen av webbläsare och enhet, din ungefärliga plats och din IP-adress.
- Din webbläsare lagrar kakorna `_ga` och `_ga_4NTTFFSEWG` i upp till två år. De gör att besök från samma webbläsare kan kopplas ihop.
- Google kan behandla uppgifterna i USA och andra länder. Se [hur Google använder dessa data](https://policies.google.com/technologies/partner-sites).

Vi ser statistik, inte ditt namn.

## Ändra ditt val {#change-your-choice}

Du kan ändra ditt val när som helst: <CookieSettings />. Om du väljer **Avvisa** efter att du har godkänt stoppar webbplatsen Google Analytics och tar bort dess kakor.

Din webbläsare kommer ihåg valet i sin lokala lagring. Det skickas inte till oss. Om du tar bort den här webbplatsens data i din webbläsare frågar webbplatsen igen.

## Cloudflare {#cloudflare}

Cloudflare levererar den här webbplatsen. Liksom varje webbserver tar den emot din IP-adress och adressen till den sida du begär. Se [Cloudflares integritetspolicy](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop i webbläsaren {#opendevelop-in-the-browser}

Webbversionen körs i din webbläsare på [ide.opendevelop.net](https://ide.opendevelop.net/). Utvecklingsmiljön arbetar i din webbläsare och skickar inte din kod till oss. Endast när du använder Git med GitHub passerar det du klonar och pushar genom vår server. Det här avsnittet handlar endast om den adressen. Om du använder webbversionen på [någon annans server](manual/web-server.md) frågar du dem som driver den.

- Dina filer, dina inställningar och de paket som du återställer stannar i den här webbläsaren, i den lagring som den har för den adressen. Om du öppnar en mapp på din dator läser och ändrar OpenDevelop filerna i den, efter att webbläsaren har frågat dig.
- Medan ett dokument har ändringar som du inte har sparat behåller webbläsaren en kopia av dess text i samma lagring, med namnen på den öppna lösningen och filerna och markörens plats. Kopian försvinner när du sparar eller stänger dokumentet. Text som inte kunde återställas efter en krasch finns kvar tills du tar bort den.
- Cloudflare levererar sidan, liksom den gör för den här webbplatsen.
- När du klonar, hämtar eller pushar skickar din webbläsare Gits förfrågningar till ide.opendevelop.net, och ett litet program där, som körs hos Cloudflare, skickar dem vidare till GitHub. GitHub svarar inte sidor från andra webbplatser direkt. Lagringsplatsernas namn, deras innehåll och din inloggning passerar genom det programmet. Programmet har självt ingen kod som lagrar eller loggar dem. Det körs dock hos Cloudflare, som kan föra loggar över förfrågningarna, med din IP-adress och lagringsplatsernas namn: se [Cloudflares integritetspolicy](https://www.cloudflare.com/privacypolicy/). Du kan läsa [dess kod](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Du loggar in på GitHubs egen sida, med GitHub App **OpenDevelop Web**, så vi får aldrig ditt lösenord. GitHub ger sidan en nyckel för högst åtta timmar. Den finns bara i sidans minne och försvinner när du stänger eller läser in sidan igen. I dina inställningar hos GitHub kan du när som helst återkalla behörigheten. Se [GitHubs integritetsmeddelande](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Efter att du har loggat in hämtar din webbläsare ditt namn, din bild och listan över dina lagringsplatser direkt från GitHub.
- Utan Git behöver du ingen inloggning, och inget av detta händer.
- När du återställer eller söker efter paket kontaktar din webbläsare nuget.org och alla andra paketkällor som du har lagt till. De tar emot din IP-adress och paketens namn. Se [Microsofts integritetsmeddelande](https://go.microsoft.com/fwlink/?LinkId=521839) för nuget.org.
- Ett program som du kör kan självt kontakta andra servrar.
- Det finns ingen Google Analytics i webbversionen. Om du har godkänt den på opendevelop.net skickar din webbläsare även dess två kakor till ide.opendevelop.net; vi använder dem inte där.

För att ta bort allt tar du bort data för ide.opendevelop.net i din webbläsare. Filer i mappar på din dator finns kvar.

## Frågor {#questions}

Öppna ett ärende i [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Ärenden är offentliga, så skriv inte personuppgifter i dem.
