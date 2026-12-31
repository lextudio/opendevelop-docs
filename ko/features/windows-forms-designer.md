---
title: 'Windows, macOS, Linux용 Windows Forms 디자이너'
description: macOS와 Linux에서도 실행되는 무료 오픈 소스 시각적 Windows Forms 디자이너입니다. 컨트롤을 폼에 끌어다 놓고 코드는 Designer.cs 파일에 유지합니다.
---

# Windows, macOS, Linux용 Windows Forms 디자이너

OpenDevelop에는 Windows Forms용 시각적 디자이너가 있습니다. 폼의 `.Designer.cs` 파일을 읽고 쓰므로 자체 형식이 없습니다.

![새 단추를 선택한 상태의 디자이너 속 폼과 그 속성](../../manual/images/designer-properties.png)

## 할 수 있는 일 {#what-you-can-do}

- **도구 상자** 패널에서 컨트롤을 폼으로 끌어다 놓습니다.
- **속성** 패널에서 변경합니다. 각 변경은 `InitializeComponent`의 코드 한 줄이 됩니다.
- 이벤트 목록에서 이벤트 처리기를 추가합니다.
- 글꼴, 크기, 스타일을 한곳에서 설정합니다.
- 프로젝트의 리소스에서 이미지를 선택합니다. 빌드하지 않아도 폼에 표시됩니다.
- 컨트롤을 컨테이너와 폼 사이에서 옮기고 붙여 넣습니다.
- `ToolTip`이나 `ErrorProvider`가 컨트롤에 주는 텍스트를 설정합니다.

설명서의 [시각적 디자이너](../manual/designers.md#windows-forms)에 단계와, 어느 시스템에서 무엇을 시험했는지가 있습니다.

## macOS와 Linux에서 {#on-macos-and-linux}

Microsoft의 Windows Forms는 Windows에서만 실행됩니다. macOS와 Linux에서 디자이너를 사용하려면 그 시스템에서 Windows Forms를 실행하는 오픈 소스 프레임워크인 OpenAvalon을 사용하는 프로젝트가 필요합니다. 많은 프로그램은 프로젝트 파일의 한 줄로 충분합니다. 추가 작업이 필요한 것도 정리되어 있는 [Windows Forms 프로그램 마이그레이션](../ui-framework/migrating.md#windows-forms)을 참조하세요.

![macOS의 디자인 보기에 표시한 샘플 프로그램의 폼](../../ui-framework/images/winforms-after.png)

## 알아 두면 좋은 점 {#good-to-know}

변경은 해당 문만 건드리며, Visual Studio가 작성하는 순서를 따릅니다. 기존 폼에 사용해 보기 전에 작업을 커밋하세요.

다음: [OpenDevelop 설치](../manual/installation.md).
