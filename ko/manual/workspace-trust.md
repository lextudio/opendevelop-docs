# OpenDevelop이 폴더를 신뢰하는지 묻는 이유

처음 보는 폴더의 솔루션을 열면 OpenDevelop은 그 폴더를 신뢰하는지 묻습니다. 이 페이지는 그 이유를 설명합니다. 답하는 방법은 [첫 번째 프로젝트](first-project.md#open-a-project-you-already-have)에 있습니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Open a project you already have](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## 프로젝트를 여는 것만으로 코드가 실행될 수 있습니다 {#opening-a-project-can-run-its-code}

솔루션은 텍스트 이상입니다. IDE가 솔루션으로 하는 여러 작업은 솔루션과 함께 온 코드를 실행합니다.

| 작업 | 폴더의 코드를 실행하는 이유 |
|---|---|
| 복원 및 빌드 | MSBuild가 프로젝트 파일이 지정한 대상과 작업을 실행합니다 |
| 코드 분석 | Roslyn 분석기와 소스 생성기가 IDE에 로드됩니다 |
| 실행, 디버그, 테스트 | 프로그램과 테스트가 시작됩니다 |
| 디자이너 | 디자인 뷰가 프로젝트의 어셈블리를 로드하고 컨트롤의 생성자를 실행합니다 |
| 언어 서비스 | 완성과 오류에는 참조가 필요하며, 이는 언어 호스트를 시작합니다 |
| 터미널 | 셸이 폴더에서 시작합니다 |

따라서 출처를 알 수 없는 폴더는 이 중 하나가 시작되자마자 컴퓨터에서 무엇이든 할 수 있습니다.

## 제한 모드 {#restricted-mode}

폴더를 신뢰하지 않으면 OpenDevelop은 솔루션을 제한 모드로 엽니다. 위의 작업은 아무것도 실행되지 않습니다. 문법 색만으로 파일을 읽고 편집할 수 있으며, 아무것도 빌드되거나 시작되지 않습니다. 터미널은 상태 표시줄에 그렇게 알립니다. **패키지 복원**과 **디버거 없이 실행**도 신뢰를 확인합니다.

신뢰 결정은 폴더와 그 아래의 모든 것에 적용됩니다. OpenDevelop은 드라이브 전체나 사용자 폴더는 신뢰할 수 없게 합니다. 범위가 너무 넓기 때문입니다.
