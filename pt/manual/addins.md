# Suplementos

Os suplementos acrescentam funcionalidades ao OpenDevelop, como um designer ou uma linguagem. O OpenDevelop vem com muitos. O **Gestor de suplementos** instala mais, e também os pode atualizar e remover.

Abra-o em **Ferramentas > Gestor de suplementos**.

![O Gestor de suplementos](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Publicar um suplemento](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## As listas {#the-lists}

O gestor tem três listas:

- **Instalados** mostra os suplementos que instalou. Selecione **Mostrar suplementos pré-instalados** para ver também os que vêm com o OpenDevelop.
- **Disponíveis** mostra os suplementos que pode instalar.
- **Atualizações** mostra versões mais recentes dos suplementos que tem.

Escreva na caixa **Procurar** para filtrar uma lista.

## Instalar um suplemento {#install-an-addin}

Selecione um suplemento em **Disponíveis** e escolha **Instalar**. Para instalar um suplemento a partir de um ficheiro, escolha **Instalar a partir de arquivo** e selecione o respetivo ficheiro `.odaddin` ou `.addin`. Quando abre um ficheiro `.odaddin` com **Ficheiro > Abrir > Ficheiro**, o OpenDevelop também pergunta se o quer instalar; não experimentei isso. Uma alteração produz efeito depois de reiniciar o OpenDevelop. Um suplemento é desativado com **Desativar** e removido com **Desinstalar**.

## De onde vêm os suplementos {#where-addins-come-from}

O gestor apresenta os suplementos publicados no GitHub por repositórios em que confia. O OpenDevelop 6.0 confia inicialmente em `lextudio/opendevelop-addins`. Adicione outros em **Ferramentas > Opções > Suplementos > Repositórios de confiança**, como `owner/repository`. **Ferramentas > Opções > Suplementos > Geral** tem a opção para procurar atualizações automaticamente.

Um suplemento é executado dentro do OpenDevelop com todos os seus direitos, pelo que pode fazer tudo o que o utilizador pode. Confie apenas em repositórios cujos autores conhece.

Um suplemento que não suporte o seu sistema é recusado quando o instala, com uma mensagem que indica os sistemas suportados.

## Suplementos do repositório opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

O repositório `lextudio/opendevelop-addins` publica os suplementos que não são distribuídos no pacote do OpenDevelop, como um cliente HTTP, um profiler, cobertura de código, projetos C++ e o Workflow Designer. São menos estáveis e têm menos suporte do que os suplementos que vêm com o OpenDevelop. [Suplementos adicionais (pré-visualização)](extra-addins.md) apresenta-os e o que se viu quando foram experimentados.

## Escrever o seu {#write-your-own}

Consulte o [guia de extensibilidade](../extensibility/README.md).
