# Keystone Shell: OpenDevelop 호스트를 기반으로 만든 제품 {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell은 OpenDevelop을 잘라 내어 독립 실행형 제품으로 만드는 실험입니다. 제품은 OpenDevelop 창과 추가 기능 로더에 자체 이름과 아이콘, 필요한 IDE 부분만, 그리고 하나 이상의 확장을 갖춘 것입니다. Visual Studio의 격리 셸(isolated shell)에도 같은 아이디어가 있었습니다. "Keystone Shell"은 Keystone과 마찬가지로 코드명입니다.

이 페이지는 작동 방식과 그 이유를 설명합니다. 아직 SDK가 없으므로 제품을 만드는 방법은 설명하지 않습니다.

::: warning 상태
이 표준은 초안이며 6.x 동안은 실험 단계입니다. 제품 세 가지([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md), [OpenProbe](../tools/openprobe.md))가 있으며, Apple Silicon의 macOS에서 로컬로만 빌드하고 시험했습니다. 내려받을 수 있는 것은 없으며, Windows와 Linux는 시험하지 않았습니다.
:::

## 아이디어 {#the-idea}

OpenDevelop이 하는 일 중 일부는 IDE 없이도 유용합니다. 컨테이너 관리, 컴파일된 라이브러리 읽기, 프로그램 프로파일링 등입니다. 각각 별도의 앱을 작성하는 대신, 그 일을 하는 확장은 IDE가 로드하는 것과 동일합니다. 제품은 이름, 아이콘, 목록만 더합니다.

여기에서 네 가지 규칙이 나옵니다.

- **확장 하나, 두 곳의 집.** 제품에는 기능 코드가 없습니다. 기능은 IDE에서도 수정 없이 로드되는 확장에 있으며, 확장은 어느 제품에서 실행되는지 묻지 않습니다. 어떤 기능이 있는지만 묻습니다.
- **Keystone 전용.** 제품의 확장은 [Keystone API](concepts.md)만 사용합니다. 이전 추가 기능 시스템은 호스트의 내부를 노출하므로, 그 위에 표준을 세우면 내부가 고정되어 버립니다.
- **선택적 부분.** 제품은 나열한 호스트 창만 표시합니다. 이후 호스트가 추가한 부분은 기존 제품에서는 꺼져 있으므로, 호스트를 업데이트해도 메뉴가 추가되는 일이 없습니다.
- **공유 상태 없음.** 제품은 자체 설정 폴더, 자체 단일 인스턴스 식별자, 자체 임시 폴더, 자체 macOS 번들 식별자를 가집니다. OpenDevelop의 설정을 읽거나 쓰지 않으므로 둘을 나란히 실행할 수 있습니다.

## 제품이란 {#what-a-product-is}

