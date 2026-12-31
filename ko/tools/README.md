---
title: 'OpenDevelop 도구: IDE를 기반으로 만든 독립 실행형 앱'
description: OpenWharf, OpenDecompile, OpenProbe는 IDE 없이 OpenDevelop 확장 하나를 실행하는 단일 목적 앱입니다. 이 페이지는 각각이 무엇이며 어떤 상태인지 설명합니다.
---

# 독립 실행형 도구 {#standalone-tools}

OpenWharf, OpenDecompile, OpenProbe는 각각 한 가지 작업을 위한 작은 앱입니다. 각각 IDE에서도 로드되는 OpenDevelop 추가 기능을 자체 이름과 아이콘, 필요한 창만으로 단독 실행한 것입니다. IDE가 필요 없으며 앱은 IDE와 설정을 공유하지 않습니다.

| 앱 | 하는 일 |
|---|---|
| [OpenWharf](openwharf.md) | 컨테이너, 이미지, 볼륨, 네트워크를 관리하고 Dockerfile과 Compose 파일을 편집 |
| [OpenDecompile](opendecompile.md) | ILSpy처럼 .NET 어셈블리를 열어 C#으로 읽기 |
| [OpenProbe](openprobe.md) | .NET 프로그램 프로파일링, 힙 스냅숏과 메모리 덤프 만들기, 캡처 열기 |

## 이 앱들의 상태 {#state-of-these-apps}

이 앱들은 새것이며 로컬에서만 실행해 보았습니다.

- Apple Silicon의 macOS에서만 빌드하고 시험했습니다. Windows와 Linux는 시험하지 않았습니다.
- 아직 어떤 릴리스도 빌드하지 않으며 다운로드할 것이 없습니다. 바뀌면 이 페이지에 적습니다.
- 각 앱이 자체 .NET 런타임을 포함하므로 빌드는 압축을 푼 상태에서 약 180~200 MB입니다. 압축하면 약 50 MB입니다.

같은 기능이 OpenDevelop 6.0에 추가 기능으로 있습니다. [Dockerfile 강조 표시와 완성](../manual/dockerfile.md), [OpenDevelop을 ILSpy 대체품으로 사용하기](../manual/ilspy.md), [별도 추가 기능](../manual/extra-addins.md) 페이지에 설명되어 있습니다.

## 만드는 방법 {#how-they-are-made}

이런 앱은 제품 파일이 있는 OpenDevelop 창과 추가 기능 로더입니다. 제품 파일은 앱, 아이콘, 보여 주는 IDE의 부분을 지정합니다. 기능은 IDE가 로드하는 것과 같은 확장에서 옵니다. 설계는 [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md)에 있으며 실험적입니다. 각 앱의 정보 창에는 호스트로 OpenDevelop이 표시됩니다.
