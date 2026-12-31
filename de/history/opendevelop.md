# OpenDevelop, seit 2026

## Der Neustart {#the-restart}

LeXtudio hat SharpDevelop am 3. Juli 2026 geforkt. Der erste Commit, von Lex Li am selben Tag, stellte die ersten Projekte auf .NET 11 um und begann, Windows Forms zu entfernen. Der Fork behält die gesamte Git-Historie, sodass die Arbeit des SharpDevelop-Teams darin noch sichtbar ist.

Auch die Versionsnummern werden fortgeführt: Das erste Release von OpenDevelop war 5.2, nach SharpDevelop 5.1.

OpenDevelop setzt SharpDevelop fort, nicht MonoDevelop. Die MonoDevelop-Linie läuft getrennt in dotdevelop weiter; siehe [MonoDevelop, eine eigene Linie](sharpdevelop.md#monodevelop-a-separate-line).

Die Schwierigkeiten, diese Linie am Leben zu erhalten, begannen schon vor dem Neustart 2026. Microsoft beendete im Januar 2020 die Entwicklung seines öffentlichen MonoDevelop-Repositorys, und die Community führte es als dotdevelop weiter. Später, 2023, kündigte Microsoft die Einstellung von Visual Studio für Mac an; der Support endete 2024 ([Ankündigung von Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Das waren getrennte Ereignisse, doch sie ließen Entwicklern, die auf diese Werkzeugfamilie angewiesen waren, immer weniger Wege nach vorn. Lex Li arbeitete an dotdevelop, bevor er zur Codebasis von SharpDevelop zurückkehrte. Dessen [GTK-Modernisierung][gtk3] blieb unvollendet, und die Abhängigkeit von Mono erschwerte auch die Aktualisierung von MSBuild. Eine weitere Einschränkung war der Debugger: Microsoft beschränkte die Lizenz von vsdbg auf bestimmte Produkte, daher band er 2019 Samsungs Open-Source-Debugger netcoredbg an MonoDevelop an ([sein Bericht](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [Erläuterung zur Lizenz](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop und Project Roma {#unodevelop-and-project-roma}

Zwei frühere Experimente von LeXtudio nutzten [Uno Platform](https://platform.uno) anstelle von WPF. Als sie begannen, gab es kein quelloffenes WPF für macOS und Linux:

- [Project Roma][roma] war ein Assemblybrowser und Decompiler auf Basis von ILSpy und Uno Platform für Windows und macOS. Er wurde am 13. August 2026 archiviert und ist als durch OpenDevelop abgelöst gekennzeichnet. Sein Symbol ist heute das Symbol von [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] war eine im Juli 2026 begonnene Portierung von SharpDevelop auf Uno Platform. Sie verwendete auch MIT-lizenzierten Code aus MonoDevelop (T4 und die NuGet-Erweiterungen) und aus XAML Studio. Sie wurde am 30. August 2026 archiviert.

Wiesław Šoltés kündigte LibreWPF am 4. Juli 2026 an ([Ankündigung][librewpf-announce]). Damit konnte die WPF-Benutzeroberfläche von SharpDevelop bleiben, also stellte OpenDevelop SharpDevelop auf LibreWPF um, und einige Wochen lang liefen die beiden Projekte nebeneinander. Das [Synchronisierungsprotokoll][unosync] von UnoDevelop enthält die Regel „Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop“. So kamen die Dienste, die Unit-Tests mit Microsoft.Testing.Platform finden und ausführen, in OpenDevelop, und andere Dienste ohne Benutzeroberfläche wurden auf dieselbe Weise geteilt. Diese Arbeit blieb in OpenDevelop, als UnoDevelop endete.

## Plattformübergreifend werden {#becoming-cross-platform}

SharpDevelop war ein Windows-Programm, weil WPF nur dort läuft. OpenDevelop läuft unter macOS und Linux mit [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) und [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), die WPF und Windows Forms auf diese Systeme bringen; siehe [UI-Framework](../ui-framework/README.md).

LibreWPF und LibreWinForms sind Projekte von Wiesław Šoltés. LibreWPF behält den verwalteten Teil von WPF bei, etwa Layout, Steuerelemente, Bindung und XAML, und ersetzt das nur unter Windows verfügbare Rendering durch [ProGPU][progpu], das mit WebGPU zeichnet ([README von LibreWPF][librewpf-arch]). Die ersten Versionen hatten viele Fehler, auf die eine IDE sofort stößt. Im Juli 2026 meldete Lex Li unter anderem Untermenüs, die sich unter macOS nicht öffneten ([#1][lw1]), fehlende Symbole ([#12][lw12]), Andockfenster ([#26][lw26]) und den Fensterfokus ([#43][lw43]). LeXtudio behob solche Fehler in seinem eigenen Zweig und bot die Korrekturen dem Upstream an; Wiesław Šoltés übernahm zum Beispiel am 12. August 2026 eine Korrektur der Linienskalierung in ProGPU ([#86][pg86]) und am 11. Oktober 2026 in LibreWPF das Font-Fallback für Chinesisch, Japanisch und Koreanisch unter macOS ([#262][lw262]). Im August 2026 gründete Lex Li bei LeXtudio [OpenAvalon][openavalon]. Es koordiniert die Quellen von LibreWPF, LibreWinForms und ProGPU und veröffentlicht einen versionsgleichen OpenAvalon-Paketsatz, den OpenDevelop verwendet. Änderungen im Zweig von OpenAvalon sind nicht Teil des Upstream-LibreWPF.

Andere Teile wurden durch die Werkzeuge ersetzt, die die .NET-Welt heute verwendet:

- Roslyn anstelle von NRefactory, um C# und Visual Basic zu verstehen;
- Microsoft.Testing.Platform anstelle der alten Testrunner;
- SharpDbg über das Debug Adapter Protocol anstelle des alten Debuggers;
- Designer, die in eigenen Prozessen laufen, sodass ein Fehler in einem von ihnen die IDE nicht anhält.

Auch MonoDevelop war von NRefactory zu Roslyn gewechselt, nachdem Microsoft Roslyn als Open Source veröffentlicht hatte (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, Kapitel 16; auf Chinesisch).

[SharpDbg][sharpdbg] ist ein Open-Source-Debugger für .NET unter Windows, macOS und Linux von Matt Parker, vollständig in C# geschrieben. Er wurde im Dezember 2025 für seine eigene IDE SharpIDE begonnen und zeigt Variablen mit `DebuggerDisplay` und `DebuggerTypeProxy` an. OpenDevelop verwendet den [Fork](https://github.com/lextudio/sharpdbg) von LeXtudio mit eigenen Änderungen. Die erste Änderung von LeXtudio, die das zu debuggende Programm startet, wurde am 25. Januar 2026 in SharpDbg übernommen ([#6][sd6]); Matt Parker hat mehrere spätere selbst im Hauptzweig umgesetzt ([ein Beispiel][sd65]).

SharpIDE und das ursprüngliche SharpDbg bleiben eigenständige Projekte. Der SharpDbg-Fork von LeXtudio hat Funktionen für OpenDevelop ergänzt, darunter Debuggen auf Mobilgeräten und gemischtes Debuggen von verwaltetem und nativem Code. Ihre Betreuer setzen ihre eigenen Prioritäten; das [Upstream-Repository](https://github.com/MattParkerDev/sharpdbg) und der [Fork](https://github.com/lextudio/sharpdbg) führen getrennte Historien.

Der Decompiler ist die Engine von ILSpy, die Arbeit des ILSpy-Teams, das als Teil des SharpDevelop-Teams begann.

Einige Teile stammen aus MonoDevelop, dem Projekt, das einst von SharpDevelop ausgegangen war. Die README nennt MonoDevelop und Visual Studio für Mac unter den Projekten, auf denen OpenDevelop aufbaut ([README][readme]), und die [Hinweise zu Drittanbietern][notices] nennen jedes Paket mit seiner Lizenz. Die Editor-API von Visual Studio, die Xamarin auch in Visual Studio für Mac gebracht hatte (*.NET 传奇*, Band 1, Kapitel 16), wird aus Microsofts MIT-lizenzierten Quellen erstellt; eine [technische Notiz][editor-gap] listet auf, was noch fehlt. Die Andockfenster verwenden [AvalonDock][avalondock], das Adolfo Marinucci geschaffen hat, in einem Fork, der getrennt gepflegt wird.

## Eine breitere offene Plattform {#a-broader-open-platform}

Die WPF-Arbeitsumgebung beizubehalten war erst der Anfang. OpenAvalon veröffentlicht jetzt ein `OpenAvalon.Sdk` und passende Vorschaupakete und ergänzt einen XAML-Quellcodegenerator, den man ausdrücklich aktivieren muss. Zu seinen Beispielen gehört eine Native-AOT-Anwendung für macOS ARM64. Das Projekt dokumentiert sowohl die Ergebnisse als auch die Funktionen außerhalb dieser AOT-Teilmenge ([README von OpenAvalon][openavalon]).

OpenDevelop verwendet Arbeiten aus MonoDevelop wie die T4-Komponenten weiter und baut auf offenen Projekten von Microsoft auf: Roslyn, der Editor-API von Visual Studio und dem [.NET-Projektsystem mit CPS-Shims](https://github.com/lextudio/cps-shims). Es bindet Debugger über das Debug Adapter Protocol an. Sein optionaler [HTML-Sprachserver](../manual/html-intellisense.md) stammt aus der VS Code-Familie und wird separat installiert. Dies sind eigenständige Projekte mit eigenen Autoren, Versionen und Lizenzen, nicht die Behauptung, ganz Visual Studio sei quelloffen. Zusammen mit der Arbeitsumgebung von SharpDevelop gaben sie dem Projekt eine viel breitere Grundlage als eine bloße Portierung der alten IDE ([Hinweise zu Drittanbietern][notices]; [Arbeit an der Editor-API][editor-gap]).

Die Arbeit ist über den Desktop hinausgegangen. Stand Dezember 2026 hat OpenDevelop eine [Browservorschau für Chromium](../features/mobile-and-web.md), während Versionen der IDE für iPad und Android-Tablets in Entwicklung sind. Das ist etwas anderes, als mit der Desktop-IDE Apps *für* iOS und Android zu erstellen und zu debuggen ([Mobilentwicklung](../features/mobile.md)). Die Entwicklung hat außerdem Hot Reload für C# und XAML sowie [gemischtes Debuggen von verwaltetem und nativem Code](../manual/debugging.md#native-code) gebracht; Letzteres ist für Windows x64 dokumentiert und deaktiviert in diesem Modus Hot Reload. Hot Reload hängt von Ziel und Konfiguration ab; die Browservorschau unterstützt es nicht. Die Wege für Tablet und Browser haben ihre eigenen Einschränkungen bei Releases und Tests, die auf den verlinkten Seiten festgehalten sind.

Lex Li leitet auch die Weiterentwicklung von OpenAvalon, pflegt den Fork von LibreWPF und koordiniert die Releases zusammen mit OpenDevelop. So lassen sich die IDE und ihre UI-Grundlage gemeinsam ändern. Für ihn ist das eine Entscheidung für Offenheit: Entwickler sollten die Schichten, von denen ihre Werkzeuge abhängen, untersuchen, anpassen und pflegen können. Aus seiner Sicht gibt das dem OpenDevelop-Ökosystem mehr Freiheit und Flexibilität, als sich auf das kommerzielle Ökosystem von Avalonia zu verlassen. Avalonia selbst steht unter der MIT-Lizenz, während sein Ökosystem kommerzielle Werkzeuge umfasst; die einzelnen Produkte haben eigene Lizenzen. Die Antwort von OpenDevelop ist, eine offene IDE, einen offenen Debugger und eine offene UI-Grundlage zusammenzubringen und zugleich die Verantwortung für deren dauerhafte Pflege zu übernehmen.

Die Kombination schließt eine seit Langem bestehende Lücke im .NET-Ökosystem. Open-Source-Komponenten gab es schon vor OpenDevelop: Samsungs [netcoredbg](https://github.com/Samsung/netcoredbg) bot einen .NET-Debugger, und Projekte wie MonoDevelop und dotdevelop führten die IDE-Linie weiter. Doch eine vollständige, moderne, plattformübergreifende .NET-IDE mit einem nachvollziehbaren Debugger und einer offenen UI-Grundlage zu bauen und zu pflegen blieb schwierig, und der Debugger von Microsoft ist, wie oben erwähnt, nur für bestimmte Produkte vorgesehen. SharpDbg und OpenDevelop bauen auf dieser früheren Arbeit auf und helfen gemeinsam, die Lücke zu füllen: Das eine liefert einen Debugger, der sich unabhängig weiterentwickeln kann, das andere bringt ihn zusammen mit Editor, Projektsystem und Designern in eine IDE.

Auch das Entwicklungstempo von netcoredbg wurde zu einer Sorge. Nach Einschätzung von Lex Li hatte sich seine Entwicklung verlangsamt; als die Historien der Standardzweige Ende 2026 geprüft wurden, stammte der neueste aufgeführte Commit von netcoredbg vom 19. Juni, der von SharpDbg vom 15. Dezember ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Diese Daten beschreiben die öffentlichen Commits zu diesem Zeitpunkt, nicht die Gründe für den Unterschied und erklären auch keines der Projekte für beendet. Der SharpDbg-Fork von LeXtudio wurde getrennt weitergeführt, um OpenDevelop zu unterstützen.

Diese Offenheit entspricht einem praktischen Bedarf. Ein Team, das von einer IDE abhängt, braucht mehr als nur die Möglichkeit, sie auszuführen: Wenn sich eine Plattform ändert oder ein Fehler die Arbeit blockiert, braucht es einen Weg, das Problem zu verstehen und das Werkzeug nutzbar zu halten. Mit OpenDevelop und seinen offenen Grundlagen können Entwickler den Code untersuchen, eine Korrektur vorschlagen oder eigene Änderungen unter den geltenden Lizenzen pflegen. Die Arbeit braucht weiterhin Menschen und Tests, und ein Upstream-Betreuer ist nicht verpflichtet, jeden Beitrag anzunehmen. Doch die Möglichkeit zu handeln ist Teil des Werts des Werkzeugs, keine Zusatzfunktion.

Visual Studio, Rider und C# Dev Kit haben eigene Produktbedingungen; C# Dev Kit ist getrennt vom quelloffenen Code von VS Code und von Microsofts C#-Erweiterung ([FAQ zum C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop gibt es, weil eine offen wartbare .NET-IDE, getragen von einem offenen Debugger und einer offenen UI-Grundlage, für die Desktop-, Mobil- und Browserentwicklung weiterhin gebraucht wird.

## Releases {#releases}

| Version | Datum | Wichtigste Änderungen |
|---|---|---|
| 5.2 | 13. August 2026 | macOS und Linux, Roslyn, die neue Testplattform, ILSpy-Integration |
| 5.3 | 21. August 2026 | HTML, CSS, JavaScript und TypeScript; Designer in eigenen Prozessen; die Editor-API von Visual Studio |
| 5.4 | 28. August 2026 | Ein SDK für Add-Ins; Designer für MewUI und GTK 4 |
| 5.5 | 2. September 2026 | Experimentelle Windows-Builds |
| 5.6 | 17. Oktober 2026 | Verbesserungen am Designer, ein besserer XAML-Parser für WPF |
| 5.7 | 30. Oktober 2026 | Ein integriertes Terminal; Linux-Pakete für x64 und ARM64 |
| 5.8 | 12. November 2026 | Startprofile, Debuggen von Android- und iOS-Apps, Geräte-Manager, ein neues NuGet-Fenster |
| 5.9 | 15. November 2026 | Läuft auf .NET 11; spätere Updates ergänzten Razor, `.editorconfig` und die OpenMono-Schriftarten |
| 6.0 | Dezember 2026 | Eine neue [Erweiterungs-API](../extensibility/README.md); die von SharpDevelop geerbte Add-In-API ist veraltet |

Die [Releaseseite](https://github.com/lextudio/OpenDevelop/releases) enthält die Hinweise zu jedem Release.

6.0 hat geändert, wie OpenDevelop ILSpy verwendet: Eine Assembly wird als schreibgeschütztes Projekt im Bereich **Projekte** geöffnet, und Sie können im dekompilierten Code Haltepunkte setzen ([Versionshinweise][rc10] eines Release Candidate). Diese Hinweise nennen auch die Grenzen. Es braucht die .NET 11-Laufzeit, und ein .NET 10-Projekt braucht ein in den Optionen ausgewähltes .NET 10 SDK. Unter Linux „there can be many issues“. Ein aus einer dekompilierten .NET Standard-Assembly gespeichertes Projekt muss möglicherweise von Hand angepasst werden, bevor es sich erstellen lässt. Der Bereich **Projekte** listet die Namespaces, Typen und Member der Assembly auf ([Eine Assembly ohne Quellcode lesen](../manual/assemblies.md)). Die README sagt, OpenDevelop sei „is not yet a complete replacement for Visual Studio or Rider“, also noch kein vollständiger Ersatz ([README][readme]).

## Menschen und Werkzeuge {#people-and-tools}

Lex Li hat OpenDevelop bei LeXtudio ins Leben gerufen, aber das meiste, worauf es läuft, ist die Arbeit anderer: des SharpDevelop-Teams, der Entwickler von MonoDevelop und Visual Studio für Mac, des ILSpy-Teams, von Wiesław Šoltés für LibreWPF, LibreWinForms und ProGPU, von Matt Parker für SharpDbg und des Roslyn-Teams. Jedes Projekt behält seine eigene Lizenz und seine eigenen Betreuer.

Die Arbeit nutzt KI-Programmierwerkzeuge. Die Entwicklung wird von Anthropic über das Programm Claude for Open Source unterstützt ([README][readme]), und einige Commits nennen Claude als Mitautor, etwa eine Korrektur in ProGPU, durch die die gedrehten automatisch ausgeblendeten Registerkarten von AvalonDock auf Klicks reagierten ([Commit][pg-claude]). Eine solche Zeile zeigt, dass ein Werkzeug geholfen hat; sie zeigt nicht, wer jede Zeile geschrieben hat. Die Werkzeuge machen es schneller, unbekannten Code zu lesen und Änderungen auszuprobieren; die Menschen bestimmen die Richtung und prüfen und testen das Ergebnis.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
