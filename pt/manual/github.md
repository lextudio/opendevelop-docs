# GitHub

O OpenDevelop pode mostrar os seus repositórios no GitHub, e clonar e abrir um deles. Esta página é sobre a versão de ambiente de trabalho. A [versão Web](web.md#git) inicia sessão de forma diferente.

Não precisa de uma conta no GitHub para utilizar o OpenDevelop, e ele nunca lhe pede para iniciar sessão por si próprio.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Trabalhar com o GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## O que um início de sessão acrescenta {#what-a-sign-in-adds}

| Para fazer isto | Sem iniciar sessão | Com sessão iniciada |
|---|---|---|
| Criar, editar, compilar e depurar projetos | Sim | Sim |
| Clonar repositórios públicos | Sim | Sim |
| Ver e pesquisar os seus repositórios | Não | Sim |
| Clonar repositórios privados | Se o Git conseguir iniciar sessão | Sim |
| Enviar alterações para o GitHub | Se o Git conseguir iniciar sessão | Se o Git conseguir iniciar sessão |

O início de sessão serve para a lista e para clonar. Quando mais tarde faz pull ou push, o `git` utiliza o seu próprio início de sessão, como num terminal.

## Clonar e abrir um repositório {#clone-and-open-a-repository}

Precisa do `git` no seu computador.

1. Escolha **Ficheiro > Abrir repositório do GitHub**, ou o botão na Página inicial.
2. Selecione um dos seus repositórios. **Procurar repositórios** e a lista de proprietários encurtam a lista. Para qualquer outro repositório, introduza `owner/name` ou o endereço em github.com em **Repositório**.
3. Escolha outro **Ramo** ou **Pasta**, se quiser.
4. Escolha **Clonar**.

**Cancelar** interrompe um clone em curso e remove a respetiva nova pasta.

O OpenDevelop também obtém os submódulos. Depois abre a solução ou, na sua falta, um projeto ou o `README.md`. Se o repositório já estiver na pasta, o botão é **Abrir**.

Uma pasta nova para o OpenDevelop pode pedir primeiro a sua [confiança](workspace-trust.md).

## Iniciar sessão {#sign-in}

1. Escolha **Iniciar sessão** na extremidade direita da linha do menu. Uma tabela mostra o que o início de sessão acrescenta.
2. Escolha aí **Iniciar sessão**. O OpenDevelop mostra um código.
3. Escolha **Copiar código e abrir o GitHub**. O seu browser abre-se.
4. Introduza o código no GitHub e permita a aplicação **OpenDevelop Desktop**. Só pode ler os seus repositórios. A versão Web utiliza outra aplicação.

A sua imagem e nome substituem então **Iniciar sessão**. Introduza apenas um código que o OpenDevelop lhe mostre, nunca um que alguém lhe envie.

O OpenDevelop nunca recebe a sua palavra-passe. Guarda o início de sessão no armazenamento de segredos do seu sistema, pelo que permanece com sessão iniciada após um reinício:

| Sistema | Armazenamento |
|---|---|
| Windows | Credential Manager |
| macOS | Keychain |
| Linux | O porta-chaves do seu ambiente de trabalho, através do programa `secret-tool`. Sem esse programa, o início de sessão termina com o OpenDevelop |

## Se faltar um repositório privado {#if-a-private-repository-is-missing}

O OpenDevelop vê apenas os repositórios privados a que deu acesso à aplicação:

1. Clique no seu nome na linha do menu e escolha **Gerir o acesso aos repositórios**.
2. No GitHub, escolha a conta ou organização e depois os repositórios. Uma organização pode ter de aprovar isto.
3. Volte a **Abrir repositório do GitHub** e escolha **Atualizar**.

## Terminar sessão {#sign-out}

Clique no seu nome e escolha **Terminar sessão**. Isto elimina o início de sessão do seu computador. Para retirar também a permissão, remova **OpenDevelop Desktop** nas [suas definições no GitHub](https://github.com/settings/apps/authorizations).

Esta página foi escrita a partir do código-fonte. Ainda ninguém iniciou sessão com uma conta real na versão de ambiente de trabalho, e também não experimentei os outros passos.
