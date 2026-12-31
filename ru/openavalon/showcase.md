---
title: Примеры приложений на OpenAvalon
description: Настоящие приложения, созданные с OpenAvalon, дистрибутивом WPF и Windows Forms с открытым исходным кодом, например IDE и конструктор рабочих процессов.
---

# Примеры приложений на OpenAvalon

Эти приложения используют OpenAvalon. Оба начинались как программы WPF для Windows, и оба с открытым исходным кодом, так что можно прочитать, как это сделано.

| Приложение | Что это | Раньше | С OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | IDE для C# и .NET | SharpDevelop, для Windows | Windows, macOS и Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Конструктор рабочих процессов | .NET Framework 4.5.2, для Windows | .NET 10, для Linux, macOS и Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/ru/) — это IDE, продолжающая SharpDevelop, разрабатываемая LeXtudio. SharpDevelop работал только в Windows. С OpenAvalon такой же интерфейс WPF работает в Windows, macOS и Linux: закрепляемые панели, редактор кода, конструкторы, отладчик, терминал и множество окон инструментов.

![OpenDevelop с конструктором WPF](../../manual/images/designer.png)

Это также самая большая проверка OpenAvalon: [её собственные тесты запускают настоящую IDE и управляют ею](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Возможности](../features/README.md) · [Исходный код](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) от Andrei Oros показывает, как встроить конструктор Windows Workflow Foundation в собственное приложение. Оригиналу 2014 года нужны .NET Framework и Windows. В декабре 2026 года автор перенёс его на .NET 10 и OpenAvalon, с [CoreWF](https://github.com/UiPath/CoreWF) в качестве среды выполнения рабочих процессов.

![Rehosted Workflow Designer, остановленный в точке останова в блок-схеме](/openavalon/showcase/rehosted-workflow-designer.png)

*Изображение: Andrei Oros, из репозитория проекта, [лицензия MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Больше, чем раньше:** новая версия умеет отлаживать рабочий процесс с точками останова, пошаговым выполнением и стеком вызовов. Оригинал этого не умел.
- **Открытый код помогает:** собственный конструктор рабочих процессов Microsoft так и не был перенесён. Этот основан на конструкторе из [плагинов OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Где работает:** Linux, macOS и Windows, как пишет автор в описании проекта.

[Исходный код](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Что изменилось по сравнению с версией для Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Покажите своё приложение {#show-your-application}

Вы используете OpenAvalon или переносите на него программу? Приветствуются pull request, добавляющие на эту страницу другие приложения, в том числе о ещё не законченной работе.

Отредактируйте [эту страницу](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) в [репозитории документации](https://github.com/lextudio/opendevelop-docs) и напишите:

- что это за приложение, со ссылкой на него
- на чём оно работало раньше и на каких системах вы пробовали его с OpenAvalon
- что пока не работает, если вам что-то известно

Можно добавить картинку, которую мы можем показать, в `public/openavalon/showcase/`. Английского достаточно; на китайский мы переведём текст сами.

Если вы предпочитаете не делать pull request, [откройте задачу](https://github.com/lextudio/openavalon/issues) с той же информацией.

Чтобы перенести собственную программу WPF, начните с [Переноса программы WPF или Windows Forms](../ui-framework/migrating.md).
