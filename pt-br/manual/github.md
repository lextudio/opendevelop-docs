# GitHub

O OpenDevelop pode mostrar os seus repositórios no GitHub e clonar e abrir um deles. Esta página trata da versão de desktop. A [versão Web](web.md#git) faz o login de outra forma.

Você não precisa de uma conta no GitHub para usar o OpenDevelop, e ele nunca pede por conta própria que você entre.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Trabalhar com o GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## O que o login acrescenta {#what-a-sign-in-adds}

| Para fazer isto | Sem login | Com login |
|---|---|---|
| Criar, editar, compilar e depurar projetos | Sim | Sim |
| Clonar repositórios públicos | Sim | Sim |
| Ver e pesquisar os seus repositórios | Não | Sim |
| Clonar repositórios privados | Se o Git conseguir entrar | Sim |
| Fazer push de alterações para o GitHub | Se o Git conseguir entrar | Se o Git conseguir entrar |

O login é para a lista e para clonar. Quando você faz pull ou push depois, o `git` usa o próprio login, como em um terminal.

## Clonar e abrir um repositório {#clone-and-open-a-repository}

Você precisa do `git` no seu computador.

1. Escolha **Arquivo > Abrir repositório do GitHub**, ou o botão na Página Inicial.
2. Selecione um dos seus repositórios. **Pesquisar repositórios** e a lista de proprietários encurtam a lista. Para qualquer outro repositório, digite `owner/name` ou o endereço dele no github.com em **Repositório**.
3. Escolha outro **Branch** ou **Pasta** se quiser.
4. Escolha **Clonar**.

**Cancelar** interrompe uma clonagem em andamento e remove a nova pasta.

O OpenDevelop também obtém os submódulos. Depois abre a solução, ou então um projeto ou o `README.md`. Se o repositório já estiver na pasta, o botão é **Abrir**.

Uma pasta nova para o OpenDevelop pode pedir primeiro a sua [confiança](workspace-trust.md).

## Entrar {#sign-in}

1. Escolha **Entrar** na extremidade direita da linha de menus. Uma tabela mostra o que o login acrescenta.
2. Escolha **Entrar** ali. O OpenDevelop mostra um código.
3. Escolha **Copiar código e abrir o GitHub**. O seu navegador se abre.
4. Digite o código no GitHub e autorize o aplicativo **OpenDevelop Desktop**. Ele só pode ler os seus repositórios. A versão Web usa outro aplicativo.

Sua foto e seu nome então substituem **Entrar**. Digite apenas um código que o OpenDevelop mostrar, nunca um que alguém enviar a você.

O OpenDevelop nunca obtém a sua senha. Ele mantém o login no repositório de segredos do seu sistema, portanto você continua conectado depois de reiniciar:

| Sistema | Repositório |
|---|---|
| Windows | Gerenciador de Credenciais |
| macOS | Chaves (Keychain) |
| Linux | O chaveiro do seu ambiente de área de trabalho, por meio do programa `secret-tool`. Sem esse programa, o login termina junto com o OpenDevelop |

## Se um repositório privado estiver faltando {#if-a-private-repository-is-missing}

O OpenDevelop vê apenas os repositórios privados aos quais você deu acesso ao aplicativo:

1. Clique no seu nome na linha de menus e escolha **Gerenciar acesso aos repositórios**.
2. No GitHub, escolha a conta ou a organização e depois os repositórios. Uma organização pode ter de aprovar isso.
3. Volte para **Abrir repositório do GitHub** e escolha **Atualizar**.

## Sair {#sign-out}

Clique no seu nome e escolha **Sair**. Isso exclui o login do seu computador. Para revogar também a permissão, remova o **OpenDevelop Desktop** nas [suas configurações no GitHub](https://github.com/settings/apps/authorizations).

Esta página foi escrita a partir do código-fonte. Ninguém ainda entrou com uma conta real na versão de desktop, e eu também não testei os outros passos.
