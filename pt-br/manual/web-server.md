---
description: Sirva a versão web do OpenDevelop a partir de um endereço seu. Como implantá-la no Cloudflare, o que outro servidor precisa enviar e como atualizá-la.
---

# Colocar a versão web no seu próprio servidor

[ide.opendevelop.net](web.md) recebe uma nova versão quando publicamos uma. Para decidir você mesmo quando ela muda, sirva a versão web a partir do seu próprio endereço. Ela é uma pasta de arquivos prontos, no repositório [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). O IDE é executado no navegador do visitante, portanto o servidor não precisa de .NET nem de banco de dados. Apenas o [Git](web.md#git) precisa de um pequeno programa no servidor, que já está pronto para o Cloudflare.

## Escolha o endereço primeiro {#choose-the-address-first}

- Use um nome de host próprio, como `ide.example.com`, com os arquivos na raiz. Os programas que os seus usuários executam têm o mesmo endereço do IDE, portanto não coloque outro site ali.
- Escolha o nome definitivo antes que outros o usem. Os navegadores guardam os projetos e as configurações dos seus usuários para um endereço, portanto eles não passam para outro.
- Ele precisa de HTTPS com um certificado em que os navegadores confiem. Apenas `http://localhost`, para um teste no seu próprio computador, funciona sem ele.

## Implantar no Cloudflare {#deploy-to-cloudflare}

1. Faça um fork do repositório.
2. Em `wrangler.jsonc`, altere `routes` para o seu endereço, ou retire-o para usar o endereço que o Cloudflare dá a você.
3. No painel do Cloudflare, crie um Worker a partir do seu repositório, com o nome `opendevelop-web`, sem comando de build e com o comando de implantação `npx wrangler deploy`.

Cada push então implanta a pasta `site`. Você também pode implantar a partir de um computador com Node.js 22 ou posterior:

```bash
npm install
npx wrangler login
npm run deploy
```

Desative o que altera arquivos no caminho, como Rocket Loader e Email Address Obfuscation.

### Git e o login no GitHub {#github-app}

`server.js`, no repositório, repassa as solicitações do Git ao GitHub e responde aos endereços que começam com `/open/`. Em `wrangler.jsonc`, `GITHUB_APP_ID` e `GITHUB_APP_NAME` nomeiam o aplicativo do ide.opendevelop.net, que não funciona para o seu endereço. Escolha uma opção:

- **Sem login:** retire os dois valores. Então todos que conseguirem abrir o seu site podem clonar repositórios públicos por meio dele. Repositórios privados e `git push` não funcionam.
- **Um aplicativo próprio:** todos precisam fazer login, e repositórios privados e `git push` funcionam.
  1. [Registre um GitHub App](https://github.com/settings/apps/new) com o endereço de retorno `https://<your address>/github/signed-in` e a permissão de repositório **Contents: Read and write**. Permita que qualquer conta o instale, mantenha ativada a expiração dos tokens de usuário e desative o webhook.
  2. Coloque o client ID dele em `GITHUB_APP_ID` e a última parte do endereço público dele em `GITHUB_APP_NAME`.
  3. Crie um client secret para o aplicativo e adicione-o ao Worker no painel do Cloudflare como o segredo `GITHUB_APP_SECRET`. Nunca o coloque em um arquivo do repositório.

## Usar outro servidor {#use-another-server}

Qualquer servidor de arquivos estáticos funciona se enviar a pasta `site` com estes cabeçalhos. Eles estão no arquivo `_headers`, que o Cloudflare lê e a maioria dos outros servidores não, portanto informe-os na configuração do seu servidor. `/open/` e o Git não funcionam ali, a menos que você execute `server.js` de algum modo próprio.

| Para | Cabeçalho | Motivo |
|---|---|---|
| Todos os arquivos | `Cross-Origin-Opener-Policy: same-origin` | A página compartilha memória com seus workers |
| Todos os arquivos | `Cross-Origin-Embedder-Policy: require-corp` | O mesmo |
| Arquivos `.wasm` | `Content-Type: application/wasm` | O navegador os compila enquanto chegam |
| `parts` na pasta `v-...` | `Content-Encoding: zstd` | Esses arquivos já estão compactados. O servidor não deve compactá-los novamente |
| `index.html` | `Cache-Control: no-cache` | O navegador pede uma versão nova a cada vez |
| A pasta `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Os arquivos dela nunca mudam. Uma versão nova tem uma pasta nova |

Um arquivo ausente deve receber a resposta 404, sem o último cabeçalho. Caso contrário, o navegador guardaria essa resposta.

## Verificar {#check-it}

Abra o seu endereço no Chrome ou no Edge. Se os dois cabeçalhos `Cross-Origin` estiverem faltando, a página avisa antes de o download grande começar. Depois abra o exemplo `Menu` e pressione Ctrl+F5, como em [Testar um exemplo](web.md#try-a-sample). Isso também testa o SDK do .NET, que o navegador só baixa nesse momento.

## Atualizar {#update}

Incorpore os novos commits do repositório ao seu fork. Em outro servidor, copie primeiro a nova pasta `v-...` e por último `index.html`, para que ninguém receba uma página cujos arquivos ainda não estão lá. Mantenha a pasta antiga por um tempo, para as abas que ainda estão abertas.

## Pelo que você é responsável {#what-you-are-responsible-for}

Você administra este servidor, portanto os logs e o aviso de privacidade dele são de sua responsabilidade. Com o Git, o código e o login dos seus usuários passam por ele. A [página de privacidade](../privacy.md#opendevelop-in-the-browser) deste site se refere apenas ao ide.opendevelop.net. Os navegadores dos seus usuários também acessam o nuget.org, ou as origens de pacotes que eles adicionaram, quando os pacotes são restaurados.

As licenças de tudo o que há no site estão na pasta `licenses` dele. Mantenha essa pasta no lugar.

Esta página segue o README e os arquivos do repositório. Eu mesmo não implantei uma cópia.
