# Suplementos

Os suplementos adicionam funcionalidades ao OpenDevelop, como um designer ou uma linguagem. O OpenDevelop vem com muitos. O **Gerenciador de Suplementos** instala mais, e também pode atualizá-los e removê-los.

Abra-o com **Ferramentas > Gerenciador de Suplementos**.

![O Gerenciador de Suplementos](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Publicar um suplemento](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## As listas {#the-lists}

O gerenciador tem três listas:

- **Instalados** mostra os suplementos que você instalou. Selecione **Mostrar suplementos pré-instalados** para ver também os que vêm com o OpenDevelop.
- **Disponíveis** mostra os suplementos que você pode instalar.
- **Atualizações** mostra versões mais novas dos suplementos que você tem.

Digite na caixa **Pesquisar** para filtrar uma lista.

## Instalar um suplemento {#install-an-addin}

Selecione um suplemento em **Disponíveis** e escolha **Instalar**. Para instalar um suplemento a partir de um arquivo, escolha **Instalar do arquivo** e selecione o arquivo `.odaddin` ou `.addin` dele. Quando você abre um arquivo `.odaddin` com **Arquivo > Abrir > Arquivo**, o OpenDevelop também pergunta se deve instalá-lo; não testei isso. Uma alteração passa a valer depois que você reinicia o OpenDevelop. Um suplemento é desligado com **Desabilitar** e removido com **Desinstalar**.

## De onde vêm os suplementos {#where-addins-come-from}

O gerenciador lista os suplementos lançados no GitHub por repositórios em que você confia. O OpenDevelop 6.0 confia no `lextudio/opendevelop-addins` desde o início. Adicione outros em **Ferramentas > Opções > Suplementos > Repositórios confiáveis**, como `owner/repository`. **Ferramentas > Opções > Suplementos > Geral** tem a opção de procurar atualizações automaticamente.

Um suplemento é executado dentro do OpenDevelop com todos os seus direitos, portanto pode fazer tudo o que você pode. Confie apenas em repositórios cujos autores você conhece.

Um suplemento que não oferece suporte ao seu sistema é recusado quando você o instala, com uma mensagem que informa os sistemas com suporte.

## Suplementos do repositório opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

O repositório `lextudio/opendevelop-addins` publica os suplementos que não são distribuídos no pacote do OpenDevelop, como um cliente HTTP, um criador de perfil, cobertura de código, projetos C++ e o Workflow Designer. Eles são menos estáveis e recebem menos suporte do que os suplementos que vêm com o OpenDevelop. [Suplementos extras (versão prévia)](extra-addins.md) os lista e informa o que foi observado quando foram testados.

## Escreva o seu {#write-your-own}

Consulte o [guia de extensibilidade](../extensibility/README.md).
