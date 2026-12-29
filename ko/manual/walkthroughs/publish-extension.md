<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 추가 기능 게시하기

추가 기능을 패키지로 만들어 테스트하고 다른 사람이 GitHub에서 설치할 수 있게 합니다.

IDE의 따라 하기 **추가 기능 게시하기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 추가 기능 열기 {#open}

작동하는 추가 기능의 솔루션을 엽니다. "간단한 추가 기능 만들기" 따라 하기에서 작성 방법을 보여 줍니다.

## 2. 패키지로 만들기 {#pack}

프로젝트를 마우스 오른쪽 단추로 클릭하고 "터미널에서 열기"를 선택한 다음 이 명령을 입력합니다:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

이제 bin/odaddin 폴더에 프로젝트 이름과 .odaddin 확장명을 가진 파일이 있습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 3. 패키지 테스트하기 {#test}

"도구 > 추가 기능 관리자"를 열고 "보관 파일에서 설치"를 선택한 다음 파일을 고릅니다. OpenDevelop을 다시 시작하고 사용자와 똑같이 추가 기능을 사용해 봅니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. GitHub에 게시하기 {#release}

코드를 GitHub 공개 리포지토리에 넣습니다. 그곳에서 v1.0.0 태그로 릴리스를 만들고 웹 사이트나 GitHub CLI로 파일을 첨부합니다:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

태그는 패키지의 버전과 일치해야 합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 5. 설치 방법 알리기 {#users}

사용자는 "도구 > 옵션 > 추가 기능 > 신뢰하는 리포지토리"에 리포지토리를 owner/name 형식으로 입력합니다. 그러면 추가 기능 관리자에 추가 기능과 업데이트가 표시됩니다. 추가 기능은 사용자의 모든 권한을 가지므로 만든 사람이 누구인지 밝히세요.

그런 다음 이 단계를 완료로 표시하세요.

## 6. 계속 배우기 {#more}

가이드에는 버전 규칙과 다른 게시 방법이 나와 있습니다.

[가이드 열기](../../../extensibility/publishing.md)

## 더 읽을거리 {#read-more}

- [AddIns](../../../manual/addins.md)
