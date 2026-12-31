# C# Interactive e F# Interactive

Uma janela interativa executa código à medida que o introduz, sem um projeto. Utilize-a para experimentar uma expressão ou algumas linhas de um ficheiro. O OpenDevelop tem o **C# Interactive** e o **F# Interactive**, ambos no painel [**Terminal**](terminal.md).

Ambos fazem parte do OpenDevelop a partir da 6.0.0. As versões mais antigas não têm C# Interactive, e o F# Interactive delas precisa do `fsi.exe` do .NET Framework, pelo que não funciona em macOS e Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Experimentar logo o C#](walkthroughs/csharp-interactive.md), [Aprender F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Abrir uma {#open}

Escolha **Ver > C# Interactive** ou **Ver > F# Interactive**. É executada com o SDK .NET selecionado em **Ferramentas > Opções > SDK .NET**, consulte [SDK .NET](dotnet-sdks.md). Trabalha na pasta da solução aberta, ou na pasta aberta.

Isto executa código, pelo que não arranca enquanto a pasta estiver em modo restrito. Consulte [Confiança na área de trabalho](workspace-trust.md).

## Introduzir código {#enter-code}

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
- O que definir continua disponível para as entradas seguintes.
- Uma entrada incompleta continua na linha seguinte, que começa com um ponto. É executada quando estiver completa.
- O C# Interactive conhece os espaços de nomes de um novo projeto de consola, pelo que `List<int>` ou `File` não precisam de `using`.
- Em F#, termine uma entrada com `;;`.

## Enviar código do editor {#send-code}

Selecione código num ficheiro C# ou F# e prima **Alt+Enter**, ou escolha **Enviar para o C# Interactive** ou **Enviar para o F# Interactive** no menu do botão direito do editor ou no menu **Editar**. Num Mac, Alt é a tecla Option.

Sem seleção, o OpenDevelop envia a linha do cursor e move o cursor para a linha seguinte, pelo que pode premir a tecla repetidamente para percorrer um ficheiro. A janela abre-se se ainda não estiver aberta, e o teclado permanece no editor. Para F#, o OpenDevelop acrescenta o `;;`.

O C# Interactive não conhece o seu projeto: não tem referências aos tipos do próprio projeto nem aos respetivos pacotes.

## Comandos do C# Interactive {#commands}

| Comando ou tecla | O que faz |
|---|---|
| `#help` | Apresenta os comandos e mostra a pasta e a versão do .NET |
| `#reset` | Esquece tudo e começa de novo |
| `#clear` | Limpa o ecrã |
| `#r "path.dll"` | Adiciona uma referência |
| `#load "file.csx"` | Executa um ficheiro na janela |
| `#exit` | Termina-o |
| Tab | Completa um nome |
| Alt+Up, Alt+Down | Entradas anteriores e posteriores |
| Ctrl+C | Para o código em execução |

Se o código não parar no prazo de dois segundos após Ctrl+C, o C# Interactive arranca de novo e as respetivas variáveis perdem-se. Um ciclo infinito faz isto.

O F# Interactive é o `dotnet fsi` do SDK. `#help;;` apresenta os respetivos comandos e `#quit;;` termina-o. Envie código novamente para arrancar um novo.

Para parar em pontos de interrupção, depure o ficheiro em vez disso: consulte [Aplicações C# baseadas em ficheiro](projects.md#file-based-apps).

## O que experimentei {#what-i-tried}

Em macOS com Apple silicon e o SDK .NET 11, com uma versão de teste da 6.0.0: ambas as janelas, Alt+Enter linha a linha nas duas linguagens, um erro de C# e uma exceção, `#help`, Ctrl+C num ciclo infinito e arrancar de novo o F# Interactive após `#quit;;`. Não experimentei `#r`, `#load`, `#reset`, a conclusão, nem o Windows e o Linux.
