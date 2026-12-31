---
title: OpenAvalon 쇼케이스
description: IDE와 워크플로 디자이너처럼 WPF와 Windows Forms의 오픈 소스 배포판인 OpenAvalon으로 만든 실제 애플리케이션입니다.
---

# OpenAvalon 쇼케이스

이 애플리케이션들은 OpenAvalon을 사용합니다. 둘 다 Windows용 WPF 프로그램에서 시작했고 둘 다 오픈 소스이므로, 어떻게 했는지 읽어 볼 수 있습니다.

| 애플리케이션 | 설명 | 이전 | OpenAvalon 사용 |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | C# 및 .NET용 IDE | Windows용 SharpDevelop | Windows, macOS, Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | 워크플로 디자이너 | Windows용 .NET Framework 4.5.2 | Linux, macOS, Windows용 .NET 10 |

## OpenDevelop {#opendevelop}

[OpenDevelop](/ko/)은 LeXtudio가 개발하는 SharpDevelop의 후속 IDE입니다. SharpDevelop은 Windows에서만 실행되었습니다. OpenAvalon을 사용하면 도킹, 코드 편집기, 디자이너, 디버거, 터미널, 여러 도구 창을 갖춘 같은 종류의 WPF 인터페이스가 Windows, macOS, Linux에서 실행됩니다.

![WPF 디자이너가 있는 OpenDevelop](../../manual/images/designer.png)

OpenAvalon의 가장 큰 테스트이기도 합니다. [자체 테스트가 실제 IDE를 시작해 조작합니다](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[기능](../features/README.md) · [소스 코드](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

Andrei Oros의 [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer)는 Windows Workflow Foundation용 디자이너를 자신의 애플리케이션에 넣는 방법을 보여 줍니다. 2014년 원본에는 .NET Framework와 Windows가 필요합니다. 2026년 12월에 작성자가 [CoreWF](https://github.com/UiPath/CoreWF)를 워크플로 런타임으로 하여 .NET 10과 OpenAvalon으로 옮겼습니다.

![순서도의 중단점에서 멈춘 Rehosted Workflow Designer](/openavalon/showcase/rehosted-workflow-designer.png)

*그림: Andrei Oros, 프로젝트 리포지토리에서, [MIT 라이선스](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **이전보다 더:** 새 버전은 중단점, 단계 실행, 호출 스택으로 워크플로를 디버그할 수 있습니다. 원본은 할 수 없었습니다.
- **오픈 소스의 도움:** Microsoft의 자체 워크플로 디자이너는 이식된 적이 없습니다. 이 버전은 [OpenDevelop 추가 기능](https://github.com/lextudio/opendevelop-addins)의 디자이너를 기반으로 합니다.
- **실행되는 곳:** 작성자가 프로젝트 설명에서 말한 대로 Linux, macOS, Windows.

[소스 코드](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Windows 버전에서 바뀐 점](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## 여러분의 애플리케이션 소개 {#show-your-application}

OpenAvalon을 사용하거나 프로그램을 OpenAvalon으로 옮기고 있나요? 이 페이지에 애플리케이션을 더 추가하는 풀 리퀘스트를 환영합니다. 아직 끝나지 않은 작업도 괜찮습니다.

[설명서 리포지토리](https://github.com/lextudio/opendevelop-docs)의 [이 페이지](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md)를 편집하고 다음을 적어 주세요.

- 애플리케이션이 무엇인지와 링크
- 이전에 무엇에서 실행되었는지, OpenAvalon으로 어느 시스템에서 시험했는지
- 아직 작동하지 않는 것이 있다면 그것

보여 드릴 수 있는 그림을 `public/openavalon/showcase/`에 추가할 수 있습니다. 영어로 충분합니다. 텍스트는 저희가 중국어로 번역합니다.

풀 리퀘스트를 만들고 싶지 않으면 같은 정보를 담아 [이슈를 여세요](https://github.com/lextudio/openavalon/issues).

자신의 WPF 프로그램을 옮기려면 [WPF 또는 Windows Forms 프로그램 마이그레이션](../ui-framework/migrating.md)부터 시작하세요.
