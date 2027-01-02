# Google Cloud

O suplemento Google Cloud mostra o estado da ferramenta de linha de comando do Google Cloud (`gcloud`), lista os seus serviços do Cloud Run e os logs deles, e implanta um projeto no Cloud Run. Ele é um front-end para o `gcloud`: não o contém e nunca pede nem armazena uma senha ou um token.

> **Novo e em versão prévia.** O suplemento faz parte do lançamento `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o pelo **Gerenciador de Suplementos**, como [Suplementos extras](extra-addins.md) descreve.

## Do que você precisa primeiro {#what-you-need-first}

- A [CLI do Google Cloud](https://cloud.google.com/sdk/docs/install). O suplemento procura o `gcloud` no `PATH` e nas pastas de instalação usuais.
- Um projeto do Google Cloud com faturamento ativado, para listar ou implantar serviços. O Cloud Run é um serviço cobrado, mesmo quando o uso fica dentro da cota gratuita.
- Para implantar, a **Cloud Run Admin API** habilitada nesse projeto e um projeto que você abriu como pasta confiável.

## Informar ao OpenDevelop onde o gcloud está {#tell-opendevelop-where-gcloud-is}

Se o `gcloud` estiver instalado em um lugar em que o suplemento não procura, escolha-o em **Ferramentas > Opções > Ferramentas > Google Cloud**. A página mostra o que a busca automática encontra. Deixe a caixa vazia para usar isso. Um arquivo que você escolher é usado sozinho: se ele não existir, a janela do Google Cloud informa isso em vez de usar outro `gcloud`.

## Ver os seus serviços {#look-at-your-services}

Com o OpenDevelop 6.0.2 e anteriores, a janela pode mostrar uma dica antiga quando você a abre pela primeira vez. O OpenDevelop 6.0.3 corrige isso.

1. Escolha **Ferramentas > Google Cloud...**. A janela mostra a versão do `gcloud`, a conta, o projeto, a região e se existem Application Default Credentials.
2. Se não houver conta, escolha **Sign In (gcloud)...**. Isso executa `gcloud auth login` no painel **Terminal**, e você entra no navegador conforme o `gcloud` pedir.
3. A lista mostra os serviços do Cloud Run do projeto. Selecione um para ver a URL, a disponibilidade e a revisão mais recente, e use **Logs** para mostrar as linhas de log mais recentes na janela **Saída**, ou **Copy URL**.

Quando o `gcloud` relata um erro, como uma permissão ausente ou uma API que não está habilitada, a janela mostra a mensagem dele na parte inferior.

## Implantar um projeto {#deploy-a-project}

Selecione um projeto no painel **Projetos** e escolha **Ferramentas > Deploy to Cloud Run...**. O suplemento pede um nome de serviço e uma região, mostra o comando `gcloud run deploy` exato e o executa no painel **Terminal** depois que você confirmar. Responda ali às próprias perguntas do `gcloud`, como se deve permitir solicitações não autenticadas. O suplemento não vê o resultado: escolha **Atualizar** na janela do Google Cloud depois.

Há também um modelo de projeto **Cloud Run Web** para uma API mínima do ASP.NET Core que escuta na porta fornecida pelo Cloud Run.

## O que foi testado {#what-was-tried}

A janela, a lista de serviços, os logs e a linha de erro foram testados no OpenDevelop 6.0 no macOS com um substituto do `gcloud` que dá respostas fixas. A interpretação da saída real do `gcloud` 596.0.0 foi verificada com um `gcloud` real, conectado a um projeto, e um serviço real do Cloud Run foi listado, e os logs dele lidos, com os mesmos comandos. **Deploy to Cloud Run...** não foi executado no Google Cloud a partir do IDE. Windows e Linux não foram testados.
