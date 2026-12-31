# OpenWharf {#openwharf}

O OpenWharf gere contentores. É o suplemento Container Manager do OpenDevelop por si só, sem o IDE. Leia primeiro [Ferramentas autónomas](README.md) para saber em que estado está: foi compilado e experimentado apenas em macOS com Apple silicon, e ainda não há nada para transferir.

## O que pode fazer {#what-you-can-do}

- Ver e gerir contentores, imagens, volumes e redes.
- Ver quanto espaço utilizam e limpar o que já não precisa.
- Abrir uma pasta com ficheiros Dockerfile e Compose e editá-los no editor de código. O editor reconhece os mesmos nomes de ficheiro que [o IDE](../manual/dockerfile.md#which-files).
- Seguir as linhas de um ficheiro Dockerfile ou Compose até às imagens e contentores que indicam. Isto é feito com CodeLens acima das linhas.

## O que não tem {#what-it-does-not-have}

O OpenWharf mostra apenas as janelas de que estas tarefas precisam: o editor, a vista de pastas, um terminal, opções e temas. Não há projetos, compilações nem depurador.

## Não experimentado {#not-tried}

- Windows e Linux.
- Como se comporta com um motor de contentores diferente do que utilizei. Esta página ainda não indica um requisito.

## Consulte também {#see-also}

- [Realce e conclusão de Dockerfile](../manual/dockerfile.md): o mesmo suporte no editor dentro do IDE.
