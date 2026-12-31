---
title: 'Editory vlastností pro WPF a Windows Forms ve Windows, macOS a Linuxu'
description: Nastavujte v bezplatném IDE OpenDevelop písma, barvy, přechody, velikosti a okraje bez ručního psaní hodnot, pro okna WPF i formuláře Windows Forms.
---

# Editory vlastností pro WPF a Windows Forms

Panel **Vlastnosti** v OpenDevelopu zobrazuje, co můžete změnit na prvku, který jste v návrhu vybrali. Od verze 6.0.0 tam mají písma, barvy a rozložení vlastní editory. Vypadají stejně pro okno WPF i pro formulář Windows Forms.

## Co můžete dělat {#what-you-can-do}

- **Písmo:** zvolte rodinu, velikost a styly [na jednom místě](../manual/designers.md#font-area).
- **Barva:** vyberte barvu nebo zadejte její čísla [pod vlastností](../manual/designers.md#brush-area). Návrh ji hned zobrazí.
- **Přechod:** dejte prvku WPF štětec s několika barvami a posouvejte je na pruhu.
- **Velikost a poloha:** zadejte obě čísla [na jednom řádku](../manual/designers.md#layout-area). WPF má místo polohy tlačítka pro zarovnání.
- **Margin a padding:** pro každou stranu použijte jedno pole, nebo do jednoho pole zadejte `8,4` a nastavte všechny čtyři.
- **Události:** napište vedle události název obslužné rutiny a návrhář [zapíše metodu](../manual/designers.md#event-names).

Jedno **Zpět** vrátí jednu změnu.

## Co se stane s vaším kódem {#what-becomes-of-your-code}

Panel nemá žádný vlastní formát. Změna v okně WPF je atribut nebo element v XAML. Změna ve formuláři je řádek v `InitializeComponent`, například tento pro barvu s názvem:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Dobré vědět {#good-to-know}

- Windows Forms v tomto editoru nemá přechody ani obrázky, protože jeho barvy jsou prosté barvy.
- U WPF a Windows Forms od Microsoftu funguje návrhové zobrazení jen ve Windows. V macOS a Linuxu projekt potřebuje [OpenAvalon](../ui-framework/migrating.md).
- Tyto editory jsem vyzkoušel v macOS s čipem Apple s testovací verzí 6.0.0. Příručka uvádí, [co bylo vyzkoušeno a co ne](../manual/designers.md#brush-area).

Viz také [návrhář WPF](wpf-designer.md) a [návrhář Windows Forms](windows-forms-designer.md). Další krok: [nainstalujte OpenDevelop](../manual/installation.md).
