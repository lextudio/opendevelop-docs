# OpenDevelop, с 2026 года

## Перезапуск {#the-restart}

LeXtudio создала форк SharpDevelop 3 июля 2026 года. Первый коммит, сделанный Лексом Ли в тот же день, перевёл первые проекты на .NET 11 и начал удаление Windows Forms. Форк сохраняет всю историю git, поэтому работа команды SharpDevelop по-прежнему видна в ней.

Нумерация версий тоже продолжается: первым выпуском OpenDevelop была 5.2, после SharpDevelop 5.1.

OpenDevelop продолжает SharpDevelop, а не MonoDevelop. Линия MonoDevelop развивается отдельно в dotdevelop; см. [MonoDevelop — отдельная линия](sharpdevelop.md#monodevelop-a-separate-line).

Трудности с поддержанием той линии начались до перезапуска 2026 года. Microsoft прекратила разработку своего открытого репозитория MonoDevelop в январе 2020 года, и сообщество продолжило его как dotdevelop. Позже, в 2023 году, Microsoft объявила о прекращении выпуска Visual Studio for Mac; поддержка закончилась в 2024 году ([объявление Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Это были отдельные события, но они поставили разработчиков, полагавшихся на это семейство инструментов, перед всё более узким путём вперёд. Лекс Ли работал над dotdevelop, прежде чем вернуться к кодовой базе SharpDevelop. Его [модернизация GTK][gtk3] осталась незавершённой, а зависимость от Mono также усложняла обновление MSBuild. Ещё одним ограничением был отладчик: Microsoft ограничила лицензию своего vsdbg определёнными продуктами, поэтому в 2019 году он подключил к MonoDevelop открытый netcoredbg от Samsung ([его рассказ](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [объяснение лицензии](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop и Project Roma {#unodevelop-and-project-roma}

Два более ранних эксперимента LeXtudio использовали [Uno Platform](https://platform.uno) вместо WPF. Когда они начинались, для macOS и Linux не было WPF с открытым исходным кодом:

- [Project Roma][roma] — браузер сборок и декомпилятор на основе ILSpy и Uno Platform для Windows и macOS. Он был архивирован 13 августа 2026 года и помечен как заменённый OpenDevelop. Его значок теперь принадлежит [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] — это порт SharpDevelop на Uno Platform, начатый в июле 2026 года. В нём также использовался код под лицензией MIT из MonoDevelop (T4 и расширения NuGet) и из XAML Studio. Он был архивирован 30 августа 2026 года.

Веслав Шолтес объявил о LibreWPF 4 июля 2026 года ([объявление][librewpf-announce]). Благодаря ей пользовательский интерфейс SharpDevelop на WPF можно было сохранить, поэтому OpenDevelop перевела SharpDevelop на LibreWPF, и несколько недель два проекта развивались параллельно. В [журнале синхронизации][unosync] UnoDevelop есть правило «Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop». Так службы, которые находят и запускают модульные тесты с помощью Microsoft.Testing.Platform, попали в OpenDevelop, и таким же образом были общими другие службы без пользовательского интерфейса. Эта работа осталась в OpenDevelop, когда UnoDevelop прекратился.

## Переход к кроссплатформенности {#becoming-cross-platform}

SharpDevelop была программой для Windows, потому что WPF работает только там. OpenDevelop работает в macOS и Linux с помощью [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) и [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), которые переносят WPF и Windows Forms в эти системы; см. [UI-платформа](../ui-framework/README.md).

LibreWPF и LibreWinForms — проекты Веслава Шолтеса. LibreWPF сохраняет управляемую часть WPF, такую как компоновка, элементы управления, привязка и XAML, и заменяет отрисовку, доступную только в Windows, на [ProGPU][progpu], который рисует с помощью WebGPU ([README LibreWPF][librewpf-arch]). В первых версиях было много ошибок, с которыми IDE сталкивается сразу. В июле 2026 года Лекс Ли сообщил, среди прочего, о подменю, не открывавшихся в macOS ([#1][lw1]), отсутствующих значках ([#12][lw12]), окнах с закреплением ([#26][lw26]) и фокусе окон ([#43][lw43]). LeXtudio исправляла такие ошибки в своей ветке и предлагала исправления вышестоящему проекту; Веслав Шолтес принял, например, исправление масштабирования линий в ProGPU 12 августа 2026 года ([#86][pg86]) и резервные шрифты для китайского, японского и корейского языков в macOS в LibreWPF 11 октября 2026 года ([#262][lw262]). В августе 2026 года Лекс Ли начал в LeXtudio проект [OpenAvalon][openavalon]. Он координирует исходный код LibreWPF, LibreWinForms и ProGPU и публикует согласованный по версиям набор пакетов OpenAvalon, который использует OpenDevelop. Изменения в ветке OpenAvalon не являются частью вышестоящей LibreWPF.

Другие части были заменены инструментами, которыми мир .NET пользуется сегодня:

- Roslyn вместо NRefactory для анализа C# и Visual Basic;
- Microsoft.Testing.Platform вместо старых средств запуска тестов;
- SharpDbg через Debug Adapter Protocol вместо старого отладчика;
- конструкторы, работающие в собственных процессах, чтобы ошибка в одном не останавливала IDE.

MonoDevelop тоже перешла с NRefactory на Roslyn после того, как Microsoft открыла исходный код Roslyn (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, глава 16; на китайском языке).

[SharpDbg][sharpdbg] — отладчик .NET с открытым исходным кодом для Windows, macOS и Linux от Мэтта Паркера, целиком написанный на C#. Он был начат в декабре 2025 года для собственной IDE автора, SharpIDE, и показывает переменные с учётом `DebuggerDisplay` и `DebuggerTypeProxy`. OpenDevelop использует [форк](https://github.com/lextudio/sharpdbg) LeXtudio с собственными изменениями. Первое изменение от LeXtudio, запускающее отлаживаемую программу, было принято в SharpDbg 25 января 2026 года ([#6][sd6]); несколько более поздних Мэтт Паркер реализовал в основной ветке сам ([пример][sd65]).

SharpIDE и исходный SharpDbg остаются отдельными проектами. Форк SharpDbg от LeXtudio добавил функции для OpenDevelop, включая мобильную отладку и смешанную отладку управляемого и машинного кода. Их сопровождающие сами определяют свои приоритеты; [вышестоящий репозиторий](https://github.com/MattParkerDev/sharpdbg) и [форк](https://github.com/lextudio/sharpdbg) ведут раздельные истории.

Декомпилятор — это движок ILSpy, работа команды ILSpy, которая начиналась как часть команды SharpDevelop.

Некоторые части пришли из MonoDevelop — проекта, который когда-то начинался с SharpDevelop. README называет MonoDevelop и Visual Studio for Mac среди проектов, на которых основана OpenDevelop ([README][readme]), а [уведомления о сторонних компонентах][notices] перечисляют каждый пакет с его лицензией. API редактора Visual Studio, который Xamarin принесла и в Visual Studio for Mac (*.NET 传奇*, том 1, глава 16), собран из исходного кода Microsoft под лицензией MIT; в [технической заметке][editor-gap] перечислено, чего ещё не хватает. Окна с закреплением используют [AvalonDock][avalondock], созданный Адольфо Маринуччи, в форке, который сопровождается отдельно.

## Более широкая открытая платформа {#a-broader-open-platform}

Сохранение рабочей среды на WPF было лишь началом. Теперь OpenAvalon публикует `OpenAvalon.Sdk` и соответствующие ему предварительные пакеты и добавляет необязательный генератор исходного кода для XAML. Среди примеров — приложение для macOS ARM64 с Native AOT. Проект фиксирует как результаты, так и возможности за пределами этого подмножества AOT ([README OpenAvalon][openavalon]).

OpenDevelop повторно использует наработки MonoDevelop, такие как компоненты T4, и опирается на открытые проекты Microsoft: Roslyn, API редактора Visual Studio и [систему проектов .NET с прослойками CPS](https://github.com/lextudio/cps-shims). Отладчики подключаются по Debug Adapter Protocol. Необязательный [языковой сервер HTML](../manual/html-intellisense.md) происходит из семейства VS Code и устанавливается отдельно. Это разные проекты со своими авторами, версиями и лицензиями, а не утверждение, что вся Visual Studio открыта. Вместе с рабочей средой SharpDevelop они дали проекту гораздо более широкую основу, чем простой перенос старой IDE ([уведомления о сторонних компонентах][notices]; [работа над API редактора][editor-gap]).

Работа вышла за пределы настольных систем. Согласно документации на декабрь 2026 года, у OpenDevelop есть [предварительная версия для браузера Chromium](../features/mobile-and-web.md), а сборки IDE для iPad и планшетов Android находятся в разработке. Это не то же самое, что использовать настольную IDE для сборки и отладки приложений *для* iOS и Android ([мобильная разработка](../features/mobile.md)). Разработка принесла также C# и XAML Hot Reload и [смешанную отладку управляемого и машинного кода](../manual/debugging.md#native-code); последняя описана для Windows x64 и в этом режиме отключает Hot Reload. Hot Reload зависит от цели и конфигурации; предварительная версия для браузера его не поддерживает. У версий для планшетов и браузера свои ограничения по выпуску и тестированию, указанные на связанных страницах.

Лекс Ли также руководит развитием OpenAvalon, сопровождая форк LibreWPF и координируя выпуски вместе с OpenDevelop. Это позволяет изменять IDE и основу её интерфейса совместно. Для него это выбор в пользу открытости: разработчики должны иметь возможность изучать, адаптировать и сопровождать те слои, от которых зависят их инструменты. По его мнению, это даёт экосистеме OpenDevelop больше свободы и гибкости, чем опора на коммерческую экосистему Avalonia. Сама Avalonia распространяется по лицензии MIT, а в её экосистеме есть коммерческие инструменты; у отдельных продуктов свои лицензии. Ответ OpenDevelop — объединить открытые IDE, отладчик и основу интерфейса и взять на себя ответственность за их дальнейшее сопровождение.

Это сочетание заполняет давний пробел в экосистеме .NET. Компоненты с открытым исходным кодом существовали и до OpenDevelop: [netcoredbg](https://github.com/Samsung/netcoredbg) от Samsung предоставлял отладчик .NET, а такие проекты, как MonoDevelop и dotdevelop, продолжали линию IDE. Но создать и сопровождать полноценную современную кроссплатформенную IDE для .NET с доступными для изучения отладчиком и основой интерфейса оставалось сложно, а отладчик Microsoft, как сказано выше, предназначен только для определённых продуктов. SharpDbg и OpenDevelop опираются на эту более раннюю работу и вместе помогают заполнить пробел: один даёт отладчик, который может развиваться независимо, другая объединяет его в IDE с редактором, системой проектов и конструкторами.

Темп развития netcoredbg тоже стал поводом для беспокойства. По оценке Лекса Ли, его разработка замедлилась; когда в конце 2026 года проверяли историю веток по умолчанию, последний указанный коммит netcoredbg был датирован 19 июня, а коммит SharpDbg — 15 декабря ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Эти даты описывают открытые коммиты на тот момент, а не причины разницы и не являются заявлением о том, что какой-либо из проектов прекращён. Форк SharpDbg от LeXtudio продолжает развиваться отдельно для поддержки OpenDevelop.

Эта открытость отвечает практической потребности. Команде, зависящей от IDE, нужно не просто запускать её: когда меняется платформа или дефект блокирует работу, нужен путь, чтобы разобраться в проблеме и сохранить инструмент пригодным. С OpenDevelop и её открытой основой разработчики могут изучать код, предлагать исправление или сопровождать собственные изменения в рамках действующих лицензий. Для этой работы по-прежнему нужны люди и тестирование, а сопровождающий вышестоящего проекта не обязан принимать каждый вклад. Но возможность действовать — это часть ценности инструмента, а не дополнительная функция.

У Visual Studio, Rider и C# Dev Kit свои условия использования; C# Dev Kit отделён от открытого исходного кода VS Code и расширения C# от Microsoft ([часто задаваемые вопросы о C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop существует потому, что открыто сопровождаемая IDE для .NET, поддерживаемая открытым отладчиком и основой интерфейса, по-прежнему нужна для настольной, мобильной и браузерной разработки.

## Выпуски {#releases}

| Версия | Дата | Основные изменения |
|---|---|---|
| 5.2 | 13 августа 2026 | macOS и Linux, Roslyn, новая платформа тестирования, интеграция ILSpy |
| 5.3 | 21 августа 2026 | HTML, CSS, JavaScript и TypeScript; конструкторы в собственных процессах; API редактора Visual Studio |
| 5.4 | 28 августа 2026 | SDK для плагинов; конструкторы для MewUI и GTK 4 |
| 5.5 | 2 сентября 2026 | Экспериментальные сборки для Windows |
| 5.6 | 17 октября 2026 | Улучшения конструкторов, улучшенный синтаксический анализатор XAML для WPF |
| 5.7 | 30 октября 2026 | Встроенный терминал; пакеты Linux для x64 и ARM64 |
| 5.8 | 12 ноября 2026 | Профили запуска, отладка приложений Android и iOS, Диспетчер устройств, новое окно NuGet |
| 5.9 | 15 ноября 2026 | Работает на .NET 11; в более поздних обновлениях добавлены Razor, `.editorconfig` и шрифты OpenMono |
| 6.0 | Декабрь 2026 | Новый [API расширений](../extensibility/README.md); API плагинов, унаследованный от SharpDevelop, объявлен устаревшим |

На [странице выпусков](https://github.com/lextudio/OpenDevelop/releases) есть заметки для каждого выпуска.

Версия 6.0 изменила то, как OpenDevelop использует ILSpy: сборка открывается как проект только для чтения на панели **Проекты**, и в декомпилированном коде можно ставить точки останова ([заметки о выпуске][rc10] кандидата на выпуск). В этих заметках перечислены и ограничения. Нужна среда выполнения .NET 11, а проекту .NET 10 нужен выбранный в параметрах .NET 10 SDK. В Linux «проблем может быть много». Проект, сохранённый из декомпилированной сборки .NET Standard, может потребовать ручных изменений, прежде чем соберётся. Панель **Проекты** перечисляет пространства имён, типы и члены сборки ([Чтение сборки без исходного кода](../manual/assemblies.md)). В README сказано, что OpenDevelop «пока не является полной заменой Visual Studio или Rider» ([README][readme]).

## Люди и инструменты {#people-and-tools}

Лекс Ли начал OpenDevelop в LeXtudio, но большая часть того, на чём она работает, — это труд других: команды SharpDevelop, разработчиков MonoDevelop и Visual Studio for Mac, команды ILSpy, Веслава Шолтеса (LibreWPF, LibreWinForms и ProGPU), Мэтта Паркера (SharpDbg) и команды Roslyn. У каждого проекта своя лицензия и свои сопровождающие.

В работе используются ИИ-инструменты для программирования. Разработку поддерживает Anthropic по программе Claude for Open Source ([README][readme]), а некоторые коммиты называют Claude соавтором, например исправление в ProGPU, благодаря которому повёрнутые скрывающиеся вкладки AvalonDock стали реагировать на щелчки ([коммит][pg-claude]). Такая строка показывает, что инструмент помогал; она не показывает, кто написал каждую строку. Инструменты ускоряют чтение незнакомого кода и проверку изменений; направление выбирают люди, и они же проверяют и тестируют результат.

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
