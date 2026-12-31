# Compilação

## Comandos de compilação {#build-commands}

| Para fazer isto | Comando | Atalho |
|---|---|---|
| Compilar o que mudou | **Compilar > Compilar Solução** | Ctrl+Shift+B (Cmd+Shift+B no macOS) |
| Compilar tudo novamente | **Compilar > Reconstruir Solução** | Alt+F8 (Option+F8 no macOS) |
| Excluir a saída da compilação | **Compilar > Limpar Solução** | |
| Interromper uma compilação em andamento | **Compilar > Cancelar compilação** | |

**Cancelar compilação** encerra o `dotnet build` e tudo o que ele iniciou. Não testei o comando para esta página.

Quando um projeto está selecionado, o menu **Compilar** também tem comandos somente para esse projeto: Ctrl+B (Cmd+B no macOS) o compila, e Alt+F9 (Option+F9 no macOS) o reconstrói.

A compilação usa o MSBuild do SDK do .NET selecionado em **Ferramentas > Opções > Geral > .NET SDK**. Se um projeto tiver como destino uma versão do .NET que esse SDK não suporta, selecione outro. No Windows, você pode compilar com o MSBuild do Visual Studio em vez disso; consulte [Build Tools no Windows](installation.md#build-tools).

## Configurações {#configurations}

Uma solução normalmente tem uma configuração Debug, que é a melhor para encontrar erros, e uma configuração Release, que é otimizada. Escolha uma em **Compilar > Definir configuração**, e a plataforma em **Compilar > Definir plataforma**. Para adicioná-las ou alterá-las, escolha **Compilar > Editar configurações/plataformas**.

## Erros e saída {#errors-and-output}

O painel **Lista de Erros** lista erros, avisos e mensagens. Clique duas vezes em uma entrada para ir até o código. O painel **Saída** tem o texto completo da compilação; escolha a categoria **Compilar** se ele estiver mostrando outra coisa. Se um painel não estiver visível, abra-o com **Exibir > Lista de Erros** ou **Exibir > Saída**.

![O painel Lista de Erros mostra um erro em Program.cs](../../manual/images/error-list.png)

## Pacotes {#packages}

**Projeto > Gerenciar Pacotes** localiza, instala, atualiza e remove pacotes NuGet. Ele também mostra quais pacotes estão obsoletos ou têm vulnerabilidades conhecidas. **Projeto > Restaurar Pacotes** baixa os pacotes que o projeto já referencia; uma compilação também faz isso quando necessário.

A origem dos pacotes é definida em **Ferramentas > Opções > Gerenciamento de Pacotes > Origens de Pacotes**. Consulte [Pacotes NuGet](packages.md) para ver os passos.

## Opções de compilação {#build-options}

**Ferramentas > Opções > Geral > Projetos e Soluções** define

- quantos projetos são compilados ao mesmo tempo;
- quantos detalhes a compilação grava no painel **Saída**;
- o que é compilado antes de um programa ser iniciado;
- se uma compilação para depois do primeiro projeto que falha.

Uma solução pode conter projetos que o OpenDevelop não conseguiu carregar. O fim da saída da compilação os nomeia, porque eles não foram compilados.

### Opções de um projeto {#project-options}

As opções de um único projeto estão em **Projeto > Opções do Projeto**. Duas de suas páginas:

- **Compilando**, para C# e F#: as opções do compilador, como símbolos condicionais e otimização. Para F#, também chamadas de cauda, a versão da linguagem, tipos de referência anuláveis e outros sinalizadores.
- **Informações do Assembly**, para C#: o título, a empresa, os direitos autorais, as versões e os outros detalhes do arquivo do programa. Se o projeto mantiver esses valores no código-fonte, a página informa isso e não altera nada.

Todas as páginas mostram os valores que a compilação realmente usa, inclusive os de `Directory.Build.props`. Salvar grava apenas o que você alterou. Ainda não testei essas páginas.

## Se uma compilação não começar {#if-a-build-does-not-start}

Uma solução no Modo Restrito não pode ser compilada. Escolha **Ferramentas > Confiança do Workspace** se quiser confiar na pasta dela.
