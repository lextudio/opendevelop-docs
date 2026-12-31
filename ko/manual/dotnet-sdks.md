# .NET 런타임과 .NET SDK

OpenDevelop은 .NET을 두 가지 별개의 역할로 사용합니다. 이 페이지는 문제가 어느 설치에서 오는지 알 수 있도록 이를 설명합니다. SDK를 선택하려면 [OpenDevelop 설치](installation.md#choose-the-net-sdk)를 참조하세요.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Open a project you already have](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## 런타임은 IDE를 실행합니다 {#the-runtime-runs-the-ide}

OpenDevelop 자체가 .NET 프로그램입니다. .NET 11 런타임이 필요하며, 시작할 때 그 런타임을 고릅니다. 이 선택은 IDE가 어떻게 실행되는지만 정합니다. 프로젝트가 어떻게 빌드되는지는 정하지 않습니다.

## SDK는 프로젝트를 빌드합니다 {#the-sdk-builds-your-projects}

복원, 빌드, 실행, 디버그, 테스트는 **도구 > 옵션 > 일반 > .NET SDK**에서 선택한 SDK를 사용합니다. 선택하지 않았으면 OpenDevelop은 자신이 시작한 .NET 설치의 SDK를 사용합니다.

빌드가 실패해도 OpenDevelop은 다른 SDK를 찾지 않습니다. 프로젝트에 더 새로운 SDK가 필요하면 옵션에서 선택하세요. 선택은 그곳에서만 합니다. `DOTNET_ROOT` 같은 환경 변수도 이를 재정의하지 않습니다.

## 두 가지를 분리하는 이유 {#why-the-two-are-kept-apart}

하나의 빌드는 처음부터 끝까지 하나의 SDK를 사용합니다. 한 빌드에 두 설치의 부분이 섞이면 MSBuild가 `MSB4018`이나 `MSB4216`처럼 원인과 동떨어진 오류로 실패할 수 있습니다. 빌드를 선택한 SDK로 한정하면 이를 피할 수 있고, OpenDevelop의 빌드가 같은 SDK의 `dotnet build`처럼 동작합니다.
