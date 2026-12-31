# Traduzir ficheiros .resx

O Tradutor edita as traduções de uma aplicação. Abre um ficheiro de cultura, como `Text.fr.resx`, que está junto ao ficheiro com os textos originais, `Text.resx`. Escolha o separador **Tradutor** do ficheiro. Também edita ficheiros gettext `.po`.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Traduzir um programa](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## O que mostra {#what-it-shows}

Cada linha é um texto, com o original, a sua tradução e um estado. Um texto sem tradução está **Por traduzir**.

O Tradutor também verifica as traduções: marcadores de posição danificados, como um `{0}` perdido, as palavras de um glossário e traduções que diferem entre si. Mantém um estado de revisão, substitui texto após uma pré-visualização, mostra outra língua junto ao original para referência e pode traduzir as entradas em falta com o agente que escolheu no [Chat](chat.md). Traduzir envia os textos para o serviço desse agente. Leia as traduções automáticas antes de as distribuir.

## O que foi experimentado {#what-was-tried}

Em macOS com Apple silicon, com uma versão de teste da 6.0.0, através da automação do IDE: um ficheiro francês com um de dois textos traduzido foi contado como tal, o `{0}` perdido foi comunicado, e o Tradutor planeou a tradução do texto em falta. Não executei a tradução. O glossário, a revisão, a substituição e as funções de referência não foram experimentados, nem o Windows e o Linux.
