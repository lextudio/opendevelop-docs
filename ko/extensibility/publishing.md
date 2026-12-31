# 패키징과 게시

확장은 GitHub Releases에 `.odaddin` 파일로 게시합니다. 등록도 중앙 승인도 없습니다.

확장에는 OpenDevelop 6.0.0 이상이 필요하므로, README와 릴리스 정보에 이를 명시하세요.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an add-in](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## 패키지 만들기 {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

결과물은 `bin/odaddin/<project name>.odaddin`입니다. 버전은 매니페스트에 자동으로 기록됩니다. 버전은 `1.2.3`이나 `1.2.3-rc.1` 같은 [유의적 버전](https://semver.org/)이어야 합니다.

패키지를 시험하려면 추가 기능 관리자에서 **보관 파일에서 설치...**를 선택합니다.

## 게시하기 {#publish-it}

**공개** GitHub 리포지토리에 릴리스를 만듭니다. 태그는 `v` 다음에 패키지 버전입니다.

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- 태그와 패키지의 버전이 일치해야 합니다. 그렇지 않으면 OpenDevelop이 설치하지 않습니다.
- 모든 릴리스에서 파일 이름을 같게 유지하세요. OpenDevelop은 이 이름으로 확장을 인식합니다.
- 하나의 릴리스에 여러 확장을 담을 수 있습니다. 그러면 모두 같은 버전을 공유합니다.
- 테스트 버전은 시험판(pre-release)으로 표시하세요. OpenDevelop의 정식 릴리스에서는 추가 기능 관리자에서 **시험판 보기**를 선택한 경우에만 표시됩니다.

## 사용자가 설치하는 방법 {#how-users-install-it}

사용자는 **도구 > 옵션 > 추가 기능 > 신뢰하는 리포지토리**에 여러분의 리포지토리를 `owner/repo` 형식으로 추가합니다. 그러면 추가 기능 관리자가 여러분의 확장과 업데이트를 제공합니다. 확장은 별도 프로세스에서 실행되더라도 사용자의 모든 권한으로 실행되므로, 여러분을 신뢰할 수 있는 이유를 사용자에게 알려 주세요.

## 기타 게시 방법 {#other-ways-to-publish}

MIT License로 제공하는 유용한 확장은 기본적으로 신뢰되는 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)에 제안할 수 있습니다. [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose)의 "New add-in proposal" 이슈로 제안하세요. 승인은 보장되지 않습니다. 각 방법의 비교는 [OpenDevelop 기여 가이드](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md)에 있습니다.
