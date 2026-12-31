# Traduire des fichiers .resx

Le Traducteur modifie les traductions d'une application. Il ouvre un fichier de culture, comme `Text.fr.resx`, placé à côté du fichier des textes originaux, `Text.resx`. Choisissez l'onglet **Traducteur** du fichier. Il modifie aussi les fichiers gettext `.po`.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Traduire un programme](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Ce qu'il montre {#what-it-shows}

Chaque ligne est un texte, avec l'original, votre traduction et un état. Un texte sans traduction est **Non traduit**.

Le Traducteur vérifie aussi les traductions : les espaces réservés cassés, comme un `{0}` perdu, les mots d'un glossaire et les traductions qui diffèrent entre elles. Il conserve un état de relecture, remplace du texte après un aperçu, montre une autre langue à côté de l'original pour référence, et peut traduire les entrées manquantes avec l'agent que vous avez choisi dans [Chat](chat.md). La traduction envoie les textes au service de cet agent. Lisez les traductions automatiques avant de les diffuser.

## Ce qui a été essayé {#what-was-tried}

Sous macOS avec une puce Apple, avec une version de test de 6.0.0, au moyen de l'automatisation de l'IDE : un fichier français avec un texte traduit sur deux a été compté comme tel, le `{0}` perdu a été signalé, et le Traducteur a planifié la traduction du texte manquant. Je n'ai pas exécuté la traduction. Les fonctions de glossaire, de relecture, de remplacement et de référence n'ont pas été essayées, pas plus que Windows et Linux.
