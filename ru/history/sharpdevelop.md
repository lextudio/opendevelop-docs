# SharpDevelop, 2000–2019

## Редактор для предварительной версии .NET {#an-editor-for-a-preview-of-net}

Майк Крюгер начал SharpDevelop (пишется также #develop) 11 сентября 2000 года, пробуя первую открытую предварительную версию .NET Framework 1.0. Доступной для людей IDE для неё не было, поэтому Майк написал редактор, который мог запускать компилятор. Уже в первых версиях были подсветка синтаксиса, шаблоны кода, обозреватель проекта и настраиваемое меню инструментов ([Кристоф Вилле, «Happy Anniversary»][anniversary], [журнал изменений][changes]).

Позже Майк писал, что проект отложил получение его университетской степени на несколько лет. Примерно через полгода после начала Кристоф Вилле предложил спонсировать его и стал руководителем команды ([Майк Крюгер, 2008][kruger]). Первый синтаксический анализатор C# внесла Андреа Крюгер (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, том 1, глава 16; на китайском языке).

Присоединились новые люди, и проект вёлся совместно с AlphaSierraPapa, компанией из Леобена в Австрии. Команда описала, как устроена программа, в книге *Dissecting a C# Application: Inside SharpDevelop* авторов Кристиана Хольма, Майка Крюгера и Бернхарда Шпуйды (2003).

Visual Studio .NET вышла в феврале 2002 года. Её полные редакции стоили дорого, и не все могли купить академическую, поэтому бесплатной IDE нашлось место. SharpDevelop опиралась на другие инструменты того времени с открытым исходным кодом, такие как NAnt, NUnit и NCover, и оставалась популярной для разработки через тестирование и после выхода Visual Studio (*.NET 传奇*, том 1, глава 16).

Майк ушёл из проекта в 2005 году, когда работа от 1.1 до 2.0 была в основном закончена. Даниэль Грюнвальд, присоединившийся к разработке примерно в то время ([Майк Крюгер, 2008][kruger]), позже стал техническим руководителем.

## MonoDevelop — отдельная линия {#monodevelop-a-separate-line}

В конце 2003 года Педро Абельейра начал переносить редактор и движок автодополнения на Gtk#, чтобы они могли работать в Linux. Так появилась MonoDevelop, которую затем сопровождал Тодд Берман ([Мигель де Икаса, 2008][monodevelop]). Две IDE развивались раздельно; Майк Крюгер присоединился к MonoDevelop в апреле 2007 года ([Майк Крюгер, 2008][kruger]).

С 2008 года MonoDevelop была также IDE, поставлявшейся с Unity. Позже Xamarin выпустила Xamarin Studio, которая объединяла ядро MonoDevelop с собственными плагинами с закрытым исходным кодом и поддерживала Windows и OS X, но не Linux (*.NET 传奇*, том 1, глава 16). После покупки Xamarin компанией Microsoft Xamarin Studio стала Visual Studio for Mac ([Википедия][mdwiki]). В Unity 2018.1 установщик для Mac включал Visual Studio for Mac вместо MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio for Mac прекратила существование 31 августа 2024 года (примечание вверху той же страницы).

Разработка в репозитории MonoDevelop компании Microsoft на GitHub закончилась коммитом 29 января 2020 года ([Лекс Ли, 2020][mdend]). В 2021 году последовали лишь несколько коммитов сопровождения, и репозиторий архивирован. Проект сообщества [dotdevelop][dotdevelop] продолжает MonoDevelop с того последнего коммита разработки, с пользовательским интерфейсом на GTK. Его дорожная карта 2023 года планировала переход с GTK 2 на GTK 3; в декабре 2026 года эта задача всё ещё была открыта ([dotdevelop #109][gtk3]).

Итак, сегодня есть две отдельные линии: dotdevelop продолжает MonoDevelop, а [OpenDevelop](opendevelop.md) — SharpDevelop. Их ранняя история общая, но каждая много лет развивалась самостоятельно.

## Выпуски {#releases}

История git начинается в январе 2005 года, когда код находился в Subversion.

| Версия | Дата | Основные изменения |
|---|---|---|
| 2.0 | Июль 2006 | Покрытие кода, поддержка Boo, шаблоны ASP.NET |
| 2.1 | Март 2007 | Сборка под несколько платформ, FxCop, WiX, набор инструментов для ресурсов |
| 2.2 | Июнь 2007 | Улучшенные шаблоны, SharpDevelop Reports 2.2 |
| 3.0 | Февраль 2009 | Автодополнение C# 3.0, F# и IronPython, переписанный отладчик, параллельные сборки |
| 3.1 | Сентябрь 2009 | Профилировщик; конструктор Windows Forms для IronPython |
| 3.2 | Май 2010 | Поддержка IronRuby |
| 4.0 | Январь 2011 | Новые рабочая среда и текстовый редактор на WPF; поддержка .NET 4.0; плагин Git |
| 4.1 | Сентябрь 2011 | NuGet, шаблоны T4, визуализаторы отладчика |
| 4.2 | Май 2012 | Поддержка .NET 4.5, ASP.NET MVC 3, анализ качества кода |
| 4.3 | Март 2013 | Переносимые библиотеки, миграции Entity Framework |
| 4.4 | Декабрь 2013 | Поддержка .NET 4.5.1 |
| 5.0 | Октябрь 2014 | Новый движок C# на основе NRefactory 5; только C# |
| 5.1 | Апрель 2016 | Поддержка TypeScript, улучшения конструктора WPF |

[Журнал изменений][changes] перечисляет все выпуски.

Число коммитов в истории git по годам показывает, насколько активным был проект:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Что из этого вышло {#what-came-out-of-it}

Несколько частей SharpDevelop используются далеко за её пределами:

- **AvalonEdit**, текстовый редактор на WPF, написанный командой SharpDevelop ([репозиторий][avalonedit]), был добавлен в SharpDevelop в ноябре 2008 года.
- **ILSpy**, декомпилятор .NET, команда начала в феврале 2011 года, вскоре после объявления, что .NET Reflector больше не будет бесплатным ([Jeroen Wiert Pluimers, 2011][reflector]). Его движок декомпиляции вошёл в SharpDevelop в апреле 2011 года. Visual Studio 2017 15.6 использовала ILSpy, чтобы показывать декомпилированный код при переходе к определению без исходников ([заметки о выпуске][vs156]). ILSpy 11.0, 12 августа 2026 года, заменил свой интерфейс на WPF интерфейсом на Avalonia, который работает также в Linux и macOS ([заметки о выпуске][ilspy11]).
- **NRefactory** анализировала код C# в SharpDevelop и в MonoDevelop; над ней работали разработчики обоих проектов (*.NET 传奇*, том 1, глава 16).

Не всё в рабочей среде было сделано командой. **AvalonDock**, библиотеку окон с закреплением для рабочей среды на WPF, создал Адольфо Маринуччи, и SharpDevelop хранила её копию под его лицензией ([лицензия][avalondock-license]).

## Лицензия {#the-license}

Сначала SharpDevelop распространялась по GPL. 18 декабря 2005 года она перешла на LGPL ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), а 25 января 2014 года — на лицензию MIT ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop тоже распространяется по лицензии MIT.

## Конец разработки {#the-end-of-development}

Версия 5.1 в апреле 2016 года стала последним выпуском. В сентябре 2017 года Даниэль Грюнвальд [подтвердил][end], что проект больше не разрабатывается. Поддержка C# 7 и .NET Core потребовала бы не менее двух человеко-лет — слишком много для любительского проекта. В октябре 2019 года исходный код получил тег `v5.1-archival`, а 16 октября 2020 года [репозиторий][repo] был архивирован.

Лицензия MIT позволяет любому изменять и публиковать код, но не приводит людей, у которых есть время его сопровождать. Части со своими пользователями и сопровождающими, такие как ILSpy и AvalonEdit, продолжили жить; IDE в целом остановилась.

## Команда {#the-team}

README последней версии называет:

- Майк Крюгер, основатель
- Даниэль Грюнвальд, технический руководитель
- Мэтт Уорд
- Зигфрид Паммер
- Давид Србецкий, отладчик
- Петер Форстмайер, SharpDevelop Reports
- Андреас Вайцель
- Кристоф Вилле, управление проектом
- Бернхард Шпуйда

Вклад внесли ещё многие люди; полные сведения — в [репозитории][repo]. OpenDevelop хранит их историю в git, а её лицензия сохраняет уведомление «Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team» ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
