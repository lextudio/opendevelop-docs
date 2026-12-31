---
title: 'Windows, macOS, Linux에서 WPF 및 Windows Forms용 속성 편집기'
description: 무료 OpenDevelop IDE에서 값을 직접 입력하지 않고 WPF 창과 Windows Forms 폼의 글꼴, 색, 그라데이션, 크기, 여백을 설정합니다.
---

# WPF 및 Windows Forms용 속성 편집기

OpenDevelop의 **속성** 패널은 디자인에서 선택한 요소에서 바꿀 수 있는 것을 보여 줍니다. 6.0.0부터는 글꼴, 색, 레이아웃에 전용 편집기가 있습니다. WPF 창과 Windows Forms 폼에서 똑같은 모습입니다.

## 할 수 있는 일 {#what-you-can-do}

- **글꼴:** 글꼴 패밀리, 크기, 스타일을 [한곳에서](../manual/designers.md#font-area) 선택합니다.
- **색:** [속성 아래에서](../manual/designers.md#brush-area) 색을 고르거나 숫자를 입력합니다. 디자인에 즉시 반영됩니다.
- **그라데이션:** WPF 요소에 여러 색의 브러시를 주고 막대에서 색을 옮깁니다.
- **크기와 위치:** 두 숫자를 [한 줄에](../manual/designers.md#layout-area) 입력합니다. WPF에는 위치 대신 정렬 단추가 있습니다.
- **여백과 안쪽 여백:** 각 변의 상자를 사용하거나, 한 상자에 `8,4`를 입력해 네 변을 모두 설정합니다.
- **이벤트:** 이벤트 옆에 처리기 이름을 입력하면 디자이너가 [메서드를 작성합니다](../manual/designers.md#event-names).

**실행 취소** 한 번은 변경 하나를 되돌립니다.

## 코드는 어떻게 되는가 {#what-becomes-of-your-code}

속성 패널에는 자체 형식이 없습니다. WPF 창의 변경은 XAML의 특성이나 요소입니다. 폼의 변경은 `InitializeComponent`의 한 줄이며, 예를 들어 이름이 있는 색은 다음과 같습니다.

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## 알아 두면 좋은 점 {#good-to-know}

- Windows Forms의 색은 단색이므로 이 편집기에 그라데이션이나 이미지가 없습니다.
- Microsoft의 WPF와 Windows Forms는 Windows에서만 디자인 보기가 작동합니다. macOS와 Linux에서는 프로젝트에 [OpenAvalon](../ui-framework/migrating.md)이 필요합니다.
- 이 편집기들은 6.0.0 테스트 버전으로 Apple Silicon의 macOS에서 시험했습니다. 설명서에 [시험한 것과 시험하지 않은 것](../manual/designers.md#brush-area)이 적혀 있습니다.

[WPF 디자이너](wpf-designer.md)와 [Windows Forms 디자이너](windows-forms-designer.md)도 참조하세요. 다음: [OpenDevelop 설치](../manual/installation.md).
