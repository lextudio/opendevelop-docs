---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon: 익숙한 WPF, 더 많은 가능성'
titleTemplate: false
description: 데스크톱, 모바일, 웹에서 익숙한 WPF 프로그래밍 모델로 .NET 애플리케이션을 빌드합니다.
hero:
  name: OpenAvalon
  text: 익숙한 WPF. 더 많은 가능성.
  tagline: 데스크톱, 모바일, 웹을 아우르는 하나의 익숙한 프로그래밍 모델. LeXtudio가 유지 관리하는 WPF와 Windows Forms의 오픈 소스 배포판입니다.
  image:
    src: /openavalon/mark.svg
    alt: OpenAvalon 마크
  actions:
    - theme: brand
      text: 패키지 받기
      link: /ko/ui-framework/use-openavalon
    - theme: alt
      text: 소스 살펴보기
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: OpenAvalon 만나보기
      link: /ko/openavalon/introducing
features:
  - title: 익숙한 WPF
    details: 익숙한 .NET 애플리케이션 모델에서 XAML, 컨트롤, 레이아웃, 스타일, 데이터 바인딩을 사용합니다.
  - title: 여러 플랫폼에서
    details: 조율된 패키지 집합으로 Windows, macOS, Linux, iOS, Android, WebAssembly를 살펴보세요.
  - title: 빌드 시 XAML
    details: XAML 소스 생성기는 빌드 시에 코드를 만들며 형식화된 바인딩 경로를 제공합니다.
  - title: NativeAOT
    details: 지원되는 애플리케이션 경로를 미리 컴파일하고 네이티브 배포를 살펴보세요.
  - title: 실제 애플리케이션을 위해 만들었습니다
    details: OpenDevelop은 OpenAvalon을 사용해 WPF 기반 IDE를 Windows, macOS, Linux에서 제공합니다.
    link: /ko/openavalon/showcase
    linkText: 쇼케이스 보기
  - title: 열린 개발
    details: OpenAvalon은 Microsoft의 오픈 소스 WPF 및 Windows Forms와 LibreWPF, LibreWinForms, ProGPU를 기반으로 합니다. LeXtudio가 유지 관리하며 자체 설계 작업과 패치를 더합니다.
---

## 쇼케이스 {#showcase}

**OpenDevelop**은 시각적 디자이너, 디버거, 터미널을 갖춘 C# 및 .NET용 완전한 IDE입니다. Windows에서만 실행되던 SharpDevelop에서 발전했습니다. OpenAvalon으로 Windows, macOS, Linux에서 실행됩니다.

[![WPF 디자이너가 있는 OpenDevelop](../../manual/images/designer.png)](/ko/openavalon/showcase#opendevelop)

.NET Framework용 2014년 WPF 프로그램인 **Rehosted Workflow Designer**도 이제 Linux와 macOS에서 실행됩니다.

[![순서도의 중단점에서 멈춘 Rehosted Workflow Designer](/openavalon/showcase/rehosted-workflow-designer.png)](/ko/openavalon/showcase#rehosted-workflow-designer)

*그림: Andrei Oros.*

[이 애플리케이션들에 대해 더 보기](/ko/openavalon/showcase)

## 살펴보기 시작 {#start-exploring}

OpenAvalon 패키지는 nuget.org의 미리 보기 릴리스입니다. 기능과 애플리케이션 호환성은 플랫폼마다 다릅니다. 배포 대상을 고르기 전에 [패키지 가이드](/ko/ui-framework/use-openavalon)부터 시작하고, [소개](/ko/openavalon/introducing)를 읽고, [샘플](https://github.com/lextudio/openavalon/tree/main/samples)을 둘러보고, [플랫폼 세부 정보](/ko/ui-framework/openavalon)를 확인하세요.

## 하나의 뷰, 여러 곳 {#one-view-many-places}

OpenAvalon은 WPF 애플리케이션 모델을 하나의 데스크톱 너머로 확장합니다. SDK는 프레임워크, 네이티브 플랫폼 호스트, 그래픽 구성 요소를 조율된 릴리스로 묶습니다. [샘플 애플리케이션 살펴보기](https://github.com/lextudio/openavalon/tree/main/samples).

![macOS, iOS, Android, 웹에서 실행되는 OpenAvalon 웰니스 쇼케이스](/openavalon/poster-preview184.png)

이전 OpenAvalon 미리 보기의 같은 웰니스 쇼케이스를 캡처한 것입니다. 브라우저 이미지는 WebGPU를 사용합니다. 대시보드는 데모 데이터를 사용하며 의학적 조언을 제공하지 않습니다. 크로스 플랫폼 XsgApp 샘플을 바탕으로 했습니다.

OpenAvalon은 Microsoft와 제휴하거나 Microsoft의 보증을 받지 않습니다.
