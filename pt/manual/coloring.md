# Como o código recebe as cores

Esta página explica de onde vêm as cores no editor. Para as alterar, consulte [Tipos de letra, cores e temas](appearance.md#colors-of-the-code).

## Duas camadas {#two-layers}

As cores de um ficheiro vêm de duas camadas, uma sobre a outra.

**A gramática.** Cada linguagem que tem cores, incluindo C#, é colorida por uma gramática TextMate: o mesmo tipo de gramática que o VS Code utiliza. A gramática lê o texto e atribui às palavras-chave, cadeias de carateres, comentários e outras partes os respetivos tipos. O tema de sintaxe selecionado transforma cada tipo numa cor. O editor escolhe a gramática pela extensão do ficheiro, pelo que um ficheiro com uma extensão desconhecida não tem cores.

**O serviço de linguagem.** Para C# e algumas outras linguagens, o serviço de linguagem sabe mais do que a gramática: sabe que nome é uma classe, uma estrutura, um método ou um campo. Pinta estes nomes sobre as cores da gramática.

O serviço de linguagem precisa do projeto e das respetivas referências. Numa solução em modo restrito não é executado, pelo que só restam as cores da gramática; consulte [Porque o OpenDevelop pergunta se confia numa pasta](workspace-trust.md).

## O que cada definição altera {#what-each-setting-changes}

| Definição | Altera |
|---|---|
| **Editor de texto > Tema de sintaxe** | As cores de ambas as camadas |
| **Editor de texto > Realce** | As cores em torno do código: fundo, texto normal, seleção, números de linha, marcadores |
| **Editor de texto > Temas de sintaxe personalizados** | Os seus próprios temas para ambas as camadas, criados a partir de uma cópia ou de uma importação |

Ambas as camadas obtêm as cores do tema de sintaxe. Para um nome, como uma classe ou um parâmetro, o editor utiliza a primeira cor que encontrar: a cor definida num tema personalizado para esse tipo de nome, depois a cor do tema para o tipo de código correspondente e, por fim, uma cor fixa.

## Para quem vem do SharpDevelop {#coming-from-sharpdevelop}

O SharpDevelop coloria o código com as suas próprias definições `.xshd`. O OpenDevelop já não as utiliza e não lê ficheiros `.xshd`. Uma linguagem sem uma gramática TextMate não tem cores.
