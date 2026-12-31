# Privacidade

Esta página é sobre o site [opendevelop.net](https://opendevelop.net), administrado pela LeXtudio Inc. Ela não é sobre o programa OpenDevelop que você instala. Última alteração em 26 de dezembro de 2026.

## Google Analytics, somente se você permitir {#google-analytics-only-if-you-accept}

Gostaríamos de saber quais páginas são lidas, para podermos melhorá-las. O site usa o Google Analytics para isso, por meio do Google Tag Manager, mas somente depois que você escolhe **Permitir**. Antes disso, e se você escolher **Recusar**, o seu navegador não acessa o Google para este site, e o site não grava cookies.

Se você permitir:

- O Google recebe as páginas que você abre, até onde você rola e os links e downloads que escolhe, junto com o tipo do seu navegador e dispositivo, a sua localização aproximada e o seu endereço IP.
- O seu navegador armazena os cookies `_ga` e `_ga_4NTTFFSEWG` por até dois anos. Eles reconhecem as visitas do mesmo navegador.
- O Google pode processar os dados nos Estados Unidos e em outros países. Consulte [como o Google usa esses dados](https://policies.google.com/technologies/partner-sites).

Vemos estatísticas, não o seu nome.

## Alterar a sua escolha {#change-your-choice}

Você pode alterar a sua escolha a qualquer momento: <CookieSettings />. Se você escolher **Recusar** depois de ter permitido, o site para o Google Analytics e exclui os cookies dele.

O seu navegador lembra a escolha no armazenamento local. Ela não é enviada a nós. Se você excluir os dados deste site no navegador, o site pergunta de novo.

## Cloudflare {#cloudflare}

O Cloudflare entrega este site. Como todo servidor web, ele recebe o seu endereço IP e o endereço da página que você pede. Consulte a [política de privacidade do Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop no navegador {#opendevelop-in-the-browser}

A versão web é executada no seu navegador em [ide.opendevelop.net](https://ide.opendevelop.net/). O IDE funciona no seu navegador e não envia o seu código a nós. Somente quando você usa o Git com o GitHub, o que você clona e envia passa pelo nosso servidor. Esta seção se refere apenas a esse endereço. Se você usa a versão web no [servidor de outra pessoa](manual/web-server.md), pergunte a quem o administra.

- Os seus arquivos, as configurações e os pacotes que você restaura ficam neste navegador, no armazenamento que ele mantém para esse endereço. Se você abrir uma pasta do seu computador, o OpenDevelop lê e altera os arquivos nela, depois que o navegador tiver perguntado a você.
- Enquanto um documento tiver alterações não salvas, o navegador guarda uma cópia do texto no mesmo armazenamento, com os nomes da solução e dos arquivos abertos e a posição do cursor. A cópia some quando você salva ou fecha o documento. O texto que não pôde ser recuperado depois de uma falha permanece até você excluí-lo.
- O Cloudflare entrega a página, como faz com este site.
- Quando você clona, faz pull ou push, o seu navegador envia as solicitações do Git ao ide.opendevelop.net, e um pequeno programa ali, executado no Cloudflare, as repassa ao GitHub. O GitHub não responde diretamente a páginas de outros sites. Os nomes dos repositórios, o conteúdo deles e o seu login passam por esse programa. O próprio programa não tem código que os armazene ou registre. No entanto, ele é executado no Cloudflare, que pode manter logs das solicitações, com o seu endereço IP e os nomes dos repositórios: consulte a [política de privacidade do Cloudflare](https://www.cloudflare.com/privacypolicy/). Você pode ler [o código dele](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Você faz login na própria página do GitHub, com o GitHub App **OpenDevelop Web**, portanto nunca recebemos a sua senha. O GitHub dá à página uma chave por no máximo oito horas. Ela fica apenas na memória da página e desaparece quando você a fecha ou recarrega. Nas suas configurações no GitHub, você pode revogar a permissão a qualquer momento. Consulte a [declaração de privacidade do GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Depois que você faz login, o seu navegador obtém o seu nome, a sua foto e a lista dos seus repositórios diretamente do GitHub.
- Sem o Git, você não precisa de login, e nada disso acontece.
- Quando você restaura ou pesquisa pacotes, o seu navegador acessa o nuget.org e qualquer outra origem de pacotes que você tenha adicionado. Eles recebem o seu endereço IP e os nomes dos pacotes. Consulte a [declaração de privacidade da Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) para o nuget.org.
- Um programa que você executa pode acessar outros servidores por conta própria.
- Não há Google Analytics na versão web. Se você o permitiu no opendevelop.net, o seu navegador também envia os dois cookies dele ao ide.opendevelop.net; não os usamos ali.

Para excluir tudo, exclua os dados do ide.opendevelop.net no seu navegador. Os arquivos em pastas do seu computador permanecem.

## Perguntas {#questions}

Abra uma issue em [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). As issues são públicas, portanto não escreva dados pessoais nelas.
