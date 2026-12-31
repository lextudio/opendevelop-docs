# Como o código recebe suas cores

Esta página explica de onde vêm as cores no editor. Para alterá-las, consulte [Fontes, cores e temas](appearance.md#colors-of-the-code).

## Duas camadas {#two-layers}

As cores de um arquivo vêm de duas camadas, uma sobre a outra.

**A gramática.** Toda linguagem que tem cores, inclusive C#, é colorida por uma gramática TextMate: o mesmo tipo de gramática que o VS Code usa. A gramática lê o texto e atribui tipos às palavras-chave, strings, comentários e outras partes. O tema de sintaxe selecionado transforma cada tipo em uma cor. O editor escolhe a gramática pela extensão do arquivo, portanto um arquivo com uma extensão desconhecida não tem cores.

**O serviço de linguagem.** Para C# e algumas outras linguagens, o serviço de linguagem sabe mais do que a gramática: ele sabe qual nome é uma classe, um struct, um método ou um campo. Ele pinta esses nomes por cima das cores da gramática.

O serviço de linguagem precisa do projeto e das referências dele. Em uma solução no Modo Restrito, ele não é executado, então restam apenas as cores da gramática; consulte [Por que o OpenDevelop pergunta se você confia em uma pasta](workspace-trust.md).

## O que cada configuração altera {#what-each-setting-changes}

| Configuração | Altera |
|---|---|
| **Editor de Texto > Tema de Sintaxe** | As cores das duas camadas |
| **Editor de Texto > Destaque** | As cores ao redor do código: fundo, texto normal, seleção, números de linha, marcadores |
| **Editor de Texto > Temas de Sintaxe Personalizados** | Os seus próprios temas para as duas camadas, criados a partir de uma cópia ou de uma importação |

As duas camadas tomam as cores do tema de sintaxe. Para um nome, como o de uma classe ou de um parâmetro, o editor usa a primeira cor que encontra: a cor definida em um tema personalizado para esse tipo de nome, depois a cor do tema para o tipo de código correspondente e, por fim, uma cor fixa.

## Vindo do SharpDevelop {#coming-from-sharpdevelop}

O SharpDevelop coloria o código com as próprias definições `.xshd`. O OpenDevelop não as usa mais e não lê arquivos `.xshd`. Uma linguagem sem gramática TextMate não tem cores.
