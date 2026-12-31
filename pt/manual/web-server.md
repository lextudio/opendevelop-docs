---
description: Sirva a versão Web do OpenDevelop a partir de um endereço seu. Como a implementar no Cloudflare, o que outro servidor tem de enviar e como atualizar.
---

# Colocar a versão Web no seu próprio servidor

[ide.opendevelop.net](web.md) obtém uma versão nova quando publicamos uma. Para decidir você mesmo quando muda, sirva a versão Web a partir do seu próprio endereço. É uma pasta de ficheiros prontos, no repositório [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). O IDE é executado no browser do visitante, pelo que o servidor não precisa de .NET nem de base de dados. Apenas o [Git](web.md#git) precisa de um pequeno programa no servidor, que está pronto para o Cloudflare.

## Escolha primeiro o endereço {#choose-the-address-first}

- Utilize um nome de anfitrião próprio, como `ide.example.com`, com os ficheiros na raiz. Os programas que os seus utilizadores executam têm o mesmo endereço do IDE, pelo que não deve colocar aí outro site.
- Escolha o nome definitivo antes de outros o utilizarem. Os browsers guardam os projetos e definições dos seus utilizadores para um endereço, pelo que estes não passam para outro.
- Precisa de HTTPS com um certificado em que os browsers confiem. Só `http://localhost`, para uma experiência no seu próprio computador, funciona sem ele.

## Implementar no Cloudflare {#deploy-to-cloudflare}

1. Faça um fork do repositório.
2. Em `wrangler.jsonc`, altere `routes` para o seu endereço, ou retire-o para utilizar o endereço que o Cloudflare lhe dá.
3. No painel do Cloudflare, crie um Worker a partir do seu repositório, com o nome `opendevelop-web`, sem comando de compilação e com o comando de implementação `npx wrangler deploy`.

Cada push implementa então a pasta `site`. Também pode implementar a partir de um computador com o Node.js 22 ou posterior:

```bash
npm install
npx wrangler login
npm run deploy
```

Desative o que altera ficheiros pelo caminho, como Rocket Loader e Email Address Obfuscation.

### Git e o início de sessão no GitHub {#github-app}

`server.js` no repositório encaminha os pedidos do Git para o GitHub e responde aos endereços que começam por `/open/`. Em `wrangler.jsonc`, `GITHUB_APP_ID` e `GITHUB_APP_NAME` indicam a aplicação de ide.opendevelop.net, que não funciona para o seu endereço. Escolha uma opção:

- **Sem início de sessão:** retire os dois valores. Então, todos os que puderem abrir o seu site podem clonar repositórios públicos através dele. Os repositórios privados e o `git push` não funcionam.
- **Uma aplicação sua:** todos têm de iniciar sessão, e os repositórios privados e o `git push` funcionam.
  1. [Registe uma GitHub App](https://github.com/settings/apps/new) com o endereço de callback `https://<your address>/github/signed-in` e a permissão de repositório **Contents: Read and write**. Permita que qualquer conta a instale, mantenha ativada a expiração dos tokens de utilizador e desative o webhook.
  2. Coloque o respetivo ID de cliente em `GITHUB_APP_ID` e a última parte do seu endereço público em `GITHUB_APP_NAME`.
  3. Crie um segredo de cliente para a aplicação e adicione-o ao Worker no painel do Cloudflare como o segredo `GITHUB_APP_SECRET`. Nunca o coloque num ficheiro do repositório.

## Utilizar outro servidor {#use-another-server}

Qualquer servidor de ficheiros estáticos funciona se enviar a pasta `site` com estes cabeçalhos. Estão no ficheiro `_headers`, que o Cloudflare lê e a maioria dos outros servidores não, pelo que deve introduzi-los na configuração do seu servidor. `/open/` e o Git não funcionam aí, a menos que execute o `server.js` de alguma forma sua.

| Para | Cabeçalho | Porquê |
|---|---|---|
| Todos os ficheiros | `Cross-Origin-Opener-Policy: same-origin` | A página partilha memória com os seus workers |
| Todos os ficheiros | `Cross-Origin-Embedder-Policy: require-corp` | O mesmo |
| Ficheiros `.wasm` | `Content-Type: application/wasm` | O browser compila-os enquanto chegam |
| `parts` na pasta `v-...` | `Content-Encoding: zstd` | Estes ficheiros já estão comprimidos. O servidor não os pode comprimir novamente |
| `index.html` | `Cache-Control: no-cache` | O browser pede uma versão nova de cada vez |
| A pasta `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Os respetivos ficheiros nunca mudam. Uma versão nova tem uma pasta nova |

Um ficheiro em falta tem de obter a resposta 404, sem o último cabeçalho. Caso contrário, o browser guardaria essa resposta.

## Verifique {#check-it}

Abra o seu endereço no Chrome ou no Edge. Se os dois cabeçalhos `Cross-Origin` faltarem, a página indica-o antes de a transferência grande começar. Depois abra o exemplo `Menu` e prima Ctrl+F5, como em [Experimentar um exemplo](web.md#try-a-sample). Isto também testa o SDK .NET, que o browser só transfere nesse momento.

## Atualizar {#update}

Obtenha os novos commits do repositório para o seu fork. Noutro servidor, copie primeiro a nova pasta `v-...` e por último o `index.html`, para que ninguém obtenha uma página cujos ficheiros ainda não estejam lá. Deixe a pasta antiga durante algum tempo, para os separadores que ainda estão abertos.

## Por que é responsável {#what-you-are-responsible-for}

É você que opera este servidor, pelo que os respetivos registos e o aviso de privacidade são da sua responsabilidade. Com o Git, o código e o início de sessão dos seus utilizadores passam por ele. A [página de privacidade](../privacy.md#opendevelop-in-the-browser) deste site diz respeito apenas a ide.opendevelop.net. Os browsers dos seus utilizadores também contactam o nuget.org, ou as origens de pacotes que adicionaram, quando os pacotes são restaurados.

As licenças de tudo o que está no site encontram-se na respetiva pasta `licenses`. Deixe essa pasta no lugar.

Esta página segue o README e os ficheiros do repositório. Eu próprio não implementei uma cópia.
