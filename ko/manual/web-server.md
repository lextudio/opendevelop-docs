---
description: OpenDevelop 웹 버전을 자신의 주소에서 제공합니다. Cloudflare에 배포하는 방법, 다른 서버가 보내야 하는 것, 업데이트 방법.
---

# 웹 버전을 자신의 서버에 올리기

[ide.opendevelop.net](web.md)은 저희가 게시할 때 새 버전을 받습니다. 언제 바뀔지 직접 정하려면 자신의 주소에서 웹 버전을 제공하세요. 웹 버전은 [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web) 리포지토리에 있는 완성된 파일의 폴더입니다. IDE는 방문자의 브라우저에서 실행되므로 서버에는 .NET도 데이터베이스도 필요 없습니다. [Git](web.md#git)만 서버에 작은 프로그램이 필요하며, Cloudflare용으로 준비되어 있습니다.

## 먼저 주소 정하기 {#choose-the-address-first}

- `ide.example.com`처럼 전용 호스트 이름을 정하고 파일을 루트에 두세요. 사용자가 실행하는 프로그램은 IDE와 같은 주소를 가지므로, 거기에 다른 사이트를 두지 마세요.
- 다른 사람이 사용하기 전에 최종 이름을 정하세요. 브라우저는 사용자의 프로젝트와 설정을 한 주소에 대해 보관하므로, 다른 주소로 옮겨지지 않습니다.
- 브라우저가 신뢰하는 인증서를 사용한 HTTPS가 필요합니다. 자신의 컴퓨터에서 시험하는 `http://localhost`만 인증서 없이 작동합니다.

## Cloudflare에 배포 {#deploy-to-cloudflare}

1. 리포지토리를 포크합니다.
2. `wrangler.jsonc`에서 `routes`를 자신의 주소로 바꾸거나, 제거해서 Cloudflare가 주는 주소를 사용합니다.
3. Cloudflare 대시보드에서 리포지토리로 Worker를 만듭니다. 이름은 `opendevelop-web`, 빌드 명령 없음, 배포 명령은 `npx wrangler deploy`입니다.

그러면 푸시할 때마다 `site` 폴더가 배포됩니다. Node.js 22 이상이 있는 컴퓨터에서 배포할 수도 있습니다.

```bash
npm install
npx wrangler login
npm run deploy
```

Rocket Loader나 Email Address Obfuscation처럼 전송 중에 파일을 바꾸는 기능은 끄세요.

### Git과 GitHub 로그인 {#github-app}

리포지토리의 `server.js`는 Git의 요청을 GitHub로 전달하고, `/open/`으로 시작하는 주소에 응답합니다. `wrangler.jsonc`의 `GITHUB_APP_ID`와 `GITHUB_APP_NAME`은 ide.opendevelop.net의 앱을 지정하며, 자신의 주소에서는 작동하지 않습니다. 하나를 선택하세요.

- **로그인 없음:** 두 값을 제거합니다. 그러면 사이트를 열 수 있는 누구나 사이트를 통해 공개 리포지토리를 복제할 수 있습니다. 비공개 리포지토리와 `git push`는 작동하지 않습니다.
- **자신의 앱:** 모두가 로그인해야 하며, 비공개 리포지토리와 `git push`가 작동합니다.
  1. 콜백 주소 `https://<your address>/github/signed-in`과 리포지토리 권한 **Contents: Read and write**로 [GitHub App을 등록](https://github.com/settings/apps/new)합니다. 모든 계정이 설치할 수 있게 하고, 사용자 토큰의 만료는 켜 두고, 웹훅은 끕니다.
  2. 클라이언트 ID를 `GITHUB_APP_ID`에, 공개 주소의 마지막 부분을 `GITHUB_APP_NAME`에 넣습니다.
  3. 앱의 클라이언트 비밀을 만들고, Cloudflare 대시보드에서 Worker에 비밀 `GITHUB_APP_SECRET`으로 추가합니다. 리포지토리의 파일에는 절대 넣지 마세요.

## 다른 서버 사용 {#use-another-server}

정적 파일용 서버는 `site` 폴더를 다음 헤더와 함께 보내면 무엇이든 작동합니다. 헤더는 `_headers` 파일에 있는데, Cloudflare는 읽지만 대부분의 다른 서버는 읽지 않으므로 서버의 설정에 입력하세요. `server.js`를 직접 어떤 방식으로 실행하지 않으면 거기에서는 `/open/`과 Git이 작동하지 않습니다.

| 대상 | 헤더 | 이유 |
|---|---|---|
| 모든 파일 | `Cross-Origin-Opener-Policy: same-origin` | 페이지가 작업자와 메모리를 공유합니다 |
| 모든 파일 | `Cross-Origin-Embedder-Policy: require-corp` | 위와 같음 |
| `.wasm` 파일 | `Content-Type: application/wasm` | 브라우저가 받는 동안 컴파일합니다 |
| `v-...` 폴더의 `parts` | `Content-Encoding: zstd` | 이 파일들은 이미 압축되어 있습니다. 서버가 다시 압축하면 안 됩니다 |
| `index.html` | `Cache-Control: no-cache` | 브라우저가 매번 새 버전을 요청합니다 |
| `v-...` 폴더 | `Cache-Control: public, max-age=31536000, immutable` | 파일이 바뀌지 않습니다. 새 버전은 새 폴더를 가집니다 |

없는 파일은 마지막 헤더 없이 404 응답을 받아야 합니다. 그렇지 않으면 브라우저가 그 응답을 보관합니다.

## 확인 {#check-it}

Chrome 또는 Edge에서 자신의 주소를 엽니다. 두 `Cross-Origin` 헤더가 없으면 큰 다운로드가 시작되기 전에 페이지가 알려 줍니다. 그런 다음 [샘플 시험](web.md#try-a-sample)에서처럼 `Menu` 샘플을 열고 Ctrl+F5를 누릅니다. 이렇게 하면 브라우저가 그때야 다운로드하는 .NET SDK도 시험됩니다.

## 업데이트 {#update}

리포지토리의 새 커밋을 포크에 가져옵니다. 다른 서버에서는 새 `v-...` 폴더를 먼저 복사하고 `index.html`을 마지막에 복사해서, 파일이 아직 없는 페이지를 받는 사람이 없게 하세요. 아직 열려 있는 탭을 위해 이전 폴더는 당분간 남겨 두세요.

## 책임지는 것 {#what-you-are-responsible-for}

이 서버를 운영하는 것은 여러분이므로 로그와 개인정보 처리방침은 여러분의 문제입니다. Git을 사용하면 사용자의 코드와 로그인이 서버를 통과합니다. 이 사이트의 [개인정보 페이지](../privacy.md#opendevelop-in-the-browser)는 ide.opendevelop.net에 대해서만 다룹니다. 패키지를 복원할 때 사용자의 브라우저는 nuget.org 또는 사용자가 추가한 패키지 소스에도 연결합니다.

사이트에 있는 모든 것의 라이선스는 `licenses` 폴더에 있습니다. 그 폴더는 그대로 두세요.

이 페이지는 리포지토리의 README와 파일을 따릅니다. 직접 사본을 배포해 보지는 않았습니다.
