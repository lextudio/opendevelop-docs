# Bokmerker

Et bokmerke markerer en linje du vil tilbake til. Panelet **Bokmerker** lister opp alle, og knappene der hopper fra det ene til det neste.

Disse trinnene ble prøvd på macOS i OpenDevelop 5.9.8 med TipCalculator-eksemplet fra [Ditt første OpenAvalon-program](../ui-framework/first-program.md). Der teksten sier 6.0, prøvde jeg det på nytt i en testversjon av 6.0.0.

## Sette et bokmerke {#set-a-bookmark}

Sett markøren på en linje og trykk på Ctrl+K, Ctrl+K, eller velg **Søk > Sett/fjern bokmerke**. Et bokmerkeikon vises i margen til venstre for linjenummeret. Trykk på de to tastene igjen på samme linje for å fjerne det.

![To bokmerker i Tip.cs og panelet Bokmerker](../../manual/images/bookmarks.png)

I testen ble det satt bokmerker på linje 10 og 21 i `Tip.cs` med Ctrl+M, tasten i 6.0.0. Ikonet vistes på linje 10, og panelet **Bokmerker** listet opp `Tip.cs @line 10` og `Tip.cs @line 21`.

## Panelet Bokmerker {#the-bookmarks-pad}

Panelet åpnes fra elementet **Verktøy** på Vindu-menyen. Verktøylinjen i det har fem knapper, fra venstre til høyre:

| Knapp | Hva den gjør |
|---|---|
| Sett eller fjern bokmerke på denne linjen | Det samme som Ctrl+K, Ctrl+K. |
| Gå til forrige bokmerke | Flytter markøren til forrige bokmerke. |
| Gå til neste bokmerke | Flytter markøren til neste bokmerke. |
| Slett bokmerke | Fjerner det merkede bokmerket. |
| Slett alle bokmerker i alle dokumenter | Fjerner alle bokmerker, i alle åpne filer. |

Med markøren på linje 1 flyttet **Gå til neste bokmerke** den til linje 10 og deretter til linje 21, og **Gå til forrige bokmerke** flyttet den tilbake til linje 10. Statuslinjen viste linjen. **Slett bokmerke** fjernet det merkede bokmerket og beholdt det andre. **Slett alle bokmerker i alle dokumenter** tømte listen. Tasten på en linje som allerede har et bokmerke, fjernet det.

Da jeg la til tre linjer øverst i filen i 6.0, flyttet ikonet i margen seg ned sammen med linjen sin. Panelet **Bokmerker** fulgte med: Bokmerker som sto på linje 12 og 21, ble listet som `@line 15` og `@line 24` etter redigeringen. I 5.9.8 beholdt panelet de gamle linjenumrene. I testen listet panelet den senere linjen først, `@line 21` før `@line 12`, og `@line 24` før `@line 15`. Dobbeltklikk på en oppføring i panelet ble ikke prøvd etter en slik redigering.

**Søk**-menyen har de samme kommandoene: **Sett/fjern bokmerke**, **Forrige bokmerke**, **Neste bokmerke** og **Fjern alle bokmerker**. Med standard tastoppsett i 6.0.1 er forrige bokmerke Ctrl+K, Ctrl+P og neste Ctrl+K, Ctrl+N. Jeg har ikke prøvd disse to tastene.
