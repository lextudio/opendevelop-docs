---
title: 'Návrhář WPF pro Windows, macOS a Linux'
description: Bezplatný open-source vizuální návrhář WPF, který běží i v macOS a Linuxu. Přetahujte ovládací prvky, nastavujte vlastnosti a události a zachovejte čistý XAML.
---

# Návrhář WPF pro Windows, macOS a Linux

OpenDevelop má vizuální návrhář pro okna WPF. Obrázek a XAML jsou vedle sebe a změna v návrháři je změnou v souboru XAML.

![Okno WPF v návrháři vedle panelu Panel nástrojů](../../manual/images/designer-tools.png)

## Co můžete dělat {#what-you-can-do}

- Přetahujte ovládací prvky z panelu **Panel nástrojů** na okno.
- Pište XAML a sledujte, jak se návrh [mění už během psaní](../manual/designers.md#live-design).
- Vyberte prvek na obrázku nebo v panelu **Osnova** a změňte ho v panelu **Vlastnosti**.
- Přidejte obslužnou rutinu události: návrhář zapíše atribut do XAML a prázdnou metodu do kódu. To funguje v C#, Visual Basic a F#.
- Uvidíte změnu v běžícím programu pomocí XAML Hot Reload.

Postup popisuje v příručce stránka [Vizuální návrháři](../manual/designers.md).

## Které projekty kde fungují {#which-projects-work-where}

| Váš projekt používá | Windows | macOS a Linux |
|---|---|---|
| Microsoft WPF | Vykresluje ho sám Microsoft WPF | Nevykresluje se: Microsoft WPF běží jen ve Windows |
| [OpenAvalon](../ui-framework/README.md) | Ano | Ano |

OpenAvalon je open-source framework, který spouští programy WPF ve všech třech systémech. U mnoha programů se mění první řádek souboru projektu a soubory XAML a C# zůstávají stejné. [Migrace programu WPF](../ui-framework/migrating.md) to ukazuje na ukázce a uvádí, co vyžaduje více práce.

![Totéž okno v návrhovém zobrazení v macOS po změně](../../ui-framework/images/wpf-after.png)

## Otázky {#questions}

### Je návrhář zdarma? {#is-the-designer-free}

Ano. OpenDevelop má licenci MIT, i pro komerční práci.

### Mohu navrhovat okno WPF na Macu? {#can-i-design-a-wpf-window-on-a-mac}

Ano, pokud projekt používá OpenAvalon. [Váš první program s OpenAvalon](../ui-framework/first-program.md) začíná od nuly.

Další krok: [nainstalujte OpenDevelop](../manual/installation.md).
