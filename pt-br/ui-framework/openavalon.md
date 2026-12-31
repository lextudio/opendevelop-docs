# OpenAvalon

O [OpenAvalon](/pt-br/openavalon/) é uma distribuição de código aberto do WPF e do Windows Forms, mantida pela LeXtudio. Ele leva um modelo de programação familiar a destinos de desktop, dispositivos móveis e navegador. O OpenDevelop usa o OpenAvalon, e outros aplicativos podem usá-lo sem o OpenDevelop. Os pacotes são versões prévias, e a compatibilidade depende do aplicativo e da plataforma.

O OpenAvalon reúne o código de três projetos de código aberto de Wiesław Šoltés, LibreWPF, LibreWinForms e ProGPU, e acrescenta o nosso próprio trabalho de design e patches. Somos gratos por esses projetos: incorporamos o trabalho novo deles e oferecemos a eles as nossas alterações. Os pacotes se chamam `OpenAvalon.*` e se encaixam entre si, de modo que o seu programa faz referência apenas a eles.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Executar um programa WPF ou Windows Forms em todos os sistemas](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Como o texto é desenhado {#how-text-is-drawn}

O layout e as posições dos glifos vêm do mecanismo gráfico do próprio OpenAvalon, portanto as linhas quebram nos mesmos lugares em todos os modos. Apenas os pixels dos glifos diferem. Eles podem vir do rasterizador do sistema, e então se parecem com o texto de outros programas ali, ou do próprio OpenAvalon (ProGPU), e então têm a mesma aparência em todos os sistemas.

No Windows, isso se refere às janelas que o renderizador próprio do OpenAvalon desenha, o que é um modo opcional. Ali, as janelas WPF comuns usam o renderizador do próprio WPF.

| Sistema | Modo | Bom para | Limites | Como obtê-lo |
|---|---|---|---|---|
| Windows | **ClearType**, pelo DirectWrite: vermelho, verde e azul são cobertos separadamente | O texto mais nítido em telas LCD comuns a 100 %, e o que os programas WPF normalmente mostram | Precisa de uma janela opaca. Bordas coloridas aparecem quando o texto é ampliado, também em capturas de tela | Padrão se o ClearType estiver ativado no Windows; `UseClearType` = `true` |
| Windows | **Escala de cinza**, pelo DirectWrite: uma cobertura para cada pixel | Sem bordas coloridas. Também correto em janelas transparentes e em camadas em cache. A aparência do WinUI | Um pouco mais suave que o ClearType a 100 % | Padrão se o ClearType estiver desativado no Windows; `UseClearType` = `false` |
| macOS | **Core Text**, com suavização de fontes: uma cobertura para cada pixel | Próximo dos programas nativos do Mac, com traços um pouco mais pesados. Sem bordas coloridas. Lida com fontes variáveis | Aparência diferente do mesmo programa em outros sistemas | `UseNativeGlyphRasterization` = `true` |
| Linux, 64 bits | **FreeType**, sem hinting, com traços levemente reforçados | Próximo de outros programas Linux | Precisa de `libfreetype.so.6`. Fontes variáveis são desenhadas pelo OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Todos | **O do próprio OpenAvalon** | A mesma aparência em todos os sistemas | Aparência diferente dos outros programas do sistema | Padrão no macOS e no Linux; no Windows, `UseNativeGlyphRasterization` = `false`. Até agora, o único modo no iPad, no Android e no navegador |

Qual escolher:

- **Não defina nada no Windows** para um programa de desktop normal. **Escolha a escala de cinza** ali para janelas transparentes, ou quando você faz imagens do seu programa.
- **Ative o rasterizador do sistema** no macOS e no Linux quando o seu programa deve ter a aparência dos outros ali. O OpenDevelop o faz nos dois; no macOS, **Desenhar texto como no macOS** nas opções dele o desativa.
- **Escolha o do próprio OpenAvalon** quando ele precisa ter a mesma aparência em todo lugar.

### Definir o modo {#set-the-text-mode}

No arquivo de projeto:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Ou no código, com a classe `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` é definido das mesmas duas formas. Uma alteração aparece quando a janela é desenhada novamente.

### Quando outro modo assume {#when-another-mode-takes-over}

- Onde o ClearType não pode funcionar, o texto é desenhado em escala de cinza. `UseClearType` não muda nada fora do Windows, e o texto que pede ClearType ali é desenhado pelo próprio OpenAvalon.
- O OpenAvalon desenha os glifos que o rasterizador do sistema não desenha: texto rotacionado no Windows, e no macOS e no Linux glifos coloridos e tamanhos abaixo de 6 ou acima de 48 pixels físicos.
- `TextOptions.TextRenderingMode` em um elemento prevalece sobre as configurações.
- A variável de ambiente `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` desativa o rasterizador do sistema em todos os sistemas. Use-a para comparar.

No Windows, os desenvolvedores compararam os modos com o DirectWrite, com a fonte Inter de 12 a 24 pixels, em uma escala de 0 a 255: o ClearType difere em no máximo 4, a escala de cinza em no máximo 2 e o desenho próprio do OpenAvalon em 13 a 36 em média.

Esta seção descreve o OpenAvalon 12.0.0-preview.242. Compilei um programa com as duas configurações no macOS, mas não comparei os modos em cada sistema. A disponibilidade de fontes e os métodos de entrada variam conforme a plataforma. Consulte [Fontes, cores e temas](/pt-br/manual/appearance#editor-font) para as configurações de texto do OpenDevelop.

## WPF e Windows Forms em um mesmo programa {#wpf-and-windows-forms-in-one-program}

Um programa pode usar os dois frameworks, e o repositório tem um exemplo disso (`WpfWinFormsHello`). Eles compartilham parte da pilha abaixo deles, e ainda não toda ela:

| Camada | Estado |
|---|---|
| Texto e renderização | Compartilhada: os dois frameworks desenham por meio de `OpenAvalon.Rendering` e `OpenAvalon.Text` (fontes, shaping, rasterização de glifos, rich text) |
| Método de entrada e caixas de diálogo de arquivo | Compartilhados: uma única cópia do código atende ao WPF e ao Windows Forms |
| WebView2 | Compartilhado: os controles WPF e Windows Forms ficam sobre o mesmo núcleo do WebView2 |
| Acessibilidade no macOS | Compartilhada: uma única ponte para as APIs de acessibilidade nativas atende aos dois |
| Assemblies de runtime | Compartilhados: uma única cópia de `System.Private.Windows.Core` e de Accessibility |
| Área de transferência e arrastar e soltar com outros programas | Compartilhados a partir do 12.0.0-preview.225. No Windows, o WPF mantém o próprio código de área de transferência |
| Janelas e pop-ups, monitores, caixas de diálogo de mensagem, cor e fonte | Ainda não compartilhados: cada framework tem os seus |
| `WindowsFormsHost` (Windows Forms dentro do WPF) | Funciona no macOS e no Linux (arm64, Wayland e X11). No Windows, o formulário hospedado aparece na janela WPF; a entrada, o foco e o redimensionamento dentro dele não foram verificados |

Li isso na matriz de suporte do repositório e não executei os exemplos para esta página. "O rich text é compartilhado" é o projeto da pilha de texto; não o verifiquei separadamente.

## Usado todos os dias por um programa grande {#used-every-day-by-a-large-program}

O OpenDevelop é um programa WPF grande: um IDE com encaixe de janelas, um editor de código, designers, um terminal, um depurador e muitas janelas de ferramentas. Ele é executado no OpenAvalon no Windows, no macOS e no Linux, e os próprios testes dele iniciam o IDE real e o controlam: são executados no Windows e no Linux em integração contínua e, no macOS, no Mac do próprio desenvolvedor. Portanto, um problema de layout, entrada, texto, pop-ups ou janelas aparece primeiro no OpenDevelop e é corrigido no OpenAvalon. Isso é mais uso do que os próprios exemplos de um framework recebem. Não substitui o teste do seu próprio programa em cada destino.

## O que o OpenAvalon fornece {#what-openavalon-provides}

Além de executar programas WPF e Windows Forms no desktop, o OpenAvalon fornece:

| Recurso | O que ele oferece a você | Estado |
|---|---|---|
| Gerador de código-fonte XAML | Compila XAML em código, com caminhos de associação tipados onde um tipo de dados é fornecido | Executado no Windows, macOS, Linux, iOS e Android |
| C#, Visual Basic e F# igualmente | O SDK dá aos três o código de inicialização. O gerador de código-fonte XAML suporta Visual Basic com o mesmo gerador, que escreve Visual Basic, e F# com uma ferramenta do MSBuild. A rota do F# não tem expressões C# nem hot reload | Exemplos para F#, e para Visual Basic com o gerador e com XAML compilado (BAML), abrem a janela no macOS, no Windows e no Linux (x64 e ARM64). Que eles desenham corretamente foi verificado apenas no macOS |
| NativeAOT | XAML compilado com publicação nativa para os caminhos de aplicativo suportados | Um protótipo no macOS com Apple silicon; no iOS, um aplicativo foi compilado antecipadamente e executado no simulador e em um iPad; planejado em outros lugares. Nem todo recurso do WPF funciona com trimming ou AOT |
| Dispositivos móveis | Heads de iOS e Android que executam um aplicativo compartilhado | As execuções foram no simulador do iOS e no emulador do Android, portanto os telefones são uma versão prévia. O ritmo de quadros em um dispositivo Android e um build assinado para a loja não foram testados |
| Navegador | Um head de navegador: a mesma view WPF em um canvas WebGPU no WebAssembly, no .NET 11, com Mono AOT para publicação. Entrada, área de transferência, toque, cursor do mouse e métodos de entrada (por meio do TextCore) são encaminhados a partir da página | Uma versão prévia. O head não tem acessibilidade, web view, impressão, caixas de diálogo de arquivo nem Windows Forms. Testado no Chromium e no Safari no macOS e no Safari em um iPhone (primeiro quadro após cerca de 12 segundos com Mono AOT e Brotli). Precisa da carga de trabalho `wasm-tools` e de um navegador com WebGPU e exnref do WebAssembly (Chrome 137 ou posterior). Não testados: Firefox, um telefone Android real e um desktop Linux com GPU. Um navegador não tem fontes do sistema, portanto um aplicativo para chinês, japonês ou coreano serve a própria fonte |
| Conteúdo web | O controle `WebBrowser`, com a web view do sistema | Funciona no macOS, iOS e Android; não no Linux. Ele não tem `Document`, e a página dele fica acima de tudo o que o WPF desenha na janela |
| WebView2 | A API WebView2 nos namespaces da Microsoft, como `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) sobre a web view do sistema. É um subconjunto da API da Microsoft (37 de 127 tipos do núcleo), portanto o código compila sem alterações apenas quando usa esse subconjunto. O `WebBrowser` do WPF e do Windows Forms é executado sobre ela | A partir do preview.199: macOS, simulador do iOS, emulador do Android e Windows (x64 e ARM64), com cookies, objetos host, permissões, downloads e novas janelas. No Windows, o exemplo WPF passou em 40 de 42 verificações; as duas que falharam são sobre downloads, que estão incluídos, mas não totalmente verificados. O controle Windows Forms não foi testado no Windows. Não há backend para Linux nem para o navegador |
| Área de transferência e arrastar e soltar | Texto, HTML, RTF, imagens, arquivos e formatos próprios, trocados com outros programas, para WPF e Windows Forms | A partir do 12.0.0-preview.225, no Windows, macOS e Linux. Arrastar de e para outros programas não funciona em telefones nem no navegador. As [notas do OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) listam os limites. Testado no Windows, com um programa WPF e um Windows Forms: colar uma imagem da Ferramenta de Captura e soltar um arquivo do Explorador de Arquivos. Os outros formatos, arrastar para fora de um programa, o macOS e o Linux não foram testados |
| Impressão no WPF | CUPS no macOS e no Linux, a tela de impressão do sistema no iOS e no Android | Executado nesses sistemas. O Windows Forms imprime apenas no Windows |
| Acessibilidade | Pontes de plataforma dos automation peers do WPF para as APIs de acessibilidade nativas | Parcial no Windows, macOS, iOS e Android, e ausente no Linux e no navegador. Nenhum leitor de tela a qualificou ainda. Teste com a tecnologia assistiva que você suporta |
| `WindowsFormsHost` | Hospedagem do Windows Forms dentro do WPF | Funciona no macOS e no Linux (arm64). No Windows, o formulário hospedado aparece; a entrada, o foco e o redimensionamento não foram verificados |

Para os exemplos atuais e as configurações testadas, consulte o [repositório do OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples).

## Obter os pacotes {#get-the-packages}

[Usar os pacotes OpenAvalon](use-openavalon.md) explica a origem de pacotes, a versão do SDK e o gerador de código-fonte XAML.

## Relatar um problema {#report-a-problem}

Abra uma issue no [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Inclua a versão do pacote, o sistema operacional e a arquitetura, e um pequeno programa que reproduza o problema.
