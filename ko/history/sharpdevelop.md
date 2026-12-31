# SharpDevelop, 2000년부터 2019년까지

## .NET 미리 보기용 편집기 {#an-editor-for-a-preview-of-net}

Mike Krüger는 .NET Framework 1.0의 첫 공개 미리 보기를 시험하던 2000년 9월 11일에 SharpDevelop(#develop이라고도 씀)을 시작했습니다. 사람들이 구할 수 있는 IDE가 없었기 때문에 Mike는 컴파일러를 실행할 수 있는 편집기를 만들었습니다. 초기 버전에도 이미 구문 강조, 코드 템플릿, 프로젝트 탐색기, 구성 가능한 도구 메뉴가 있었습니다([Christoph Wille, "Happy Anniversary"][anniversary], [변경 로그][changes]).

Mike는 이후 이 프로젝트 때문에 대학 학위가 몇 년 늦어졌다고 적었습니다. 시작하고 약 반 년 뒤에 Christoph Wille가 후원을 제안하고 팀 리더가 되었습니다([Mike Krüger, 2008][kruger]). 첫 번째 C# 파서는 Andrea Krüger가 기여했습니다(Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, 1권, 16장, 중국어).

더 많은 사람이 참여했고, 프로젝트는 오스트리아 레오벤의 회사 AlphaSierraPapa와 함께 운영되었습니다. 팀은 Christian Holm, Mike Krüger, Bernhard Spuida의 책 *Dissecting a C# Application: Inside SharpDevelop*(2003)에서 프로그램을 만든 방법을 설명했습니다.

Visual Studio .NET은 2002년 2월에 나왔습니다. 정식 에디션은 비쌌고 모두가 교육용 에디션을 살 수는 없었으므로, 무료 IDE의 자리가 있었습니다. SharpDevelop은 NAnt, NUnit, NCover 같은 당시의 다른 오픈 소스 도구를 바탕으로 했으며, Visual Studio가 출시된 뒤에도 테스트 주도 개발용으로 인기를 유지했습니다(*.NET 传奇*, 1권, 16장).

Mike는 1.1에서 2.0까지의 작업이 거의 끝난 2005년에 프로젝트를 떠났습니다. 그 무렵 개발에 합류한 Daniel Grunwald([Mike Krüger, 2008][kruger])는 이후 기술 책임자가 되었습니다.

## MonoDevelop, 별개의 계열 {#monodevelop-a-separate-line}

2003년 말에 Pedro Abelleira는 편집기와 완성 엔진이 Linux에서 실행되도록 Gtk#으로 옮기기 시작했습니다. 이것이 MonoDevelop이 되었고, 이후 Todd Berman이 유지 관리했습니다([Miguel de Icaza, 2008][monodevelop]). 두 IDE는 따로 발전했으며, Mike Krüger는 2007년 4월에 MonoDevelop에 합류했습니다([Mike Krüger, 2008][kruger]).

2008년부터 MonoDevelop은 Unity와 함께 제공되는 IDE이기도 했습니다. 이후 Xamarin은 MonoDevelop 코어에 자체 비공개 소스 추가 기능을 결합하고 Windows와 OS X은 지원하되 Linux는 지원하지 않는 Xamarin Studio를 출시했습니다(*.NET 传奇*, 1권, 16장). Microsoft가 Xamarin을 인수한 뒤 Xamarin Studio는 Visual Studio for Mac이 되었습니다([Wikipedia][mdwiki]). Unity 2018.1에서는 Mac 설치 관리자에 MonoDevelop 대신 Visual Studio for Mac이 포함되었습니다([Jb Evain, 2018][evain]). Visual Studio for Mac은 2024년 8월 31일에 사용 중지되었습니다(같은 페이지 상단의 안내).

GitHub의 Microsoft MonoDevelop 리포지토리 개발은 2020년 1월 29일의 커밋으로 끝났습니다([Lex Li, 2020][mdend]). 2021년에 유지 관리 커밋 몇 개가 뒤따랐을 뿐이며, 리포지토리는 보관 처리되었습니다. 커뮤니티 프로젝트 [dotdevelop][dotdevelop]은 GTK 사용자 인터페이스를 갖추고 그 마지막 개발 커밋부터 MonoDevelop을 이어 가고 있습니다. 2023년 로드맵에는 GTK 2에서 GTK 3으로의 이전이 계획되어 있었으며, 해당 이슈는 2026년 12월에도 열려 있었습니다([dotdevelop #109][gtk3]).

따라서 오늘날에는 두 개의 별도 계열이 있습니다. dotdevelop은 MonoDevelop을, [OpenDevelop](opendevelop.md)은 SharpDevelop을 이어 갑니다. 초기 역사는 공유하지만 여러 해 동안 각자 발전해 왔습니다.

## 릴리스 {#releases}

git 기록은 코드가 Subversion에 있던 2005년 1월에 시작합니다.

| 버전 | 날짜 | 주요 변경 |
|---|---|---|
| 2.0 | 2006년 7월 | 코드 커버리지, Boo 지원, ASP.NET 템플릿 |
| 2.1 | 2007년 3월 | 여러 프레임워크 대상 지정, FxCop, WiX, 리소스 도구 모음 |
| 2.2 | 2007년 6월 | 향상된 템플릿, SharpDevelop Reports 2.2 |
| 3.0 | 2009년 2월 | C# 3.0 완성, F#과 IronPython, 다시 작성한 디버거, 병렬 빌드 |
| 3.1 | 2009년 9월 | 프로파일러; IronPython용 Windows Forms 디자이너 |
| 3.2 | 2010년 5월 | IronRuby 지원 |
| 4.0 | 2011년 1월 | WPF로 만든 새 워크벤치와 텍스트 편집기; .NET 4.0 지원; Git 추가 기능 |
| 4.1 | 2011년 9월 | NuGet, T4 템플릿, 디버거 시각화 도우미 |
| 4.2 | 2012년 5월 | .NET 4.5 지원, ASP.NET MVC 3, 코드 품질 분석 |
| 4.3 | 2013년 3월 | 이식 가능한 라이브러리, Entity Framework 마이그레이션 |
| 4.4 | 2013년 12월 | .NET 4.5.1 지원 |
| 5.0 | 2014년 10월 | NRefactory 5 기반의 새 C# 엔진; C# 전용 |
| 5.1 | 2016년 4월 | TypeScript 지원, WPF 디자이너 개선 |

[변경 로그][changes]에 모든 릴리스가 나열되어 있습니다.

연도별 git 기록의 커밋 수는 프로젝트가 얼마나 활발했는지 보여 줍니다.

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## 여기에서 나온 것 {#what-came-out-of-it}

SharpDevelop의 여러 부분은 SharpDevelop을 훨씬 넘어서 사용됩니다.

- SharpDevelop 팀이 작성한 WPF 텍스트 편집기 **AvalonEdit**([리포지토리][avalonedit])은 2008년 11월에 SharpDevelop에 추가되었습니다.
- .NET 디컴파일러 **ILSpy**는 .NET Reflector가 더 이상 무료가 아니게 된다는 발표 직후인 2011년 2월에 팀이 시작했습니다([Jeroen Wiert Pluimers, 2011][reflector]). 그 디컴파일러 엔진은 2011년 4월에 SharpDevelop에 들어갔습니다. Visual Studio 2017 15.6은 소스가 없는 정의로 이동할 때 ILSpy로 디컴파일된 소스를 보여 주었습니다([릴리스 정보][vs156]). 2026년 8월 12일의 ILSpy 11.0은 WPF 사용자 인터페이스를 Linux와 macOS에서도 실행되는 Avalonia 기반 인터페이스로 바꾸었습니다([릴리스 정보][ilspy11]).
- **NRefactory**는 SharpDevelop과 MonoDevelop에서 C# 코드를 분석했으며, 두 프로젝트의 개발자가 함께 작업했습니다(*.NET 传奇*, 1권, 16장).

워크벤치의 모든 것을 팀이 만든 것은 아닙니다. WPF 워크벤치의 도킹 라이브러리 **AvalonDock**은 Adolfo Marinucci가 만들었고, SharpDevelop은 Adolfo Marinucci의 라이선스에 따라 사본을 보관했습니다([라이선스][avalondock-license]).

## 라이선스 {#the-license}

SharpDevelop은 처음에 GPL이었습니다. 2005년 12월 18일에 LGPL로([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), 2014년 1월 25일에 MIT License로([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)) 바뀌었습니다. OpenDevelop도 MIT License입니다.

## 개발의 종료 {#the-end-of-development}

2016년 4월의 버전 5.1이 마지막 릴리스였습니다. 2017년 9월에 Daniel Grunwald는 프로젝트가 더 이상 개발되지 않는다고 [확인했습니다][end]. C# 7과 .NET Core를 지원하려면 최소 2인년이 필요했는데, 취미 프로젝트로는 너무 큰 일이었습니다. 소스에는 2019년 10월에 `v5.1-archival` 태그가 붙었고, [리포지토리][repo]는 2020년 10월 16일에 보관 처리되었습니다.

MIT License는 누구나 코드를 변경하고 배포할 수 있게 해 주지만, 유지 관리할 시간이 있는 사람을 데려오지는 않습니다. ILSpy와 AvalonEdit처럼 자체 사용자와 유지 관리자가 있는 부분은 계속되었고, IDE 전체는 멈추었습니다.

## 팀 {#the-team}

최종 버전의 README에는 다음 이름이 있습니다.

- Mike Krüger, 창립자
- Daniel Grunwald, 기술 책임자
- Matt Ward
- Siegfried Pammer
- David Srbecky, 디버거
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, 프로젝트 관리
- Bernhard Spuida

더 많은 사람이 기여했으며, [리포지토리][repo]에 전체 기록이 있습니다. OpenDevelop은 그 기록을 git에 보존하고, 라이선스에는 "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" 고지가 유지됩니다([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
