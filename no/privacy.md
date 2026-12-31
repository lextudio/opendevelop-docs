# Personvern

Denne siden handler om nettstedet [opendevelop.net](https://opendevelop.net), som drives av LeXtudio Inc. Den handler ikke om programmet OpenDevelop som du installerer. Sist endret 26. desember 2026.

## Google Analytics, bare hvis du godtar {#google-analytics-only-if-you-accept}

Vi vil gjerne vite hvilke sider som leses, slik at vi kan forbedre dem. Nettstedet bruker Google Analytics til det, gjennom Google Tag Manager, men først etter at du har valgt **Accept**. Før det, og hvis du velger **Reject**, kontakter ikke nettleseren din Google for dette nettstedet, og nettstedet setter ingen informasjonskapsler.

Hvis du godtar:

- Google mottar sidene du åpner, hvor langt du ruller, og lenkene og nedlastingene du velger, sammen med typen nettleser og enhet, din omtrentlige posisjon og IP-adressen din.
- Nettleseren din lagrer informasjonskapslene `_ga` og `_ga_4NTTFFSEWG` i opptil to år. De knytter sammen besøk fra den samme nettleseren.
- Google kan behandle dataene i USA og andre land. Se [hvordan Google bruker disse dataene](https://policies.google.com/technologies/partner-sites).

Vi ser statistikk, ikke navnet ditt.

## Endre valget ditt {#change-your-choice}

Du kan endre valget ditt når som helst: <CookieSettings />. Hvis du velger **Reject** etter at du har godtatt, stopper nettstedet Google Analytics og sletter informasjonskapslene.

Nettleseren din husker valget i sitt lokale lager. Det sendes ikke til oss. Hvis du sletter dataene for dette nettstedet i nettleseren, spør nettstedet igjen.

## Cloudflare {#cloudflare}

Cloudflare leverer dette nettstedet. Som enhver webserver mottar den IP-adressen din og adressen til siden du ber om. Se [personvernerklæringen til Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop i nettleseren {#opendevelop-in-the-browser}

Nettversjonen kjører i nettleseren din på [ide.opendevelop.net](https://ide.opendevelop.net/). IDE-en arbeider i nettleseren din og sender ikke koden din til oss. Bare når du bruker Git med GitHub, går det du kloner og pusher, gjennom serveren vår. Denne delen handler bare om den adressen. Hvis du bruker nettversjonen på [noen andres server](manual/web-server.md), spør du dem som driver den.

- Filene dine, innstillingene dine og pakkene du gjenoppretter, blir i denne nettleseren, i lageret den holder for den adressen. Hvis du åpner en mappe på datamaskinen din, leser og endrer OpenDevelop filene i den, etter at nettleseren har spurt deg.
- Mens et dokument har endringer du ikke har lagret, beholder nettleseren en kopi av teksten i det samme lageret, med navnene på den åpne løsningen og de åpne filene og markørens plassering. Kopien forsvinner når du lagrer eller lukker dokumentet. Tekst som ikke kunne hentes tilbake etter et krasj, blir liggende til du sletter den.
- Cloudflare leverer siden, slik den gjør for dette nettstedet.
- Når du kloner, puller eller pusher, sender nettleseren din Gits forespørsler til ide.opendevelop.net, og et lite program der, som kjører hos Cloudflare, sender dem videre til GitHub. GitHub svarer ikke sider fra andre nettsteder direkte. Navnene på repositoriene, innholdet i dem og påloggingen din går gjennom det programmet. Selve programmet har ingen kode som lagrer eller logger dem. Det kjører imidlertid hos Cloudflare, som kan føre logger over forespørslene, med IP-adressen din og navnene på repositoriene: se [personvernerklæringen til Cloudflare](https://www.cloudflare.com/privacypolicy/). Du kan lese [koden](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Du logger på på GitHubs egen side, med GitHub App **OpenDevelop Web**, så vi får aldri passordet ditt. GitHub gir siden en nøkkel for høyst åtte timer. Den finnes bare i minnet til siden og er borte når du lukker den eller laster den inn på nytt. I innstillingene dine hos GitHub kan du trekke tillatelsen tilbake når som helst. Se [personvernerklæringen til GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Etter at du har logget på, henter nettleseren din navnet ditt, bildet ditt og listen over repositoriene dine direkte fra GitHub.
- Uten Git trenger du ingen pålogging, og ingenting av dette skjer.
- Når du gjenoppretter eller søker etter pakker, kontakter nettleseren din nuget.org og eventuelle andre pakkekilder du har lagt til. De mottar IP-adressen din og navnene på pakkene. Se [personvernerklæringen til Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) for nuget.org.
- Et program du kjører, kan selv kontakte andre servere.
- Det finnes ikke noe Google Analytics i nettversjonen. Hvis du godtok det på opendevelop.net, sender nettleseren din også de to informasjonskapslene til ide.opendevelop.net; vi bruker dem ikke der.

For å slette alt sletter du dataene for ide.opendevelop.net i nettleseren. Filer i mapper på datamaskinen din blir liggende.

## Spørsmål {#questions}

Opprett en sak i [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Saker er offentlige, så ikke skriv personopplysninger i dem.