제품은 애플리케이션 루트에 `product.json` 파일이 있는 폴더입니다. 호스트는 시작 화면을 포함한 다른 어떤 것보다 먼저 이 파일을 읽습니다. 파일이 없으면 호스트는 OpenDevelop입니다.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id`는 역방향 DNS 이름입니다. 설정 폴더, 단일 인스턴스 식별자, 번들 식별자가 여기에서 파생되므로 절대 바뀌지 않습니다.
- `name`, `version`, `publisher`, `icon`은 제목 표시줄, macOS 메뉴, 메시지 상자, 정보 상자에 사용됩니다. 대체 이름은 없으므로 이름이 없는 제품은 빌드되지 않습니다.
- `extensions`에는 로드할 확장만 정확히 나열합니다. 폴더의 다른 것은 무시됩니다.
- `workspace`는 제품이 열 수 있는 가장 큰 작업 영역입니다. `none`, `folder`, `solution` 중 하나입니다. 호스트는 아직 `solution`을 받아들이지 않습니다.
- `updates`는 선택 사항입니다. 없으면 제품은 업데이트를 확인하지 않으며, OpenDevelop의 피드를 사용하는 일도 없습니다.

## 부분 {#parts}

부분(part)은 호스트 자체 창의 이름 붙은 조각입니다. 제품은 메뉴 경로나 클래스 이름이 아니라 부분을 지정하므로, 호스트는 메뉴와 패널을 자유롭게 옮길 수 있습니다. 첫 번째 버전에는 다음이 있습니다.

| 부분 | 추가하는 것 |
|---|---|
| (항상) | 창, 상태 표시줄, 그리고 파일 > 종료, 보기, 창, 도움말 > 정보 메뉴 |
| `options` | 도구 > 옵션 |
| `themes` | 테마 선택. 없으면 제품은 시스템을 따릅니다 |
| `terminal` | 터미널 패널 |
| `output` | 출력 패널 |
| `editor` | 텍스트 문서와 편집, 형식, 검색 메뉴 |
| `folders` | 폴더 열기, 폴더 보기, 작업 영역 신뢰. `editor` 필요 |
| `decompiler` | ILSpy 추가 기능의 어셈블리 브라우저와 디컴파일러, ILSpy 자체 메뉴 항목 포함. `editor` 필요 |

`properties`, `errors`, `projects`, `debugger`도 표준에 이름이 있지만 호스트가 아직 구현하지 않았습니다. 호스트가 모르는 이름이 있으면 메시지와 함께 시작이 중단됩니다.

항목이 없는 메뉴는 표시되지 않습니다. 나열한 확장이 항목을 추가한 메뉴는, OpenProbe의 분석처럼 제품에 원래 없는 호스트의 메뉴라도 표시됩니다.

## 호스트가 로드하는 것 {#what-the-host-loads}

호스트는 나열한 부분과 나열한 확장 뒤에 있는 추가 기능만 로드합니다. 호스트 자체에 속하는 추가 기능 세 개는 부분에 따라 필터링됩니다. 확장이 무엇을 추가하는지는 확장이 알아서 할 일입니다.

확장은 제품이 제외한 부분에 속한 추가 기능에 의존할 수 있습니다. 예를 들어 프로파일러는 **선택한 테스트 프로파일링** 명령을 위해 단위 테스트 추가 기능에 의존합니다. 그러면 호스트는 그 추가 기능 없이 확장을 로드하고 참조를 뺍니다. 이를 면제된 의존성(waived dependency)이라고 합니다. 없는 부분이 필요한 명령은 숨겨야 합니다.

## 부분 요청하기 {#asking-for-a-part}

없는 부분을 사용하는 확장은 그 부분의 이름을 알려 주는 `ExtensibilityUnavailableException`을 받습니다. 아무 말 없이 아무것도 하지 않는 경우는 없습니다. 해당 부분이 없는 제품에서 명령을 숨기려면 활성화 제약 조건을 사용합니다.

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

이 제약 조건은 제품에서 제외한 부분을 나열하는 컨텍스트 값 `Shell.AbsentParts`를 읽습니다. IDE에는 모든 부분이 있으므로 명령은 전처럼 표시됩니다. `ShellPart`는 OpenDevelop 고유의 API로 Visual Studio의 확장성 모델에는 대응하는 것이 없으므로, 실험적이며 진단 `ODEXT003`이 붙습니다.

## 크기가 큰 이유 {#why-they-are-big}

지금까지 빌드한 제품은 압축을 풀면 180~200 MB, 압축하면 약 50 MB입니다. 그중 약 24 MB는 제품에 포함된 .NET 런타임입니다. OpenDevelop 자체는 922 MB입니다.

| 앱 | 부분 | 압축 해제 | 압축 |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes`, 그리고 프로파일러 | 180 MB | 48 MB |

이는 호스트의 Debug 빌드로 만든 macOS Apple Silicon 빌드입니다. 절약분의 대부분은 아예 로드되지 않는 것에서 나옵니다. .NET은 어셈블리를 사용하는 메서드가 컴파일될 때만 로드하므로, 프로젝트가 없는 호스트는 어떤 시작 경로도 건드리지 않는 한 Roslyn, MSBuild, NuGet이 필요 없습니다. 어셈블리 안의 것은 전혀 잘라 내지 않습니다. 호스트는 매니페스트와 XAML의 이름으로 형식을 찾으므로 IL 링커와 Native AOT는 적용되지 않습니다.

## 아직 하지 않은 것 {#what-is-not-done}

- Windows와 Linux. 패키징 스크립트는 이를 위해 작성했지만 거기에서 실행해 보지 않았습니다.
- 제품용 SDK: 빌드 검사, F5, 패키징, 적합성 검사가 있는 프로젝트 형식. 현재 제품은 OpenDevelop 리포지토리의 스크립트로 패키징합니다.
- 표준에 이름만 있는 부분.
- 제품을 빌드하는 릴리스는 없으며 스키마도 확정되지 않았습니다. 두 번째의 다른 제품을 이 위에서 빌드한 뒤에 확정할 것입니다.

## 참고 항목 {#see-also}

- [확장의 작동 방식](concepts.md)
- [독립 실행형 도구](../tools/README.md): 세 제품이 하는 일.
- 설계 문서인 OpenDevelop 리포지토리의 [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md). 이 문서가 권위 있는 원문입니다.
