---
title: 'Windows, macOS, Linux용 WPF 디자이너'
description: macOS와 Linux에서도 실행되는 무료 오픈 소스 시각적 WPF 디자이너입니다. 컨트롤을 끌어다 놓고, 속성과 이벤트를 설정하고, 깔끔한 XAML을 유지합니다.
---

# Windows, macOS, Linux용 WPF 디자이너

OpenDevelop에는 WPF 창용 시각적 디자이너가 있습니다. 그림과 XAML이 나란히 표시되며, 디자이너에서의 변경은 곧 XAML 파일의 변경입니다.

![옆에 도구 상자 패널이 있는 디자이너의 WPF 창](../../manual/images/designer-tools.png)

## 할 수 있는 일 {#what-you-can-do}

- **도구 상자** 패널에서 컨트롤을 창으로 끌어다 놓습니다.
- XAML을 입력하면 디자인이 [입력에 맞춰 따라옵니다](../manual/designers.md#live-design).
- 그림이나 **개요**에서 요소를 선택하고 **속성** 패널에서 변경합니다.
- 이벤트 처리기를 추가하면 디자이너가 XAML의 특성과 코드의 빈 메서드를 작성합니다. C#, Visual Basic, F#에서 작동합니다.
- XAML Hot Reload로 실행 중인 프로그램에서 변경 사항을 확인합니다.

단계는 설명서의 [시각적 디자이너](../manual/designers.md)에 있습니다.

## 어떤 프로젝트가 어디에서 작동하는가 {#which-projects-work-where}

| 프로젝트가 사용하는 것 | Windows | macOS 및 Linux |
|---|---|---|
| Microsoft WPF | Microsoft WPF가 직접 그립니다 | 그려지지 않습니다. Microsoft WPF는 Windows에서만 실행됩니다 |
| [OpenAvalon](../ui-framework/README.md) | 예 | 예 |

OpenAvalon은 세 시스템 모두에서 WPF 프로그램을 실행하는 오픈 소스 프레임워크입니다. 많은 프로그램은 프로젝트 파일의 첫 줄만 바꾸면 되고, XAML과 C# 파일은 그대로입니다. [WPF 프로그램 마이그레이션](../ui-framework/migrating.md)에서 샘플로 보여 주며, 추가 작업이 필요한 것도 나열합니다.

![변경 후 macOS의 디자인 보기에 표시한 같은 창](../../ui-framework/images/wpf-after.png)

## 질문 {#questions}

### 디자이너는 무료인가요? {#is-the-designer-free}

예. OpenDevelop은 상업적 용도를 포함해 MIT 라이선스입니다.

### Mac에서 WPF 창을 디자인할 수 있나요? {#can-i-design-a-wpf-window-on-a-mac}

예, 프로젝트가 OpenAvalon을 사용한다면 가능합니다. [첫 번째 OpenAvalon 프로그램](../ui-framework/first-program.md)은 아무것도 없는 상태에서 시작합니다.

다음: [OpenDevelop 설치](../manual/installation.md).
