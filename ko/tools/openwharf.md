# OpenWharf {#openwharf}

OpenWharf는 컨테이너를 관리합니다. IDE 없이 단독으로 실행되는 OpenDevelop의 컨테이너 관리자 추가 기능입니다. 어떤 상태인지 먼저 [독립 실행형 도구](README.md)를 읽어 보세요. Apple Silicon의 macOS에서만 빌드하고 시험했으며 아직 다운로드할 수 있는 것은 없습니다.

## 할 수 있는 일 {#what-you-can-do}

- 컨테이너, 이미지, 볼륨, 네트워크를 보고 관리합니다.
- 사용하는 공간을 확인하고 더 이상 필요 없는 것을 정리합니다.
- Dockerfile과 Compose 파일이 있는 폴더를 열고 코드 편집기에서 편집합니다. 편집기는 [IDE](../manual/dockerfile.md#which-files)와 같은 파일 이름을 받습니다.
- Dockerfile이나 Compose 파일의 줄에서 거기에 지정된 이미지와 컨테이너로 따라갑니다. 줄 위의 CodeLens로 합니다.

## 없는 것 {#what-it-does-not-have}

OpenWharf는 이 작업에 필요한 창만 보여 줍니다. 편집기, 폴더 뷰, 터미널, 옵션, 테마입니다. 프로젝트, 빌드, 디버거가 없습니다.

## 시험하지 않음 {#not-tried}

- Windows와 Linux.
- 제가 사용한 것이 아닌 컨테이너 엔진에서의 동작. 이 페이지는 아직 요구 사항을 명시하지 않습니다.

## 참고 항목 {#see-also}

- [Dockerfile 강조 표시와 완성](../manual/dockerfile.md): IDE 안의 같은 편집기 지원.
