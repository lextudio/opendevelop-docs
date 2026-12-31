---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon: знакомый WPF, больше возможностей'
titleTemplate: false
description: Создавайте приложения .NET с привычной моделью программирования WPF для настольных компьютеров, мобильных устройств и веба.
hero:
  name: OpenAvalon
  text: Знакомый WPF. Больше возможностей.
  tagline: Одна привычная модель программирования для настольных компьютеров, мобильных устройств и веба. Дистрибутив WPF и Windows Forms с открытым исходным кодом, поддерживаемый LeXtudio.
  image:
    src: /openavalon/mark.svg
    alt: Знак OpenAvalon
  actions:
    - theme: brand
      text: Получить пакеты
      link: /ru/ui-framework/use-openavalon
    - theme: alt
      text: Изучить исходный код
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: 'Знакомьтесь: OpenAvalon'
      link: /ru/openavalon/introducing
features:
  - title: Знакомый WPF
    details: Работайте с XAML, элементами управления, макетами, стилями и привязкой данных в привычной модели приложений .NET.
  - title: На разных платформах
    details: Изучайте Windows, macOS, Linux, iOS, Android и WebAssembly с согласованным набором пакетов.
  - title: XAML на этапе сборки
    details: Генератор исходного кода XAML создаёт код на этапе сборки и предлагает типизированные пути привязки.
  - title: NativeAOT
    details: Компилируйте заранее поддерживаемые пути приложения и изучайте нативное развёртывание.
  - title: Для настоящих приложений
    details: OpenDevelop использует OpenAvalon, чтобы её IDE на основе WPF работала в Windows, macOS и Linux.
    link: /ru/openavalon/showcase
    linkText: Смотреть примеры приложений
  - title: Открытая разработка
    details: OpenAvalon основан на WPF и Windows Forms от Microsoft с открытым исходным кодом, а также на LibreWPF, LibreWinForms и ProGPU. LeXtudio поддерживает его и добавляет собственные проектные решения и исправления.
---

## Витрина {#showcase}

**OpenDevelop** — это целая IDE для C# и .NET с визуальными конструкторами, отладчиком и терминалом. Она выросла из SharpDevelop, который работал только в Windows. С OpenAvalon она работает в Windows, macOS и Linux.

[![OpenDevelop с конструктором WPF](../../manual/images/designer.png)](/ru/openavalon/showcase#opendevelop)

**Rehosted Workflow Designer**, программа WPF 2014 года для .NET Framework, теперь работает и в Linux и macOS.

[![Rehosted Workflow Designer, остановленный в точке останова в блок-схеме](/openavalon/showcase/rehosted-workflow-designer.png)](/ru/openavalon/showcase#rehosted-workflow-designer)

*Изображение: Andrei Oros.*

[Подробнее об этих приложениях](/ru/openavalon/showcase)

## Начните знакомство {#start-exploring}

Пакеты OpenAvalon — это предварительные выпуски на nuget.org. Возможности и совместимость приложений различаются на разных платформах. Начните с [руководства по пакетам](/ru/ui-framework/use-openavalon), прочитайте [введение](/ru/openavalon/introducing), посмотрите [примеры](https://github.com/lextudio/openavalon/tree/main/samples) и изучите [сведения о платформах](/ru/ui-framework/openavalon), прежде чем выбирать цель развёртывания.

## Одно представление, много мест {#one-view-many-places}

OpenAvalon выносит модель приложений WPF за пределы одной настольной системы. Его SDK объединяет платформу, нативные хосты платформ и графические компоненты в согласованном выпуске. [Изучите примеры приложений](https://github.com/lextudio/openavalon/tree/main/samples).

![Демонстрационное приложение OpenAvalon о здоровье, работающее в macOS, iOS, Android и вебе](/openavalon/poster-preview184.png)

Это снимки одного и того же демонстрационного приложения о здоровье из более ранней предварительной версии OpenAvalon. Изображение из браузера использует WebGPU. Панель показателей использует демонстрационные данные и не даёт медицинских рекомендаций. Она адаптирована из кроссплатформенного примера XsgApp.

OpenAvalon не связан с Microsoft и не одобрен ею.
