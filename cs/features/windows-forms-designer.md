---
title: 'Návrhář Windows Forms pro Windows, macOS a Linux'
description: Bezplatný open-source vizuální návrhář Windows Forms, který běží i v macOS a Linuxu. Přetahujte ovládací prvky na formulář a mějte kód v souboru Designer.cs.
---

# Návrhář Windows Forms pro Windows, macOS a Linux

OpenDevelop má vizuální návrhář pro Windows Forms. Čte a zapisuje soubor `.Designer.cs` formuláře, takže žádný vlastní formát nemá.

![Formulář v návrháři s vybraným novým tlačítkem a jeho vlastnostmi](../../manual/images/designer-properties.png)

## Co můžete dělat {#what-you-can-do}

- Přetahujte ovládací prvky z panelu **Panel nástrojů** na formulář.
- Měňte je v panelu **Vlastnosti**; každá změna se stane řádkem kódu v `InitializeComponent`.
- Přidávejte obslužné rutiny událostí ze seznamu událostí.
- Nastavte písmo, jeho velikost a styly na jednom místě.
- Vyberte obrázek z prostředků projektu. Formulář ho zobrazí bez sestavení.
- Přesouvejte a vkládejte ovládací prvky mezi kontejnery a formuláři.
- Nastavte text, který ovládacímu prvku dává `ToolTip` nebo `ErrorProvider`.

Postup popisuje v příručce stránka [Vizuální návrháři](../manual/designers.md#windows-forms) a uvádí, co bylo vyzkoušeno v kterém systému.

## V macOS a Linuxu {#on-macos-and-linux}

Windows Forms od Microsoftu běží jen ve Windows. V macOS a Linuxu potřebuje návrhář projekt, který používá OpenAvalon, open-source framework, který tam Windows Forms spouští. U mnoha programů jde o jeden řádek v souboru projektu. Viz [Migrace programu Windows Forms](../ui-framework/migrating.md#windows-forms), kde je také uvedeno, co vyžaduje více práce.

![Formulář ukázkového programu v návrhovém zobrazení v macOS](../../ui-framework/images/winforms-after.png)

## Dobré vědět {#good-to-know}

Změna se dotkne jen vlastních příkazů, v pořadí, v jakém je zapisuje Visual Studio. Než ji vyzkoušíte na stávajícím formuláři, vytvořte commit své práce.

Další krok: [nainstalujte OpenDevelop](../manual/installation.md).
