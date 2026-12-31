# Proč se OpenDevelop ptá, zda důvěřujete složce

Když otevřete řešení ze složky, kterou OpenDevelop ještě nezná, zeptá se, zda této složce důvěřujete. Tato stránka vysvětluje proč. Jak odpovědět, popisuje stránka [Váš první projekt](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Otevřete projekt, který už máte](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Otevření projektu může spustit jeho kód {#opening-a-project-can-run-its-code}

Řešení je víc než text. Několik věcí, které s ním IDE dělá, spouští kód dodaný s řešením:

| Činnost | Spouští kód ze složky, protože |
|---|---|
| Obnovení a sestavení | MSBuild spouští cíle a úlohy, které jmenují soubory projektu |
| Analýza kódu | Analyzátory Roslyn a generátory zdrojového kódu se načítají do IDE |
| Spuštění, ladění a testování | Spouští se program a jeho testy |
| Návrháři | Návrhové zobrazení načte sestavení projektu a spustí konstruktory jeho ovládacích prvků |
| Jazykové služby | Doplňování a chyby potřebují odkazy, což spouští jazykové hostitele |
| Terminál | Ve složce se spustí shell |

Složka z neznámého zdroje tak může na vašem počítači udělat cokoli, jakmile se některá z těchto činností spustí.

## Omezený režim {#restricted-mode}

Pokud složce nedůvěřujete, OpenDevelop otevře řešení v Omezeném režimu. Nic z výše uvedeného se nespustí: soubory můžete číst a upravovat jen s obarvením podle gramatiky a nic se nesestaví ani nespustí. Terminál to uvede na stavovém řádku. **Obnovit balíčky** a **Spustit bez ladění** důvěru kontrolují také.

Rozhodnutí o důvěře platí pro složku a vše pod ní. OpenDevelop vám nedovolí důvěřovat celé jednotce ani vaší uživatelské složce, protože by to pokrylo příliš mnoho.
