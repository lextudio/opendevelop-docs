# A janela Opções

**Ferramentas > Opções** abre a janela com as configurações do OpenDevelop. Uma árvore à esquerda lista as páginas, agrupadas em categorias, e a página que você seleciona é mostrada à direita. Neste manual, **Ferramentas > Opções > Editor de Texto > Geral** significa: abra a janela, selecione **Editor de Texto** e depois **Geral**.

As páginas que você vê dependem do seu sistema e dos [suplementos](addins.md) que você tem. **macOS Window**, por exemplo, só existe no macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Conhecer o OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Geral {#general}

| Página | O que define |
|---|---|
| **Idioma da Interface com o Usuário** | O idioma dos menus e das janelas. A partir da 6.0.1, cada idioma tem o próprio nome na lista. A partir da versão 6.0.2, um [botão na linha de menus](installation.md#language-of-the-ide) oferece a mesma escolha. |
| **Aparência** | O estilo visual, a barra de status e as barras de ferramentas, e onde ficam as guias de documentos. |
| **Tema do IDE** | O tema claro, escuro ou azul das janelas. Consulte [Fontes, cores e temas](appearance.md). |
| **Teclado** | Os atalhos e, a partir da 6.0.1, o esquema de teclado. Consulte [Atalhos de teclado](shortcuts.md). |
| **Projetos e Soluções** | Como os projetos são compilados. Consulte [Compilação](building.md#build-options). |
| **.NET SDK** | O SDK que compila, depura e testa os seus projetos. Consulte [Instalar o OpenDevelop](installation.md#choose-the-net-sdk). |
| **Carregar/Salvar** | O carregamento de dados do usuário, a detecção de alterações feitas fora do IDE, a codificação padrão de arquivos e se os arquivos excluídos vão para a [lixeira](projects.md#delete). |
| **Janela de Saída** | O formato, a quebra de linha e a fonte do painel **Saída**. |
| **Lista de Tarefas** | As tags de comentário que o painel **Lista de Tarefas** coleta. |
| **Atualizações** | A verificação de versões mais novas. Consulte [Instalar o OpenDevelop](installation.md#updates). |

Um novo **Idioma da Interface com o Usuário** é aplicado sem reiniciar à barra de menus, aos títulos dos painéis, à barra de status, ao navegador de assemblies e ao painel **Chat**. Alternei entre inglês, chinês simplificado e japonês no macOS. Alguns textos mantêm o idioma antigo até você reiniciar, como a mensagem do Modo Restrito já mostrada na barra de status e o total no painel **Testes de unidade**.

**macOS Window** e **Terminal** são descritos em [Fontes, cores e temas](appearance.md). A categoria também tem **Recursos em Visualização**.

## Programação {#coding}

**Geração de Código fonte**, **Editar Cabeçalhos Padrões** e **Modelos de Código**. Os modelos são descritos em [Editar código](editor.md#code-templates).

## Editor de Texto {#text-editor}

**Assistente de Código**, **Geral**, **Marcadores e Réguas** e **Comportamento** são descritos em [Editar código](editor.md#display-options). **Tema de Sintaxe** e **Destaque** são descritos em [Fontes, cores e temas](appearance.md). A categoria também tem **Fontes e Cores**, **Opções XML**, **Esquemas XML** e **Editor WPF**.

## Ferramentas {#tools}

**Assinatura do iOS**, **Assinatura do Android** e **Assinatura do Windows** guardam as suas equipes, chaves e certificados. Consulte [Publicar um programa](publishing.md#signing) e [Assinar um aplicativo para iOS](ios-apps.md#sign-the-app).

**Ferramentas Externas** lista programas que você inicia a partir do OpenDevelop. **Referências de Serviço** define o caminho da ferramenta que cria referências de serviço. **Testes de unidade** tem as opções do [painel Testes de unidade](unit-testing.md).

## Gerenciamento de Pacotes {#package-management}

**Geral** e **Origens de Pacotes**. Consulte [Compilação](building.md#packages).

## Suplementos {#addins}

**Geral** e **Repositórios confiáveis**. Consulte [Suplementos](addins.md).

## Depuração {#debugging}

**Geral** pode aplicar alterações do Hot Reload toda vez que você salva; consulte [Depuração](debugging.md#change-code-while-it-runs). A categoria também tem **Símbolos**.

## Designers e controle de versão {#designers-and-version-control}

**Designer do Windows Forms** tem as páginas **Geral**, **Opções de Grade** e **Modelo de Localização**. **Superfície do designer** tem as opções do designer do WPF, e **Git AddIn**, as dos comandos do Git. Consulte [Designers visuais](designers.md) e [Git](git.md).
