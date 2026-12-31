# 확장성

[OpenDevelop](https://github.com/lextudio/OpenDevelop) 추가 기능을 작성하는 API인 `OpenDevelop.Extensibility`의 문서와 샘플입니다.

API는 전체가 비동기이며, 확장은 기본적으로 자체 프로세스에서 실행되므로 IDE를 비정상 종료시키거나 멈추게 할 수 없습니다. 설계는 Microsoft의 VisualStudio.Extensibility 모델을 따르지만 별개의 API입니다. 차이점은 [Visual Studio에서 넘어오기](from-visual-studio.md)에서 설명합니다.

API는 OpenDevelop 6.0.0부터 사용할 수 있습니다. 이 버전은 SharpDevelop에서 물려받은 AddIn 트리 API(`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` 등)도 사용 중단 처리합니다. 그런 추가 기능이 있다면 [AddIn 트리 API에서 옮겨오기](from-addin-tree.md)를 읽으세요.

## 가이드 {#guides}

### 자습서 {#tutorial}

- [시작하기](getting-started.md): 첫 번째 확장을 만들고 실행하고 디버그합니다.

### 방법 가이드 {#how-to-guides}

- [명령](commands.md): 메뉴, 도구 모음, 바로 가기 키, 컨텍스트.
- [솔루션과 프로젝트](projects.md): 솔루션을 읽고 변경하고 빌드하고 실행합니다.
- [편집기와 문서](editor.md): 텍스트를 읽고 변경합니다.
- [도구 창과 대화 상자](tool-windows.md): 자체 사용자 인터페이스를 표시합니다.
- [설정](settings.md): OpenDevelop이 저장하고 표시해 주는 옵션입니다.
- [패키징과 게시](publishing.md): `.odaddin` 패키지를 릴리스합니다.
- [AddIn 트리 API에서 옮겨오기](from-addin-tree.md): 기존 SharpDevelop 또는 OpenDevelop 추가 기능을 이식합니다.
- [Visual Studio에서 넘어오기](from-visual-studio.md): 이름과 차이점.

### 설명 {#explanation}

- [확장의 작동 방식](concepts.md): 기여, 프로세스, 스냅숏, 제약 조건.

### 참조 {#reference}

[API 참조](../../extensibility/reference/README.md)에는 모든 public 형식이 나열되어 있습니다. 언어 서버, 디버거 시각화 도우미, 편집기 여백, CodeLens, 사용자 지정 편집기, 프로젝트 쿼리처럼 아직 가이드가 없는 영역도 다룹니다.

## 샘플 {#samples}

| 샘플 | 보여 주는 내용 |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | 도구 메뉴의 명령, 프롬프트, 설정 |
| [InsertGuid](../../extensibility/samples/InsertGuid) | 활성 문서 편집, 바로 가기 키, 활성화 제약 조건 |
| [WordCount](../../extensibility/samples/WordCount) | 데이터 컨텍스트와 단추가 있는 도구 창 |

.NET 11 SDK와 설치된 OpenDevelop을 대상으로 빌드합니다.

```bash
dotnet build extensibility/samples/Samples.slnx
```

OpenDevelop이 기본 위치에 없으면 먼저 `OPENDEVELOP_APP_PATH`를 실행 파일 경로로 설정하세요.
