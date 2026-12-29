# A Página Inicial e o menu Ajuda

A **Página Inicial** é aberta quando o OpenDevelop inicia sem uma solução ou um arquivo para abrir. Ela lista as soluções que você abriu antes.
O menu **Ajuda** tem os links para as páginas do projeto na Web, a verificação de atualizações e a janela Sobre.

Estas partes foram testadas com versões de teste da 6.0.0 no Windows e no macOS (Apple silicon).

## A Página Inicial {#the-start-page}

![A Página Inicial com quatro soluções recentes](../../manual/images/start-page.png)

A página é uma guia na área de documentos com estas partes:

- Uma faixa com o logotipo, o nome do produto, as palavras **The .NET Workbench** e, à direita, a versão.
- A caixa **Escolha o Projeto**. Ela lista suas soluções recentes. Cada entrada mostra o nome, a data da última alteração e o caminho. As soluções que não existem mais
  no disco são omitidas.
- Os botões **Abrir solução**, **Nova solução** e **Abrir repositório do GitHub...** abaixo da lista. Se você entrou no [GitHub](../../manual/github.md), seu nome aparece ao lado deles.
- A seção **Aprender**. Ela mostra os primeiros [guias passo a passo](walkthroughs.md) que você ainda não concluiu, tantos quantos couberem na janela. Escolha um para abrir as etapas dele no painel **Guias passo a passo**, ou **Todos os guias** para ver a lista completa. **Ocultar** remove a seção. Para trazê-la de volta, escolha **Ajuda > Guias passo a passo** e marque **Mostrar na página inicial** na parte inferior do painel.
- Na parte inferior, o aviso de direitos autorais e a declaração de que o OpenDevelop é licenciado sob a licença MIT.

### Abrir a página de novo {#open-the-page-again}

Escolha **Exibir > Mostrar página inicial**. Na inicialização, a página só é aberta quando nada mais é carregado. Segundo o código do programa, uma solução ou um arquivo que
você passa na linha de comando conta como carregado, e então não há Página Inicial; não testei isso. Não encontrei uma configuração que desative a página.

### Abrir uma solução recente {#open-a-recent-solution}

Clique no nome da solução, ou selecione a entrada dela e pressione Enter. A solução é aberta e a Página Inicial se fecha sozinha. Se você ainda não confia na pasta, o OpenDevelop pergunta primeiro se você [confia nos autores dela](../../manual/workspace-trust.md).

Um clique com o botão direito em uma entrada abre um menu com dois comandos:

- **Abrir pasta no Explorador de Arquivos** mostra a pasta da solução no gerenciador de arquivos do seu sistema.
- **Remover da lista de projetos recentes** tira a entrada da lista. Os arquivos da solução permanecem.

### Não testado {#not-tried}

**Abrir pasta no Explorador de Arquivos**, a página depois de entrar no GitHub e a página no Linux.

## O menu Ajuda {#the-help-menu}

O menu tem estas entradas:

| Entrada | O que faz |
|---|---|
| Ajuda contextual (F1) | Esmaecida no teste, em que nada estava aberto. Não foi testada em outros casos. |
| Tópicos de ajuda (Alt+F1) | Abre `https://github.com/lextudio/OpenDevelop/blob/master/README.md` no seu navegador, segundo a definição do menu. Não cliquei nela. |
| Guias passo a passo | Abre o painel com todos os [guias passo a passo](walkthroughs.md). |
| Web | Uma lista de links; veja abaixo. |
| Verificar Atualizações… | Procura um lançamento mais recente. Consulte [Instalação](installation.md#updates). |
| Sobre... | Abre a janela Sobre. |

O OpenDevelop não tem um visualizador de ajuda próprio: a entrada **Tópicos de ajuda** abre uma página da Web.

### O submenu Web {#the-web-submenu}

Os links são OpenDevelop no GitHub, Documentação, Downloads, Relatar um Problema, Contribuir, Avisos de Terceiros e Patrocinar o OpenDevelop, e depois
os projetos que são a base do OpenDevelop: AvalonEdit, AvalonDock, ILSpy, LibreWPF e SharpDbg. As entradas e seus endereços na Web vêm
da definição do menu. Eu não os abri.

### A janela Sobre {#the-about-window}

**Ajuda > Sobre...** abre **Sobre o OpenDevelop**. A guia **Sobre** diz o que é o OpenDevelop e lista a versão, a versão do .NET,
o sistema operacional, a cultura, se o processo é de 32 ou 64 bits e a memória usada. A guia **Informações de Versão** não foi aberta.
Abaixo das guias, ela mostra a versão e os direitos autorais. Cite esta janela quando relatar um problema; consulte
[Solução de problemas](troubleshooting.md).
