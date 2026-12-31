# 개인정보 보호

이 페이지는 LeXtudio Inc.가 운영하는 웹사이트 [opendevelop.net](https://opendevelop.net)에 관한 것입니다. 설치하는 OpenDevelop 프로그램에 관한 것이 아닙니다. 마지막 변경일: 2026년 12월 26일.

## Google Analytics는 동의하는 경우에만 {#google-analytics-only-if-you-accept}

페이지를 개선하기 위해 어떤 페이지가 읽히는지 알고 싶습니다. 사이트는 Google Tag Manager를 통해 Google Analytics를 사용하지만, **허용**을 선택한 뒤에만 사용합니다. 그 전과 **거부**를 선택한 경우, 브라우저는 이 사이트 때문에 Google에 연결하지 않으며 사이트는 쿠키를 설정하지 않습니다.

동의하면:

- Google은 여는 페이지, 스크롤한 정도, 선택한 링크와 다운로드를 브라우저와 장치의 종류, 대략적인 위치, IP 주소와 함께 받습니다.
- 브라우저는 `_ga`와 `_ga_4NTTFFSEWG` 쿠키를 최대 2년간 저장합니다. 같은 브라우저의 방문을 식별합니다.
- Google은 미국과 다른 나라에서 데이터를 처리할 수 있습니다. [Google이 이 데이터를 사용하는 방법](https://policies.google.com/technologies/partner-sites)을 참조하세요.

저희는 이름이 아니라 통계를 봅니다.

## 선택 변경 {#change-your-choice}

언제든지 선택을 바꿀 수 있습니다: <CookieSettings />. 허용한 뒤 **거부**를 선택하면 사이트가 Google Analytics를 중지하고 쿠키를 삭제합니다.

브라우저는 선택을 로컬 저장소에 기억합니다. 저희에게 전송되지 않습니다. 브라우저에서 이 사이트의 데이터를 삭제하면 사이트가 다시 묻습니다.

## Cloudflare {#cloudflare}

Cloudflare가 이 사이트를 전달합니다. 모든 웹 서버처럼 IP 주소와 요청한 페이지의 주소를 받습니다. [Cloudflare의 개인정보 처리방침](https://www.cloudflare.com/privacypolicy/)을 참조하세요.

## 브라우저의 OpenDevelop {#opendevelop-in-the-browser}

웹 버전은 [ide.opendevelop.net](https://ide.opendevelop.net/)에서 브라우저 안에서 실행됩니다. IDE는 브라우저에서 작동하며 코드를 저희에게 보내지 않습니다. GitHub에서 Git을 사용할 때만 복제하고 푸시하는 것이 저희 서버를 거칩니다. 이 절은 그 주소에만 해당합니다. [다른 사람의 서버](manual/web-server.md)에서 웹 버전을 사용하면 운영하는 사람에게 문의하세요.

- 파일, 설정, 복원한 패키지는 이 브라우저의 해당 주소용 저장소에 남습니다. 컴퓨터의 폴더를 열면, 브라우저가 묻고 난 뒤 OpenDevelop이 그 안의 파일을 읽고 바꿉니다.
- 문서에 저장하지 않은 변경이 있는 동안, 브라우저는 열린 솔루션과 파일의 이름, 커서 위치와 함께 텍스트의 사본을 같은 저장소에 보관합니다. 문서를 저장하거나 닫으면 사본은 사라집니다. 충돌 후 되돌릴 수 없었던 텍스트는 삭제할 때까지 남습니다.
- Cloudflare는 이 사이트처럼 페이지를 전달합니다.
- 복제, 풀, 푸시할 때 브라우저는 Git의 요청을 ide.opendevelop.net으로 보내고, Cloudflare에서 실행되는 작은 프로그램이 이를 GitHub로 전달합니다. GitHub는 다른 사이트의 페이지에 직접 응답하지 않습니다. 리포지토리 이름, 내용, 로그인이 그 프로그램을 거칩니다. 프로그램 자체에는 이를 저장하거나 기록하는 코드가 없습니다. 다만 Cloudflare에서 실행되며, Cloudflare는 IP 주소와 리포지토리 이름이 포함된 요청 기록을 보관할 수 있습니다. [Cloudflare의 개인정보 처리방침](https://www.cloudflare.com/privacypolicy/)을 참조하세요. [코드](https://github.com/lextudio/opendevelop-web/blob/master/server.js)를 읽을 수 있습니다.
- GitHub의 자체 페이지에서 GitHub App **OpenDevelop Web**으로 로그인하므로 저희는 암호를 절대 받지 않습니다. GitHub는 최대 8시간짜리 키를 페이지에 줍니다. 페이지의 메모리에만 있으며 페이지를 닫거나 새로 고치면 사라집니다. GitHub 설정에서 언제든 권한을 회수할 수 있습니다. [GitHub의 개인정보 보호 정책](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement)을 참조하세요.
- 로그인한 뒤 브라우저는 이름, 사진, 리포지토리 목록을 GitHub에서 직접 받습니다.
- Git을 사용하지 않으면 로그인이 필요 없으며 이 중 어떤 일도 일어나지 않습니다.
- 패키지를 복원하거나 검색할 때 브라우저는 nuget.org와 추가한 다른 패키지 소스에 연결합니다. 이들은 IP 주소와 패키지 이름을 받습니다. nuget.org에 대해서는 [Microsoft의 개인정보처리방침](https://go.microsoft.com/fwlink/?LinkId=521839)을 참조하세요.
- 실행하는 프로그램은 스스로 다른 서버에 연결할 수 있습니다.
- 웹 버전에는 Google Analytics가 없습니다. opendevelop.net에서 동의했다면 브라우저가 두 쿠키를 ide.opendevelop.net에도 보내지만, 저희는 거기에서 사용하지 않습니다.

모두 삭제하려면 브라우저에서 ide.opendevelop.net의 데이터를 삭제하세요. 컴퓨터 폴더의 파일은 남습니다.

## 문의 {#questions}

[lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues)에 이슈를 여세요. 이슈는 공개되므로 개인정보를 적지 마세요.
