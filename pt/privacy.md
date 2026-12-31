# Privacidade

Esta página diz respeito ao site [opendevelop.net](https://opendevelop.net), operado pela LeXtudio Inc. Não diz respeito ao programa OpenDevelop que instala. Última alteração a 26 de dezembro de 2026.

## Google Analytics, apenas se aceitar {#google-analytics-only-if-you-accept}

Gostaríamos de saber que páginas são lidas, para as podermos melhorar. O site utiliza o Google Analytics para isso, através do Google Tag Manager, mas apenas depois de escolher **Aceitar**. Antes disso, e se escolher **Rejeitar**, o seu browser não contacta a Google para este site, e o site não define cookies.

Se aceitar:

- A Google recebe as páginas que abre, até onde desloca a página e as ligações e transferências que escolhe, com o tipo do seu browser e dispositivo, a sua localização aproximada e o seu endereço IP.
- O seu browser armazena os cookies `_ga` e `_ga_4NTTFFSEWG` até dois anos. Permitem associar as visitas do mesmo browser.
- A Google pode processar os dados nos Estados Unidos e noutros países. Consulte [como a Google utiliza estes dados](https://policies.google.com/technologies/partner-sites).

Vemos estatísticas, não o seu nome.

## Alterar a sua escolha {#change-your-choice}

Pode alterar a sua escolha a qualquer momento: <CookieSettings />. Se escolher **Rejeitar** depois de ter aceitado, o site para o Google Analytics e elimina os respetivos cookies.

O seu browser memoriza a escolha no armazenamento local. Não nos é enviada. Se eliminar os dados deste site no seu browser, o site volta a perguntar.

## Cloudflare {#cloudflare}

A Cloudflare distribui este site. Como qualquer servidor Web, recebe o seu endereço IP e o endereço da página que pede. Consulte a [política de privacidade da Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop no browser {#opendevelop-in-the-browser}

A versão Web é executada no seu browser em [ide.opendevelop.net](https://ide.opendevelop.net/). O IDE funciona no seu browser e não nos envia o seu código. Apenas quando utiliza o Git com o GitHub é que o que clona e envia passa pelo nosso servidor. Esta secção diz respeito apenas a esse endereço. Se utilizar a versão Web no [servidor de outra pessoa](manual/web-server.md), pergunte a quem o opera.

- Os seus ficheiros, as suas definições e os pacotes que restaura ficam neste browser, no armazenamento que mantém para esse endereço. Se abrir uma pasta do seu computador, o OpenDevelop lê e altera os ficheiros nela, depois de o browser lho perguntar.
- Enquanto um documento tiver alterações que não guardou, o browser mantém uma cópia do respetivo texto no mesmo armazenamento, com os nomes da solução e dos ficheiros abertos e a posição do cursor. A cópia desaparece quando guarda ou fecha o documento. O texto que não foi possível recuperar após uma falha permanece até o eliminar.
- A Cloudflare distribui a página, como faz com este site.
- Quando faz clone, pull ou push, o seu browser envia os pedidos do Git para ide.opendevelop.net, e um pequeno programa aí, executado na Cloudflare, encaminha-os para o GitHub. O GitHub não responde diretamente a páginas de outros sites. Os nomes dos repositórios, o respetivo conteúdo e o seu início de sessão passam por esse programa. O próprio programa não tem código que os armazene ou registe. No entanto, é executado na Cloudflare, que pode manter registos dos pedidos, com o seu endereço IP e os nomes dos repositórios: consulte a [política de privacidade da Cloudflare](https://www.cloudflare.com/privacypolicy/). Pode ler [o respetivo código](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Inicia sessão na própria página do GitHub, com a GitHub App **OpenDevelop Web**, pelo que nunca obtemos a sua palavra-passe. O GitHub dá à página uma chave por oito horas, no máximo. Está apenas na memória da página e desaparece quando a fecha ou recarrega. Nas suas definições no GitHub, pode retirar a permissão a qualquer momento. Consulte a [declaração de privacidade do GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Depois de ter iniciado sessão, o seu browser obtém o seu nome, a sua imagem e a lista dos seus repositórios diretamente do GitHub.
- Sem o Git, não precisa de início de sessão, e nada disto acontece.
- Quando restaura ou procura pacotes, o seu browser contacta o nuget.org e qualquer outra origem de pacotes que tenha adicionado. Estes recebem o seu endereço IP e os nomes dos pacotes. Consulte a [declaração de privacidade da Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) para o nuget.org.
- Um programa que execute pode ele próprio contactar outros servidores.
- Não há Google Analytics na versão Web. Se o aceitou em opendevelop.net, o seu browser também envia os dois cookies para ide.opendevelop.net; não os utilizamos aí.

Para eliminar tudo, elimine os dados de ide.opendevelop.net no seu browser. Os ficheiros nas pastas do seu computador permanecem.

## Perguntas {#questions}

Abra um issue em [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Os issues são públicos, por isso não escreva neles dados pessoais.
