# Aspire

O [Aspire](https://aspire.dev/) arranca um conjunto de serviços a partir de um projeto C#, o **AppHost**. O suplemento Aspire cria essas aplicações e executa-as a partir do OpenDevelop, com a sua própria ferramenta de linha de comandos `aspire`.

> **Novo e em pré-visualização.** O suplemento faz parte da versão `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o a partir do **Gestor de suplementos**, como descreve [Suplementos adicionais](extra-addins.md).

## O que precisa {#what-you-need}

- A **Aspire CLI**. Consulte [como instalá-la](https://aspire.dev/get-started/install-cli/). Utilizei a versão 17.0.2.
- O SDK .NET.
- Docker ou Podman apenas para recursos executados em contentores, como uma cache Redis.

O OpenDevelop procura `aspire` no caminho de **Ferramentas > Opções > Ferramentas > Aspire**, depois na variável `OD_ASPIRE`, depois em `PATH` e nas pastas de instalação habituais. A CLI utiliza o SDK .NET que escolheu em **Ferramentas > Opções > SDK .NET**. Numa pasta em que não confia, **Adicionar suporte para Aspire**, **Executar** e **Adicionar uma integração** não são executados.

## Começar com o Aspire {#start-with-aspire}

**Uma nova aplicação.** Escolha **Ficheiro > Nova aplicação Aspire**, ou o mesmo botão na janela do Aspire. Indique uma pasta e um nome. O OpenDevelop cria a solução inicial do Aspire (um AppHost, predefinições de serviço, um front-end Web e uma API), abre-a e torna o AppHost o projeto de arranque. A primeira vez também transfere os modelos.

**Uma solução existente.** Escolha **Adicionar suporte para Aspire** no menu de contexto da solução, ou de um projeto Web, e selecione os projetos que o Aspire arranca. É adicionado um novo projeto AppHost à solução, que passa a ser o projeto de arranque. Se a solução já tiver um AppHost, os projetos são adicionados a este. Os seus projetos de serviços não são alterados. Para ligar um serviço a outro, utilize `WithReference` no código-fonte do AppHost.

## Executar com F5 {#run-with-f5}

Com o AppHost como projeto de arranque, **F5** arranca o AppHost e os respetivos serviços .NET a partir do IDE, sem o comando `aspire`. Os contentores e outros programas continuam a ser arrancados pelo Aspire.

- O depurador anexa-se a cada serviço que tenha um ponto de interrupção, ou que utilize uma biblioteca que tenha um, desde o arranque do programa. Depura o AppHost se este tiver um ponto de interrupção. Sem pontos de interrupção, nada é depurado e a janela do Aspire indica-o.
- Para depurar apenas um projeto, clique nele com o botão direito na janela do Aspire e escolha **Depurar este projeto com F5**.
- Quando mais do que um programa está a ser depurado, consulte [Depurar vários programas](debugging.md#debug-several-programs).
- **Ctrl+F5** executa tudo sem o depurador. **Shift+F5** para o AppHost e todos os serviços.
- Um serviço que esteja fora da solução, ou um único ficheiro C#, é executado mas não é depurado.
- O browser não se abre sozinho. Utilize **Abrir o Aspire Dashboard** na janela do Aspire.
- A saída do AppHost está no painel Saída, categoria **Aspire**. Se depurar o AppHost, a saída Depurar também a tem, com o token de início de sessão do dashboard. Remova o token antes de partilhar essa saída.

## A janela do Aspire {#the-aspire-window}

Abra-a em **Ferramentas > Aspire**. A linha por baixo da barra de ferramentas mostra a versão da CLI, o AppHost e se está em execução.

| Botão ou item de menu | O que faz |
|---|---|
| **Executar** | Executa `aspire run` no Terminal. A lista mostra então os recursos com o respetivo estado, integridade e endpoints. |
| **Parar** | Para o AppHost e os respetivos recursos. |
| **Anexar o depurador** | Anexa ao projeto .NET selecionado. Os pontos de interrupção funcionam a partir daí, não desde o arranque do programa. |
| **Seguir os registos do recurso selecionado** | Abre um separador do Terminal com os registos. |
| **Adicionar uma integração** | Executa `aspire add` no Terminal. |
| **Verificar o ambiente** | Executa `aspire doctor` e mostra o resultado numa mensagem. |
| **Abrir o Aspire Dashboard** | Abre o dashboard no seu browser. |

O menu de contexto de um recurso também o pode abrir no browser e iniciar, parar, reiniciar ou recompilar.

## O certificado de desenvolvimento HTTPS {#the-https-development-certificate}

**Executar** nunca altera aquilo em que o seu computador confia. Se o Terminal disser que o certificado de desenvolvimento HTTPS não é de confiança e quiser confiar nele, execute isto você mesmo. O seu sistema pede a palavra-passe.

```bash
aspire certs trust
```

## Segredos {#secrets}

O comando `aspire describe` mostra todo o ambiente de cada recurso, incluindo segredos. Leia a respetiva saída antes de a copiar para um relatório de erros.

## O que foi experimentado {#what-was-tried}

Em macOS com Apple silicon, uma versão de teste da 6.0.0 e a Aspire CLI 17.0.2, sem um runtime de contentores, através da automação do IDE. As verificações estão em `tests/check-aspire.py`.

- **Adicionar suporte para Aspire** numa solução com dois projetos Web, **Executar**, anexar o depurador e parar num ponto de interrupção, e **Parar**.
- **Ficheiro > Nova aplicação Aspire**, executado como comando e não com cliques do rato.
- **Seguir registos** e **Adicionar uma integração** abriram os respetivos separadores do Terminal. Não li os registos nem adicionei uma integração.

Com uma versão de teste posterior, também foi experimentado F5 com um ponto de interrupção em cada um de dois serviços: ambos foram depurados e pararam na respetiva linha, e **Parar** terminou-os. O resto de [Executar com F5](#run-with-f5) não foi experimentado.

Não experimentado: o botão para uma nova aplicação, o menu de um único projeto, os botões do dashboard e dos endpoints, o resultado de **Verificar o ambiente**, iniciar e parar recursos individuais, a página de opções, recursos em contentores, Windows e Linux.
