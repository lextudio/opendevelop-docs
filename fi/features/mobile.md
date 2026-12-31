---
title: 'Tee .NET Android- ja iOS-sovellusten virheenkorjaus ilmaisessa IDE:ssä'
description: Koosta .NET Android- ja iOS-sovelluksia ja tee niille virheenkorjaus emulaattorissa tai iOS-simulaattorissa ilmaisella, avoimen lähdekoodin OpenDevelop IDE:llä.
---

# Android- ja iOS-sovellukset

OpenDevelop koostaa .NET-sovelluksia Androidille ja iOS:lle, käynnistää ne emulaattorissa tai simulaattorissa ja liittää virheenkorjaimen. IDE:n käyttämisestä tabletissa kerrotaan sivulla [Android-tableteissa ja selaimessa](mobile-and-web.md).

![.NET-sovellus Android-emulaattorissa](../../manual/images/android-hello.png)

## Mitä voit tehdä {#what-you-can-do}

- Valitse emulaattori, simulaattori tai liitetty laite ja paina F5.
- Asenna Android-ympäristöjä **Android SDK Manager** -työkalulla ja luo emulaattoreita **Laitehallinta**-työkalulla.
- Pysähdy sovelluksen keskeytyskohtiin.
- Tee virheenkorjaus sovellukselle ja sen palvelimelle yhdessä [useana käynnistysprojektina](../manual/several-projects.md).

## Mitä tarvitset {#what-you-need}

| Sovellus | Järjestelmä | Työkalut |
|---|---|---|
| Android | Kokeiltu järjestelmä on macOS | .NET Android -työkuorma, Android SDK ja JDK 17 |
| iOS | Mac | Xcode ja .NET iOS -työkuorma |

Aloita [Androidin](../manual/android-apps.md) tai [iOS:n](../manual/ios-apps.md) opastuksesta. Kunkin sivun lopussa kerrotaan, mitä kokeiltiin. iOS-laitteille voi tehdä virheenkorjausta USB:n tai Wi-Fin kautta kehitysversiossa, jota testattiin yhdellä iPadilla. Muita oikeita laitteita on toistaiseksi testattu vain vähän.
