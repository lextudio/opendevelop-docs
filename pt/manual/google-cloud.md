# Google Cloud

O suplemento Google Cloud mostra o estado da ferramenta de linha de comandos do Google Cloud (`gcloud`), apresenta os seus serviços Cloud Run e respetivos registos, e implementa um projeto no Cloud Run. É um front-end para o `gcloud`: não o contém e nunca pede nem guarda uma palavra-passe ou um token.

> **Novo e em pré-visualização.** O suplemento faz parte da versão `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o a partir do **Gestor de suplementos**, como descreve [Suplementos adicionais](extra-addins.md).

## O que precisa primeiro {#what-you-need-first}

- A [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). O suplemento procura o `gcloud` em `PATH` e nas pastas de instalação habituais.
- Um projeto Google Cloud com faturação ativada, para listar ou implementar serviços. O Cloud Run é um serviço pago, mesmo quando a utilização fica dentro da quota gratuita.
- Para implementar, a **Cloud Run Admin API** ativada nesse projeto e um projeto que abriu como pasta de confiança.

## Dizer ao OpenDevelop onde está o gcloud {#tell-opendevelop-where-gcloud-is}

Se o `gcloud` estiver instalado num sítio onde o suplemento não procura, escolha-o em **Ferramentas > Opções > Ferramentas > Google Cloud**. A página mostra o que a pesquisa automática encontra. Deixe a caixa vazia para utilizar isso. Um ficheiro que escolha é utilizado em exclusivo: se não existir, a janela do Google Cloud indica-o em vez de utilizar outro `gcloud`.

## Ver os seus serviços {#look-at-your-services}

Com o OpenDevelop 6.0.2 e anteriores, a janela pode mostrar uma sugestão antiga quando a abre pela primeira vez. O OpenDevelop 6.0.3 corrige isto.

1. Escolha **Ferramentas > Google Cloud**. A janela mostra a versão do `gcloud`, a conta, o projeto, a região e se existem Application Default Credentials.
2. Se não houver conta, escolha **Iniciar sessão (gcloud)**. Executa `gcloud auth login` no painel **Terminal**, e inicia sessão no browser conforme o `gcloud` pede.
3. A lista mostra os serviços Cloud Run do projeto. Selecione um para ver o URL, a disponibilidade e a revisão mais recente, e utilize **Registos** para mostrar as linhas de registo mais recentes na janela **Saída**, ou **Copiar URL**.

Quando o `gcloud` comunica um erro, como uma permissão em falta ou uma API não ativada, a janela mostra a mensagem em baixo.

## Implementar um projeto {#deploy-a-project}

Selecione um projeto no painel **Projetos** e escolha **Ferramentas > Implementar no Cloud Run**. O suplemento pede um nome de serviço e uma região, mostra o comando `gcloud run deploy` exato e executa-o no painel **Terminal** depois de confirmar. Responda aí às perguntas do próprio `gcloud`, como se permite pedidos não autenticados. O suplemento não vê o resultado: escolha **Atualizar** na janela do Google Cloud depois.

Existe também um modelo de projeto **Cloud Run Web** para uma API mínima ASP.NET Core que escuta na porta que o Cloud Run fornece.

## O que foi experimentado {#what-was-tried}

A janela, a lista de serviços, os registos e a linha de erro foram experimentados no OpenDevelop 6.0 em macOS com um substituto do `gcloud` que dá respostas fixas. A interpretação da saída real do `gcloud` 596.0.0 foi verificada contra um `gcloud` real, com sessão iniciada num projeto, e um serviço Cloud Run real foi listado e os respetivos registos lidos com os mesmos comandos. **Implementar no Cloud Run** não foi executado contra o Google Cloud a partir do IDE. O Windows e o Linux não foram experimentados.
