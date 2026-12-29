# Translate .resx files

The Translator edits the translations of an app. It opens a culture file, such as `Text.fr.resx`, that is next to the
file with the original texts, `Text.resx`. Choose the **Translator** tab of the file. It also edits gettext `.po` files.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Translate a program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## What it shows {#what-it-shows}

Each row is one text, with the original, your translation and a state. A text without a translation is **Untranslated**.

The Translator also checks the translations: broken placeholders such as a lost `{0}`, the words of a
glossary, and translations that differ from each other. It keeps a review state, replaces text after a preview, shows
another language beside the original for reference, and can translate the missing entries with the agent that you picked
in [Chat](chat.md). Translating sends the texts to that agent's service. Read machine translations before you ship them.

## What was tried {#what-was-tried}

On macOS with Apple silicon, with a test version of 6.0.0, through the IDE's automation: a French file with one of two texts translated
was counted as such, the lost `{0}` was reported, and the Translator planned the translation of the missing text. I did not
run the translation. The glossary, review, replace and reference functions were not tried, and neither were Windows and
Linux.
