# OpenWharf {#openwharf}

O OpenWharf gerencia contêineres. É o suplemento Container Manager do OpenDevelop separado, sem o IDE. Leia primeiro [Ferramentas independentes](README.md) para saber em que estado ele está: foi compilado e testado apenas no macOS com Apple silicon, e ainda não há nada para baixar.

## O que você pode fazer {#what-you-can-do}

- Ver e gerenciar contêineres, imagens, volumes e redes.
- Ver quanto espaço eles usam e limpar o que você não precisa mais.
- Abrir uma pasta com arquivos Dockerfile e Compose e editá-los no editor de código. O editor aceita os mesmos nomes de arquivo que [o IDE](../manual/dockerfile.md#which-files).
- Seguir as linhas de um Dockerfile ou arquivo Compose até as imagens e os contêineres que elas nomeiam. Isso é feito com o CodeLens acima das linhas.

## O que ele não tem {#what-it-does-not-have}

O OpenWharf mostra apenas as janelas de que essas tarefas precisam: o editor, a exibição de pastas, um terminal, opções e temas. Não há projetos, compilações nem depurador.

## Não testado {#not-tried}

- Windows e Linux.
- Como ele se comporta com um mecanismo de contêiner diferente do que eu usei. Esta página ainda não aponta um requisito.

## Consulte também {#see-also}

- [Destaque e conclusão de Dockerfile](../manual/dockerfile.md): o mesmo suporte do editor dentro do IDE.
