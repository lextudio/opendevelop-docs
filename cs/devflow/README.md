# DevFlow

DevFlow umožňuje programu nebo skriptu prohlížet běžící desktopovou aplikaci a ovládat ji: číst strom jejích ovládacích prvků, pořídit snímek obrazovky, klikat, psát a volat funkce, které aplikace pro tento účel nabízí. OpenDevelop ho používá k testování sebe sama a totéž může udělat i pro vaši aplikaci.

## Jak to funguje {#how-it-works}

Aplikace, která obsahuje **agenta** DevFlow, spustí na místním počítači malý webový server. Server odpovídá na požadavky HTTP ve formátu JSON. Může ho pak používat cokoli, co umí posílat požadavky HTTP: skript shellu, test nebo programovací asistent s umělou inteligencí. Server naslouchá na `localhost`; není určen k tomu, aby byl dostupný z jiných počítačů.

Jeho části jsou:

| Část | Co dělá |
|---|---|
| Agent | Balíček NuGet, který přidáte do své aplikace. Hostuje webový server a zná váš framework uživatelského rozhraní. |
| Rozhraní HTTP API | Požadavky, na které agent odpovídá. Viz [Rozhraní HTTP API](http-api.md). |
| Vlastní akce | Funkce ve vašem kódu, které označíte, aby je volající mohl spustit podle názvu. |
| Ovladač | Klientská knihovna .NET pro rozhraní HTTP API. |
| Nástroje příkazového řádku | Příkaz `devflow`, který obaluje rozhraní API. Každý framework uživatelského rozhraní má vlastní nástroj. |
| Inspektor a zprostředkovatel | Zobrazení běžící aplikace v prohlížeči a služba na pozadí, která na počítači vyhledává agenty. |

Stránky u každého požadavku uvádějí, zda pro ně byl spuštěn. Nástroje příkazového řádku, inspektor a zprostředkovatel nebyly vyzkoušeny vůbec.

## Agenti {#the-agents}

Pro každý framework uživatelského rozhraní existuje jeden balíček agenta. Zdrojové kódy jsou v [repozitáři ui-labs](https://github.com/lextudio/ui-labs).

| Balíček | Pro |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform a WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Všichni odpovídají na stejné požadavky, takže skript, který funguje s jedním, funguje i s ostatními.

## Kam dál {#where-to-go-next}

- [Přidání DevFlow do aplikace](add-to-your-app.md): balíček, tři řádky kódu a první požadavek.
- [Rozhraní HTTP API](http-api.md): všechny požadavky a rezervace, kterou volající potřebuje, než něco změní.
- [Automatizace OpenDevelopu](opendevelop.md): spusťte IDE pro skript a používejte akce, které nabízí.
