# Compilação

## Comandos de compilação {#build-commands}

| Para fazer isto | Comando | Atalho |
|---|---|---|
| Compilar o que mudou | **Compilar > Compilar solução** | Ctrl+Shift+B (Cmd+Shift+B no macOS) |
| Compilar tudo de novo | **Compilar > Recompilar solução** | Alt+F8 (Option+F8 no macOS) |
| Eliminar o resultado da compilação | **Compilar > Limpar solução** | |
| Parar uma compilação em curso | **Compilar > Abortar compilação** | |

**Abortar compilação** termina o `dotnet build` e tudo o que este arrancou. Não experimentei o comando para esta página.

Quando há um projeto selecionado, o menu **Compilar** também tem comandos só para esse projeto: Ctrl+B (Cmd+B no macOS) compila-o e Alt+F9 (Option+F9 no macOS) recompila-o.

A compilação utiliza o MSBuild do SDK .NET selecionado em **Ferramentas > Opções > Geral > SDK .NET**. Se um projeto tiver como destino uma versão do .NET que este SDK não suporta, selecione outro. Em Windows, pode em alternativa compilar com o MSBuild do Visual Studio, consulte [Ferramentas de compilação em Windows](installation.md#build-tools).

## Configurações {#configurations}

Uma solução tem normalmente uma configuração Debug, a melhor para encontrar erros, e uma configuração Release, que é otimizada. Escolha uma em **Compilar > Definir configuração** e a plataforma em **Compilar > Definir plataforma**. Para as adicionar ou alterar, escolha **Compilar > Editar configurações/plataformas**.

## Erros e saída {#errors-and-output}

O painel **Lista de erros** apresenta erros, avisos e mensagens. Faça duplo clique numa entrada para ir para o código. O painel **Saída** tem o texto completo da compilação; escolha a categoria **Compilar** se mostrar outra coisa. Se um painel não estiver visível, abra-o com **Ver > Lista de erros** ou **Ver > Saída**.

![O painel Lista de erros mostra um erro em Program.cs](../../manual/images/error-list.png)

## Pacotes {#packages}

**Projeto > Gerir pacotes** encontra, instala, atualiza e remove pacotes NuGet. Também mostra que pacotes estão obsoletos ou têm vulnerabilidades conhecidas. **Projeto > Restaurar pacotes** transfere os pacotes a que o projeto já faz referência; uma compilação também o faz quando é necessário.

A origem dos pacotes é definida em **Ferramentas > Opções > Gestão de pacotes > Origens de pacotes**. Consulte [pacotes NuGet](packages.md) para os passos.

## Opções de compilação {#build-options}

**Ferramentas > Opções > Geral > Projetos e soluções** define

- quantos projetos são compilados em simultâneo;
- quanto detalhe a compilação escreve no painel **Saída**;
- o que é compilado antes de um programa arrancar;
- se uma compilação para após o primeiro projeto que falhar.

Uma solução pode conter projetos que o OpenDevelop não conseguiu carregar. O final da saída da compilação indica-os, porque não foram compilados.

### Opções de um projeto {#project-options}

As opções de um único projeto estão em **Projeto > Opções do projeto**. Duas das suas páginas:

- **Compilação**, para C# e F#: as opções do compilador, como símbolos condicionais e otimização. Para F#, também chamadas em cauda, a versão da linguagem, tipos de referência anuláveis e outras opções.
- **Informações da assemblagem**, para C#: o título, a empresa, os direitos de autor, as versões e os restantes detalhes do ficheiro do programa. Se o projeto mantiver estes valores no código-fonte, a página indica-o e não altera nada.

Todas as páginas mostram os valores que a compilação realmente utiliza, também os de `Directory.Build.props`. Ao guardar, só é escrito o que alterou. Ainda não experimentei estas páginas.

## Se uma compilação não arrancar {#if-a-build-does-not-start}

Uma solução em modo restrito não pode ser compilada. Escolha **Ferramentas > Confiança na área de trabalho** se quiser confiar na respetiva pasta.
