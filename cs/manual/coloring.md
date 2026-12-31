# Jak kód získává barvy

Tato stránka vysvětluje, odkud pocházejí barvy v editoru. Jak je změnit, popisuje stránka [Písma, barvy a motivy](appearance.md#colors-of-the-code).

## Dvě vrstvy {#two-layers}

Barvy souboru pocházejí ze dvou vrstev položených na sebe.

**Gramatika.** Každý jazyk, který má barvy, včetně C#, obarvuje gramatika TextMate: stejný druh gramatiky, jaký používá VS Code. Gramatika čte text a klíčovým slovům, řetězcům, komentářům a dalším částem přiřazuje jejich druhy. Vybraný motiv syntaxe převede každý druh na barvu. Editor volí gramatiku podle přípony souboru, takže soubor s neznámou příponou nemá barvy.

**Jazyková služba.** U C# a některých dalších jazyků ví jazyková služba víc než gramatika: ví, který název je třída, struktura, metoda nebo pole. Tyto názvy obarvuje přes barvy gramatiky.

Jazyková služba potřebuje projekt a jeho odkazy. V řešení v Omezeném režimu neběží, takže zůstanou jen barvy gramatiky; viz [Proč se OpenDevelop ptá, zda složce důvěřujete](workspace-trust.md).

## Co mění každé nastavení {#what-each-setting-changes}

| Nastavení | Mění |
|---|---|
| **Textový editor > Motiv syntaxe** | Barvy obou vrstev |
| **Textový editor > Zvýrazňování** | Barvy kolem kódu: pozadí, běžný text, výběr, čísla řádků, značky |
| **Textový editor > Vlastní motivy syntaxe** | Vaše vlastní motivy pro obě vrstvy, vytvořené z kopie nebo importu |

Obě vrstvy berou barvy z motivu syntaxe. Pro název, například třídy nebo parametru, editor použije první barvu, kterou najde: barvu nastavenou pro tento druh názvu ve vlastním motivu, potom barvu motivu pro odpovídající druh kódu a potom pevnou barvu.

## Přicházíte ze SharpDevelopu {#coming-from-sharpdevelop}

SharpDevelop obarvoval kód vlastními definicemi `.xshd`. OpenDevelop je už nepoužívá a soubory `.xshd` nečte. Jazyk bez gramatiky TextMate nemá barvy.
