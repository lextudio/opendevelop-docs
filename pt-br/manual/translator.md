# Traduzir arquivos .resx

O Tradutor edita as traduções de um aplicativo. Ele abre um arquivo de cultura, como `Text.fr.resx`, que fica ao lado do arquivo com os textos originais, `Text.resx`. Escolha a guia **Tradutor** do arquivo. Ele também edita arquivos gettext `.po`.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Traduzir um programa](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## O que ele mostra {#what-it-shows}

Cada linha é um texto, com o original, a sua tradução e um estado. Um texto sem tradução está como **Não traduzido**.

O Tradutor também verifica as traduções: marcadores de posição quebrados, como um `{0}` perdido, as palavras de um glossário e traduções que diferem entre si. Ele mantém um estado de revisão, substitui texto após uma visualização, mostra outro idioma ao lado do original como referência e pode traduzir as entradas que faltam com o agente que você escolheu no [Chat](chat.md). Traduzir envia os textos ao serviço desse agente. Leia as traduções automáticas antes de distribuí-las.

## O que foi testado {#what-was-tried}

No macOS com Apple silicon, com uma versão de teste da 6.0.0, por meio da automação do IDE: um arquivo em francês com um de dois textos traduzido foi contado como tal, o `{0}` perdido foi relatado, e o Tradutor planejou a tradução do texto que faltava. Não executei a tradução. As funções de glossário, revisão, substituição e referência não foram testadas, nem o Windows e o Linux.
