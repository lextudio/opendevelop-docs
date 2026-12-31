# GitHub

OpenDevelop kan visa dina lagringsplatser på GitHub och klona och öppna en av dem. Den här sidan handlar om datorversionen. [Webbversionen](web.md#git) loggar in på ett annat sätt.

Du behöver inget konto på GitHub för att använda OpenDevelop, och det ber dig aldrig att logga in av sig självt.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Arbeta med GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Vad en inloggning ger {#what-a-sign-in-adds}

| För att göra detta | Utan inloggning | Inloggad |
|---|---|---|
| Skapa, redigera, bygga och felsöka projekt | Ja | Ja |
| Klona publika lagringsplatser | Ja | Ja |
| Se och söka bland dina lagringsplatser | Nej | Ja |
| Klona privata lagringsplatser | Om Git kan logga in | Ja |
| Pusha ändringar till GitHub | Om Git kan logga in | Om Git kan logga in |

Inloggningen är till för listan och för kloning. När du senare gör pull eller push använder `git` sin egen inloggning, som i en terminal.

## Klona och öppna en lagringsplats {#clone-and-open-a-repository}

Du behöver `git` på din dator.

1. Välj **Arkiv > Öppna GitHub-lagringsplats**, eller knappen på startsidan.
2. Markera en av dina lagringsplatser. **Sök lagringsplatser** och listan över ägare gör listan kortare. För en annan lagringsplats anger du `owner/name` eller dess adress på github.com i **Lagringsplats**.
3. Välj en annan **Gren** eller **Mapp** om du vill.
4. Välj **Klona**.

**Avbryt** stoppar en pågående kloning och tar bort dess nya mapp.

OpenDevelop hämtar även undermodulerna. Sedan öppnar det lösningen, eller annars ett projekt eller `README.md`. Om lagringsplatsen redan finns i mappen är knappen **Öppna**.

En mapp som är ny för OpenDevelop kan först fråga efter ditt [förtroende](workspace-trust.md).

## Logga in {#sign-in}

1. Välj **Logga in** längst till höger på menyraden. En tabell visar vad inloggningen ger.
2. Välj **Logga in** där. OpenDevelop visar en kod.
3. Välj **Kopiera koden och öppna GitHub**. Din webbläsare öppnas.
4. Ange koden på GitHub och tillåt appen **OpenDevelop Desktop**. Den får bara läsa dina lagringsplatser. Webbversionen använder en annan app.

Din bild och ditt namn ersätter sedan **Logga in**. Ange bara en kod som OpenDevelop visar dig, aldrig en som någon skickar till dig.

OpenDevelop får aldrig ditt lösenord. Det förvarar inloggningen i systemets lager för hemligheter, så du förblir inloggad efter en omstart:

| System | Lager |
|---|---|
| Windows | Autentiseringshanteraren |
| macOS | Nyckelringen |
| Linux | Skrivbordsmiljöns nyckelring, genom programmet `secret-tool`. Utan det programmet upphör inloggningen när OpenDevelop avslutas |

## Om en privat lagringsplats saknas {#if-a-private-repository-is-missing}

OpenDevelop ser bara de privata lagringsplatser som du har gett appen åtkomst till:

1. Klicka på ditt namn på menyraden och välj **Hantera åtkomst till lagringsplatser**.
2. På GitHub väljer du kontot eller organisationen och sedan lagringsplatserna. En organisation kan behöva godkänna detta.
3. Gå tillbaka till **Öppna GitHub-lagringsplats** och välj **Uppdatera**.

## Logga ut {#sign-out}

Klicka på ditt namn och välj **Logga ut**. Det tar bort inloggningen från din dator. För att även återta behörigheten tar du bort **OpenDevelop Desktop** i [dina inställningar på GitHub](https://github.com/settings/apps/authorizations).

Den här sidan är skriven utifrån källkoden. Ingen har ännu loggat in med ett riktigt konto i datorversionen, och jag har inte heller provat de andra stegen.
