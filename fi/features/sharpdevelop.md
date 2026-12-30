---
title: 'SharpDevelop nykyiselle .NETille: mikä muuttui OpenDevelopissa'
description: OpenDevelop jatkaa SharpDevelopia nykyisellä .NETillä Windowsissa, macOS:ssä ja Ubuntussa. Katso, mikä säilyi, mikä korvattiin ja mitä on hyvä tietää ennen vaihtoa.
---

# Siirtyminen SharpDevelopista

OpenDevelop on SharpDevelopin haarauma, joka tehtiin heinäkuussa 2026 koodin koko historian kanssa. Itse SharpDevelopia ei enää kehitetä. Versionumerot jatkuvat: OpenDevelopin ensimmäinen julkaisu oli 5.2, SharpDevelop 5.1:n jälkeen.

## Mikä säilyi {#what-stayed}

Työympäristö paneeleineen, AvalonEdit-editori, WPF- ja Windows Forms -suunnittelijat sekä ohjelma, joka laajenee apuohjelmilla. Se on edelleen ilmainen ja avointa lähdekoodia.

## Mikä muuttui {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Järjestelmät | Windows | Windows, macOS ja Ubuntu; [muita Linux-jakeluita](../manual/installation.md#supported-systems) tuetaan parhaan kyvyn mukaan |
| Projektisi | .NET Framework | SDK-tyyliset projektit nykyiselle .NETille |
| C# ja Visual Basic | NRefactory | Roslyn |
| Virheenkorjain | Oma, .NET Frameworkille | SharpDbg, .NETille |
| Suunnittelijat | IDE:n sisällä | Omissa prosesseissaan, joten vika ei pysäytä IDE:tä |
| Apuohjelmien ohjelmointirajapinta | AddIn-puu | [OpenDevelop.Extensibility](../../extensibility/README.md); AddIn-puu on vanhentunut |

## Ennen kuin vaihdat {#before-you-switch}

- Siirrä SharpDevelopin projekti ensin SDK-tyyliin ja nykyiselle .NETille. OpenDevelop tukee vain [SDK-tyylisiä projekteja](../manual/projects.md#sdk-style), eikä se tee virheenkorjausta .NET Framework -ohjelmille.
- SharpDevelopin apuohjelma vaatii muutoksia. Katso [Siirtyminen AddIn-puun rajapinnasta](../../extensibility/from-addin-tree.md).

Sivu [Historia](../../history/README.md) kertoo koko tarinan. Seuraavaksi: [asenna OpenDevelop](../manual/installation.md).
