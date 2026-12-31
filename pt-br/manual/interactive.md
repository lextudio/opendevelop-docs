# C# e F# Interactive

Uma janela interativa executa o código à medida que você o digita, sem um projeto. Use-a para experimentar uma expressão ou algumas linhas de um arquivo. O OpenDevelop tem o **C# Interactive** e o **F# Interactive**, ambos no painel [**Terminal**](terminal.md).

Os dois fazem parte do OpenDevelop a partir da 6.0.0. Versões mais antigas não têm o C# Interactive, e o F# Interactive delas precisa do `fsi.exe` do .NET Framework, portanto não funciona no macOS nem no Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Testar C# na hora](walkthroughs/csharp-interactive.md), [Aprender F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Abrir uma {#open}

Escolha **Exibir > C# Interactive** ou **Exibir > F# Interactive**. Ela é executada com o SDK do .NET selecionado em **Ferramentas > Opções > .NET SDK**; consulte [SDKs do .NET](dotnet-sdks.md). Ela trabalha na pasta da solução aberta, ou na pasta aberta.

Isso executa código, portanto não é iniciado enquanto a pasta está no Modo Restrito. Consulte [Confiança do Workspace](workspace-trust.md).

## Digitar código {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- Em C#, omita o último ponto e vírgula para ver o valor de uma expressão. Uma linha com ponto e vírgula não mostra nada.
- O que você define continua disponível para as próximas entradas.
- Uma entrada incompleta continua na próxima linha, que começa com um ponto. Ela é executada quando está completa.
- O C# Interactive conhece os namespaces de um novo projeto de console, portanto `List<int>` ou `File` não precisam de `using`.
- Em F#, termine uma entrada com `;;`.

## Enviar código do editor {#send-code}

Selecione o código em um arquivo C# ou F# e pressione **Alt+Enter**, ou escolha **Enviar para o C# Interactive** ou **Enviar para o F# Interactive** no menu do botão direito do editor ou no menu **Editar**. No Mac, Alt é a tecla Option.

Sem uma seleção, o OpenDevelop envia a linha do cursor e move o cursor para a próxima linha, então você pode pressionar a tecla repetidamente para percorrer um arquivo. A janela se abre se ainda não estiver aberta, e o teclado permanece no editor. Para F#, o OpenDevelop adiciona o `;;`.

O C# Interactive não conhece o seu projeto: ele não tem referências aos tipos do próprio projeto nem aos pacotes dele.

## Comandos do C# Interactive {#commands}

| Comando ou tecla | O que faz |
|---|---|
| `#help` | Lista os comandos e mostra a pasta e a versão do .NET |
| `#reset` | Esquece tudo e começa de novo |
| `#clear` | Limpa a tela |
| `#r "path.dll"` | Adiciona uma referência |
| `#load "file.csx"` | Executa um arquivo na janela |
| `#exit` | Encerra a janela |
| Tab | Completa um nome |
| Alt+Up, Alt+Down | Entradas anteriores e posteriores |
| Ctrl+C | Interrompe o código em execução |

Se o código não parar dentro de dois segundos após Ctrl+C, o C# Interactive reinicia, e as variáveis dele são perdidas. Um loop infinito faz isso.

O F# Interactive é o `dotnet fsi` do SDK. `#help;;` lista os comandos dele, e `#quit;;` o encerra. Envie código novamente para iniciar um novo.

Para parar em pontos de interrupção, depure o arquivo: consulte [Aplicativos C# baseados em arquivo](projects.md#file-based-apps).

## O que testei {#what-i-tried}

No macOS com Apple silicon e SDK do .NET 11, com uma versão de teste da 6.0.0: as duas janelas, Alt+Enter por linha nas duas linguagens, um erro de C# e uma exceção, `#help`, Ctrl+C em um loop infinito e iniciar o F# Interactive novamente depois de `#quit;;`. Não testei `#r`, `#load`, `#reset`, a conclusão de código, nem o Windows e o Linux.
