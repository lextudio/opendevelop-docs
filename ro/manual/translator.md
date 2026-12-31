# Traducerea fișierelor .resx

Traducătorul editează traducerile unei aplicații. Deschide un fișier de cultură, cum ar fi `Text.fr.resx`, aflat lângă fișierul cu textele originale, `Text.resx`. Alegeți fila **Traducător** a fișierului. Editează și fișierele gettext `.po`.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Traduceți un program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Ce arată {#what-it-shows}

Fiecare rând este un text, cu originalul, traducerea dumneavoastră și o stare. Un text fără traducere este **Netradus**.

Traducătorul verifică și traducerile: substituenți stricați, cum ar fi un `{0}` pierdut, cuvintele unui glosar și traducerile care diferă între ele. Păstrează o stare de revizuire, înlocuiește text după o previzualizare, arată altă limbă lângă original ca referință și poate traduce intrările lipsă cu agentul ales în [Chat](chat.md). Traducerea trimite textele la serviciul acelui agent. Citiți traducerile automate înainte de a le livra.

## Ce s-a încercat {#what-was-tried}

Pe macOS cu Apple silicon, cu o versiune de test 6.0.0, prin automatizarea IDE-ului: un fișier francez cu unul din două texte traduse a fost numărat ca atare, `{0}` pierdut a fost raportat, iar Traducătorul a planificat traducerea textului lipsă. Nu am rulat traducerea. Funcțiile de glosar, revizuire, înlocuire și referință nu au fost încercate, și nici Windows și Linux.
