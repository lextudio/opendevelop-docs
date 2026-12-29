---
title: 'SharpDevelop для современного .NET: что изменилось в OpenDevelop'
description: OpenDevelop продолжает SharpDevelop на современном .NET в Windows, macOS и Ubuntu. Узнайте, что осталось, что заменено и что нужно знать перед переходом.
---

# Переход с SharpDevelop

OpenDevelop — это форк SharpDevelop, созданный в июле 2026 года со всей историей кода. Сам SharpDevelop больше не
разрабатывается. Нумерация версий продолжается: первым выпуском OpenDevelop была версия 5.2, после SharpDevelop 5.1.

## Что осталось {#what-stayed}

Рабочая среда с её панелями, редактор AvalonEdit, конструкторы WPF и Windows Forms и программа, которую расширяют
плагины. Она по-прежнему бесплатна, и её исходный код открыт.

## Что изменилось {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Системы | Windows | Windows, macOS и Ubuntu; [другие дистрибутивы Linux](../manual/installation.md#supported-systems) — по мере возможности, без гарантий |
| Ваши проекты | .NET Framework | Проекты в стиле SDK для современного .NET |
| C# и Visual Basic | NRefactory | Roslyn |
| Отладчик | Собственный, для .NET Framework | SharpDbg, для .NET |
| Конструкторы | Внутри IDE | В собственных процессах, поэтому сбой не останавливает IDE |
| API для плагинов | Дерево плагинов | [OpenDevelop.Extensibility](../../extensibility/README.md); дерево плагинов устарело |

## Перед переходом {#before-you-switch}

- Сначала переведите проект SharpDevelop на стиль SDK и на современный .NET. OpenDevelop поддерживает только
  [проекты в стиле SDK](../manual/projects.md#sdk-style) и не отлаживает программы .NET Framework.
- Плагин для SharpDevelop нужно изменить. См. [Переход с API дерева плагинов](../../extensibility/from-addin-tree.md).

Всё целиком рассказывает [история](../../history/README.md). Далее: [установите OpenDevelop](../manual/installation.md).
