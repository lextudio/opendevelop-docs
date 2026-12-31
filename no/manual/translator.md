# Oversette .resx-filer

Oversetteren redigerer oversettelsene i en app. Den åpner en kulturfil, for eksempel `Text.fr.resx`, som ligger ved siden av filen med de opprinnelige tekstene, `Text.resx`. Velg fanen **Oversetter** i filen. Den redigerer også `.po`-filer fra gettext.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Oversett et program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Hva den viser {#what-it-shows}

Hver rad er én tekst, med originalen, oversettelsen din og en tilstand. En tekst uten oversettelse er **Ikke oversatt**.

Oversetteren kontrollerer også oversettelsene: ødelagte plassholdere, for eksempel en tapt `{0}`, ordene i en ordliste og oversettelser som avviker fra hverandre. Den holder en gjennomgangstilstand, erstatter tekst etter en forhåndsvisning, viser et annet språk ved siden av originalen som referanse og kan oversette de manglende oppføringene med agenten du valgte i [Chat](chat.md). Oversetting sender tekstene til tjenesten til den agenten. Les maskinoversettelser før du leverer dem.

## Hva som ble prøvd {#what-was-tried}

På macOS med Apple silicon, med en testversjon av 6.0.0, gjennom automatiseringen i IDE-en: En fransk fil med én av to tekster oversatt ble regnet som det, den tapte `{0}` ble rapportert, og oversetteren planla oversettelsen av den manglende teksten. Jeg kjørte ikke oversettelsen. Funksjonene for ordliste, gjennomgang, erstatning og referanse ble ikke prøvd, og heller ikke Windows og Linux.
