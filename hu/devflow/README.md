# DevFlow

A DevFlow segítségével egy program vagy parancsfájl megnézhet és működtethet egy futó asztali alkalmazást: beolvashatja a vezérlőinek fáját, képernyőképet készíthet, kattinthat, gépelhet, és meghívhatja azokat a függvényeket, amelyeket az alkalmazás erre a célra kínál. Az OpenDevelop ezt használja önmaga tesztelésére, és ugyanezt megteheti az Ön saját alkalmazásával is.

## Hogyan működik {#how-it-works}

A DevFlow-**ügynököt** tartalmazó alkalmazás egy kis webkiszolgálót indít a helyi számítógépen. A kiszolgáló JSON formátumban válaszol a HTTP-kérésekre. Bármi, ami HTTP-kérést tud küldeni, használhatja: egy parancsfájl, egy teszt vagy egy MI-alapú kódolási segéd. A kiszolgáló a `localhost` címen figyel; nem arra szánták, hogy más számítógépekről elérhető legyen.

A részei:

| Rész | Mit tesz |
|---|---|
| Ügynök | NuGet-csomag, amelyet az alkalmazásához ad. Ez futtatja a webkiszolgálót, és ismeri az Ön felhasználóifelület-keretrendszerét. |
| HTTP API | Azok a kérések, amelyekre az ügynök válaszol. Lásd: [A HTTP API](http-api.md). |
| Egyéni műveletek | A saját kódjában lévő függvények, amelyeket megjelöl, hogy a hívó név szerint meghívhassa őket. |
| Illesztő | .NET-ügyfélkódtár a HTTP API-hoz. |
| Parancssori eszközök | Egy `devflow` parancs, amely becsomagolja az API-t. Minden felhasználóifelület-keretrendszernek saját eszköze van. |
| Vizsgáló és közvetítő | Egy futó alkalmazás böngészőben megjelenített nézete, és egy háttérszolgáltatás, amely megkeresi a számítógépen lévő ügynököket. |

A lapok minden kérésnél jelzik, hogy lefuttatták-e hozzájuk. A parancssori eszközöket, a vizsgálót és a közvetítőt egyáltalán nem próbáltuk ki.

## Az ügynökök {#the-agents}

Minden felhasználóifelület-keretrendszerhez egy ügynökcsomag tartozik. A forrásuk a [ui-labs tárházban](https://github.com/lextudio/ui-labs) található.

| Csomag | Mihez |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform és WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Mindegyik ugyanazokra a kérésekre válaszol, így az egyikkel működő parancsfájl a többivel is működik.

## Merre tovább {#where-to-go-next}

- [A DevFlow hozzáadása az alkalmazásához](add-to-your-app.md): a csomag, három sor kód és az első kérés.
- [A HTTP API](http-api.md): minden kérés, valamint a bérlet, amelyre a hívónak szüksége van, mielőtt bármit módosítana.
- [Az OpenDevelop automatizálása](opendevelop.md): indítsa el az IDE-t parancsfájlhoz, és használja az általa kínált műveleteket.
