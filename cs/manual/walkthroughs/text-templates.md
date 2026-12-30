<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Generujte kód pomocí šablony

Nechte šablonu T4 napsat kód, který by bylo únavné psát ručně.

Toto je průvodce **Generujte kód pomocí šablony** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Vytvořte program {#create}

Vyberte Soubor > Nový > Řešení. V okně vyberte „Konzolová aplikace“ (Console App), zadejte název a vytvořte řešení.

## 2. Napište šablonu {#template}

V panelu „Projekty“ klikněte pravým tlačítkem na projekt a vyberte Přidat > Nová položka. Vyberte „Text Template (.tt)“, pojmenujte ji Planets.tt a nahraďte text souboru těmito řádky:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

Text mezi \<# a #> je kód C#, který se spustí. Všechno ostatní přejde do výsledku.

Uložte soubor a potom tento krok označte jako hotový.

## 3. Spusťte šablonu {#process}

Příkaz spustí všechny šablony řešení a vedle Planets.tt zapíše Planets.cs. Totéž udělá uložení šablony.

Tlačítko v IDE: **Zpracovat šablony T4**

## 4. Použijte vygenerovaný kód {#use}

Nahraďte text souboru Program.cs tímto řádkem a stiskněte F5. Program vypíše Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Přidejte do šablony planetu a uložte ji, a třída ji bude mít také. Soubor Planets.cs nikdy neměňte ručně.

## Další informace {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
