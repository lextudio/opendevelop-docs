# Översätt .resx-filer

Översättaren redigerar översättningarna för en app. Den öppnar en kulturfil, till exempel `Text.fr.resx`, som ligger bredvid filen med originaltexterna, `Text.resx`. Välj filens flik **Översättare**. Den redigerar även gettext-filer (`.po`).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Translate a program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Vad den visar {#what-it-shows}

Varje rad är en text, med originalet, din översättning och ett tillstånd. En text utan översättning är **Inte översatt**.

Översättaren kontrollerar även översättningarna: trasiga platshållare som ett förlorat `{0}`, orden i en ordlista och översättningar som skiljer sig från varandra. Den håller reda på granskningstillståndet, ersätter text efter en förhandsgranskning, visar ett annat språk bredvid originalet som referens och kan översätta de saknade posterna med den agent som du har valt i [Chatt](chat.md). Översättning skickar texterna till den agentens tjänst. Läs maskinöversättningar innan du levererar dem.

## Vad som har provats {#what-was-tried}

På macOS med Apple silicon, med en testversion av 6.0.0, genom utvecklingsmiljöns automatisering: en fransk fil med en av två texter översatt räknades som sådan, det förlorade `{0}` rapporterades och Översättaren planerade översättningen av den saknade texten. Jag körde inte översättningen. Funktionerna för ordlista, granskning, ersättning och referens har inte provats, och inte heller Windows och Linux.
