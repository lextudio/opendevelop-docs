# Aspire

O [Aspire](https://aspire.dev/) inicia um conjunto de serviços a partir de um projeto C#, o **AppHost**. O suplemento Aspire cria esses aplicativos e os executa no OpenDevelop, com a sua própria ferramenta de linha de comando `aspire`.

> **Novo e em versão prévia.** O suplemento faz parte do lançamento `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o pelo **Gerenciador de Suplementos**, como [Suplementos extras](extra-addins.md) descreve.

## Do que você precisa {#what-you-need}

- A **CLI do Aspire**. Consulte [como instalá-la](https://aspire.dev/get-started/install-cli/). Usei a versão 17.0.2.
- O SDK do .NET.
- Docker ou Podman apenas para recursos executados em contêineres, como um cache Redis.

O OpenDevelop procura o `aspire` no caminho de **Ferramentas > Opções > Ferramentas > Aspire**, depois na variável `OD_ASPIRE`, depois no `PATH` e nas pastas de instalação usuais. A CLI usa o SDK do .NET que você escolheu em **Ferramentas > Opções > .NET SDK**. Em uma pasta em que você não confia, **Add Aspire Support**, **Run** e **Add an Integration** não são executados.

## Começar com o Aspire {#start-with-aspire}

**Um aplicativo novo.** Escolha **Arquivo > New Aspire App...**, ou o mesmo botão na janela do Aspire. Informe uma pasta e um nome. O OpenDevelop cria a solução inicial do Aspire (um AppHost, padrões de serviço, um front-end web e uma API), a abre e torna o AppHost o projeto de inicialização. Na primeira vez, os modelos também são baixados.

**Uma solução existente.** Escolha **Add Aspire Support...** no menu de contexto da solução ou de um projeto web e selecione os projetos que o Aspire inicia. Um novo projeto AppHost é adicionado à solução e se torna o projeto de inicialização. Se a solução já tiver um AppHost, os projetos são adicionados a ele. Os seus projetos de serviço não são alterados. Para conectar um serviço a outro, use você mesmo `WithReference` no código-fonte do AppHost.

## Executar com F5 {#run-with-f5}

Com o AppHost como projeto de inicialização, **F5** inicia o AppHost e os serviços .NET dele a partir do IDE, sem o comando `aspire`. Os contêineres e outros programas continuam sendo iniciados pelo Aspire.

- O depurador se anexa, desde o início do programa, a todo serviço que tem um ponto de interrupção ou que usa uma biblioteca que tem um. Ele depura o AppHost se o AppHost tiver um ponto de interrupção. Sem nenhum ponto de interrupção, nada é depurado, e a janela do Aspire informa isso.
- Para depurar apenas um projeto, clique com o botão direito nele na janela do Aspire e escolha **Debug This Project on F5**.
- Quando mais de um programa é depurado, consulte [Depurar vários programas](debugging.md#debug-several-programs).
- **Ctrl+F5** executa tudo sem o depurador. **Shift+F5** para o AppHost e todos os serviços.
- Um serviço que está fora da solução, ou um único arquivo C#, é executado, mas não é depurado.
- O navegador não abre sozinho. Use **Open the Aspire Dashboard** na janela do Aspire.
- A saída do AppHost fica no painel Saída, categoria **Aspire**. Se você depurar o AppHost, a saída Depurar também a tem, com o token de login do painel do Aspire. Remova o token antes de compartilhar essa saída.

## A janela do Aspire {#the-aspire-window}

Abra-a com **Ferramentas > Aspire...**. A linha abaixo da barra de ferramentas mostra a versão da CLI, o AppHost e se ele está em execução.

| Botão ou item de menu | O que faz |
|---|---|
| **Run** | Executa `aspire run` no Terminal. A lista então mostra os recursos com o estado, a integridade e os pontos de extremidade. |
| **Stop** | Para o AppHost e os recursos dele. |
| **Attach the Debugger** | Anexa ao projeto .NET selecionado. Os pontos de interrupção funcionam a partir daí, não desde o início do programa. |
| **Follow the Selected Resource's Logs** | Abre uma guia do Terminal com os logs. |
| **Add an Integration** | Executa `aspire add` no Terminal. |
| **Check Environment** | Executa `aspire doctor` e mostra o resultado em uma mensagem. |
| **Open the Aspire Dashboard** | Abre o painel do Aspire no seu navegador. |

O menu de contexto de um recurso também pode abri-lo no navegador e iniciar, parar, reiniciar ou reconstruir o recurso.

## O certificado HTTPS de desenvolvimento {#the-https-development-certificate}

**Run** nunca altera aquilo em que o seu computador confia. Se o Terminal disser que o certificado HTTPS de desenvolvimento não é confiável e você quiser confiar nele, execute isto você mesmo. O seu sistema pede a sua senha.

```bash
aspire certs trust
```

## Segredos {#secrets}

O comando `aspire describe` mostra todo o ambiente de cada recurso, incluindo os segredos. Leia a saída antes de copiá-la para um relato de erro.

## O que foi testado {#what-was-tried}

No macOS com Apple silicon, com uma versão de teste da 6.0.0 e a CLI do Aspire 17.0.2, sem um runtime de contêiner, por meio da automação do IDE. As verificações estão em `tests/check-aspire.py`.

- **Add Aspire Support** em uma solução com dois projetos web, **Run**, anexar o depurador e parar em um ponto de interrupção, e **Stop**.
- **Arquivo > New Aspire App**, executado como comando e não clicado com o mouse.
- **Follow Logs** e **Add an Integration** abriram as guias do Terminal. Não li os logs nem adicionei uma integração.

Com uma versão de teste posterior, também foi testado F5 com um ponto de interrupção em cada um de dois serviços: ambos foram depurados e pararam na linha, e **Stop** os encerrou. O restante de [Executar com F5](#run-with-f5) não foi testado.

Não testados: o botão para um aplicativo novo, o menu de um único projeto, os botões do painel do Aspire e dos pontos de extremidade, o resultado de **Check Environment**, iniciar e parar recursos individuais, a página de opções, recursos em contêineres, Windows e Linux.
