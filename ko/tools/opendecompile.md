# OpenDecompile {#opendecompile}

OpenDecompile은 .NET 어셈블리를 열어 C#으로 보여 줍니다. IDE 없이 단독으로 실행되는 OpenDevelop의 ILSpy 추가 기능입니다. 어떤 상태인지 먼저 [독립 실행형 도구](README.md)를 읽어 보세요. Apple Silicon의 macOS에서만 빌드하고 시험했으며 아직 다운로드할 수 있는 것은 없습니다. 아이콘은 MIT 라이선스인 [Project Roma](https://github.com/lextudio/project-roma)에서 왔습니다.

## 할 수 있는 일 {#what-you-can-do}

- 어셈블리를 열고 **어셈블리** 패널에서 살펴봅니다.
- **검색** 패널에서 검색하고, **분석** 패널에서 사용 위치를 찾습니다.
- 편집기에서 디컴파일된 코드를 읽습니다.
- ILSpy의 **파일**, **보기**, **창** 메뉴를 사용합니다.
- 인터페이스 언어를 선택합니다. IDE처럼 시스템을 따르며 같은 언어를 제공합니다.

ILSpy처럼 작동합니다. 어셈블리는 자체 패널의 트리입니다. IDE에서는 대신 프로젝트이지만 기능은 같습니다. [OpenDevelop을 ILSpy 대체품으로 사용하기](../manual/ilspy.md)에 설명되어 있습니다.

## 없는 것 {#what-it-does-not-have}

프로젝트, 빌드, 디버거가 없습니다. 텍스트 편집기는 코드를 보여 주는 용도로만 있습니다.

## 시험하지 않음 {#not-tried}

- Windows와 Linux.
- [그 페이지](../manual/ilspy.md#not-tried)에 시험하지 않음으로 나열된 모든 것.
