---
title: '최신 .NET을 위한 SharpDevelop: OpenDevelop에서 바뀐 것'
description: OpenDevelop은 Windows, macOS, Ubuntu의 최신 .NET에서 SharpDevelop을 이어 갑니다. 그대로인 것, 바뀐 것, 옮기기 전에 알아 둘 것을 살펴보세요.
---

# SharpDevelop에서 옮겨 오기

OpenDevelop은 2026년 7월에 코드의 전체 기록과 함께 만들어진 SharpDevelop의 포크입니다. SharpDevelop 자체는 더 이상 개발되지 않습니다. 버전 번호는 이어집니다. OpenDevelop의 첫 릴리스는 SharpDevelop 5.1 다음인 5.2였습니다.

## 그대로인 것 {#what-stayed}

패널이 있는 워크벤치, AvalonEdit 편집기, WPF와 Windows Forms 디자이너, 그리고 추가 기능으로 확장되는 프로그램이라는 점입니다. 여전히 무료이고 오픈 소스입니다.

## 바뀐 것 {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| 시스템 | Windows | Windows, macOS, Ubuntu. [다른 Linux 배포판](../manual/installation.md#supported-systems)은 최선 노력 지원 |
| 사용자의 프로젝트 | .NET Framework | 최신 .NET용 SDK 스타일 프로젝트 |
| C#과 Visual Basic | NRefactory | Roslyn |
| 디버거 | .NET Framework용 자체 디버거 | .NET용 SharpDbg |
| 디자이너 | IDE 안에서 실행 | 별도 프로세스에서 실행되므로 결함이 생겨도 IDE가 멈추지 않음 |
| 추가 기능 API | AddIn 트리 | [OpenDevelop.Extensibility](../../extensibility/README.md). AddIn 트리는 더 이상 권장되지 않음 |

## 옮기기 전에 {#before-you-switch}

- 먼저 SharpDevelop의 프로젝트를 SDK 스타일과 최신 .NET으로 옮기세요. OpenDevelop은 [SDK 스타일 프로젝트](../manual/projects.md#sdk-style)만 지원하며 .NET Framework 프로그램은 디버그하지 않습니다.
- SharpDevelop용 추가 기능은 수정해야 합니다. [AddIn 트리 API에서 옮기기](../../extensibility/from-addin-tree.md)를 참조하세요.

전체 이야기는 [역사](../../history/README.md)에 있습니다. 다음: [OpenDevelop 설치](../manual/installation.md).
