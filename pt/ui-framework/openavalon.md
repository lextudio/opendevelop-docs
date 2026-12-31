# OpenAvalon

O [OpenAvalon](/pt/openavalon/) é uma distribuição de código aberto do WPF e do Windows Forms, mantida pela LeXtudio. Leva um modelo de programação familiar a destinos de ambiente de trabalho, dispositivos móveis e browser. O OpenDevelop utiliza o OpenAvalon, e outras aplicações podem utilizá-lo sem o OpenDevelop. Os pacotes são versões de pré-visualização, e a compatibilidade depende da aplicação e da plataforma.

O OpenAvalon reúne o código de três projetos de código aberto de Wiesław Šoltés, LibreWPF, LibreWinForms e ProGPU, e acrescenta o nosso próprio trabalho de design e correções. Estamos gratos por estes projetos: integramos o seu novo trabalho e devolvemos-lhes as nossas alterações. Os pacotes chamam-se `OpenAvalon.*` e adequam-se uns aos outros, pelo que o seu programa só lhes faz referência a eles.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Executar um programa WPF ou Windows Forms em todos os sistemas](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Como o texto é desenhado {#how-text-is-drawn}

A disposição e as posições dos glifos vêm do motor gráfico do próprio OpenAvalon, pelo que as linhas quebram nos mesmos sítios em todos os modos. Só os píxeis dos glifos diferem. Podem vir do rasterizador do sistema, e então têm o aspeto do texto dos outros programas aí, ou do do próprio OpenAvalon (ProGPU), e então têm o mesmo aspeto em todos os sistemas.

Em Windows, isto diz respeito às janelas que o renderizador do próprio OpenAvalon desenha, o que é um modo opcional. As janelas WPF comuns utilizam aí o renderizador do próprio WPF.

| Sistema | Modo | Adequado para | Limites | Como obtê-lo |
|---|---|---|---|---|
| Windows | **ClearType**, pelo DirectWrite: vermelho, verde e azul são cobertos separadamente | O texto mais nítido em ecrãs LCD comuns a 100 %, e o que os programas WPF normalmente mostram | Precisa de uma janela opaca. Surgem contornos coloridos quando o texto é ampliado, também em capturas de ecrã | Predefinição se o ClearType estiver ativado no Windows; `UseClearType` = `true` |
| Windows | **Escala de cinzentos**, pelo DirectWrite: uma cobertura por cada píxel | Sem contornos coloridos. Também correto em janelas transparentes e em camadas em cache. O aspeto do WinUI | Um pouco mais suave do que o ClearType a 100 % | Predefinição se o ClearType estiver desativado no Windows; `UseClearType` = `false` |
| macOS | **Core Text**, com suavização de tipos de letra: uma cobertura por cada píxel | Próximo dos programas nativos do Mac, com hastes um pouco mais grossas. Sem contornos coloridos. Lida com tipos de letra variáveis | Tem um aspeto diferente do mesmo programa noutros sistemas | `UseNativeGlyphRasterization` = `true` |
| Linux, 64 bits | **FreeType**, sem hinting, com hastes ligeiramente reforçadas | Próximo de outros programas Linux | Precisa de `libfreetype.so.6`. Os tipos de letra variáveis são desenhados pelo OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Todos | **O do próprio OpenAvalon** | O mesmo aspeto em todos os sistemas | Tem um aspeto diferente dos outros programas do sistema | Predefinição em macOS e Linux; em Windows `UseNativeGlyphRasterization` = `false`. O único modo até agora no iPad, Android e no browser |

Qual escolher:

- **Não defina nada em Windows** para um programa de ambiente de trabalho normal. **Escolha a escala de cinzentos** aí para janelas transparentes, ou quando cria imagens do seu programa.
- **Ative o rasterizador do sistema** em macOS e Linux quando o seu programa deva ter o aspeto dos outros aí. O OpenDevelop fá-lo em ambos; em macOS, **Desenhar o texto à maneira do macOS** nas opções desativa-o.
- **Escolha o do próprio OpenAvalon** quando tiver de ter o mesmo aspeto em todo o lado.

### Definir o modo {#set-the-text-mode}

No ficheiro de projeto:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Ou em código, com a classe `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` é definido das mesmas duas formas. Uma alteração nota-se quando a janela é desenhada a seguir.

### Quando outro modo assume {#when-another-mode-takes-over}

- Onde o ClearType não pode funcionar, o texto é desenhado em escala de cinzentos. `UseClearType` não altera nada fora do Windows, e o texto que aí peça ClearType é desenhado pelo próprio OpenAvalon.
- O OpenAvalon desenha os glifos que o rasterizador do sistema não desenha: texto rodado em Windows e, em macOS e Linux, glifos a cores e tamanhos inferiores a 6 ou superiores a 48 píxeis físicos.
- `TextOptions.TextRenderingMode` num elemento prevalece sobre as definições.
- A variável de ambiente `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` desativa o rasterizador do sistema em todos os sistemas. Utilize-a para comparar.

Em Windows, os programadores compararam os modos com o DirectWrite, com o tipo de letra Inter de 12 a 24 píxeis, numa escala de 0 a 255: o ClearType difere no máximo 4, a escala de cinzentos no máximo 2 e o desenho do próprio OpenAvalon de 13 a 36 em média.

Esta secção descreve o OpenAvalon 12.0.0-preview.242. Compilei um programa com ambas as definições em macOS, mas não comparei os modos em cada sistema. A disponibilidade de tipos de letra e os métodos de introdução variam consoante a plataforma. Consulte [Tipos de letra, cores e temas](/pt/manual/appearance#editor-font) para as definições de texto do OpenDevelop.

## WPF e Windows Forms num único programa {#wpf-and-windows-forms-in-one-program}

Um programa pode utilizar ambas as frameworks, e o repositório tem um exemplo disso (`WpfWinFormsHello`). Partilham parte da pilha abaixo delas, mas ainda não toda:

| Camada | Estado |
|---|---|
| Texto e desenho | Partilhado: ambas as frameworks desenham através de `OpenAvalon.Rendering` e `OpenAvalon.Text` (tipos de letra, shaping, rasterização de glifos, texto formatado) |
| Método de introdução e janelas de ficheiros | Partilhado: uma única cópia do código serve o WPF e o Windows Forms |
| WebView2 | Partilhado: os controlos WPF e Windows Forms assentam no mesmo núcleo WebView2 |
| Acessibilidade em macOS | Partilhado: uma única ponte para as API de acessibilidade nativas serve ambos |
| Assemblagens de runtime | Partilhado: uma única cópia de `System.Private.Windows.Core` e Accessibility |
| Área de transferência e arrastar e largar com outros programas | Partilhado a partir da 12.0.0-preview.225. Em Windows, o WPF mantém o seu próprio código da área de transferência |
| Janelas e pop-ups, monitores, janelas de mensagem, cor e tipo de letra | Ainda não partilhado: cada framework tem o seu |
| `WindowsFormsHost` (Windows Forms dentro de WPF) | Funciona em macOS e Linux (arm64, Wayland e X11). Em Windows, o formulário alojado aparece na janela WPF; a introdução, o foco e o redimensionamento dentro dele não foram verificados |

Li isto na matriz de suporte do repositório, e não executei os exemplos para esta página. "O texto formatado é partilhado" é a conceção da pilha de texto; não a verifiquei separadamente.

## Utilizado todos os dias por um grande programa {#used-every-day-by-a-large-program}

O OpenDevelop é um grande programa WPF: um IDE com ancoragem, um editor de código, designers, um terminal, um depurador e muitas janelas de ferramentas. Funciona sobre o OpenAvalon em Windows, macOS e Linux, e os seus próprios testes arrancam o IDE real e controlam-no: são executados em Windows e Linux na integração contínua, e em macOS no próprio Mac do programador. Um problema de disposição, introdução, texto, pop-ups ou janelas manifesta-se por isso primeiro no OpenDevelop, e é corrigido no OpenAvalon. Isso é mais utilização do que a que os exemplos da própria framework têm. Não substitui o teste do seu próprio programa em cada destino.

## O que o OpenAvalon fornece {#what-openavalon-provides}

Além de executar programas WPF e Windows Forms no ambiente de trabalho, o OpenAvalon fornece:

| Funcionalidade | O que lhe dá | Estado |
|---|---|---|
| Gerador de código-fonte XAML | Compila XAML para código, com caminhos de ligação tipados quando é fornecido um tipo de dados | Executado em Windows, macOS, Linux, iOS e Android |
| C#, Visual Basic e F# por igual | O SDK dá aos três o código de arranque. O gerador de código-fonte XAML suporta o Visual Basic com o mesmo gerador, que escreve Visual Basic, e o F# com uma ferramenta MSBuild. A via F# não tem expressões C# nem hot reload | Os exemplos para F#, e para Visual Basic com o gerador e com XAML compilado (BAML), abrem a sua janela em macOS, Windows e Linux (x64 e ARM64). Que desenham corretamente foi verificado apenas em macOS |
| NativeAOT | XAML compilado com publicação nativa para os caminhos de aplicação suportados | Um protótipo em macOS com Apple silicon; no iOS, uma aplicação foi compilada antecipadamente e executada no simulador e num iPad; planeado noutros sistemas. Nem todas as funcionalidades do WPF funcionam com trimming ou AOT |
| Dispositivos móveis | Heads iOS e Android que executam uma aplicação partilhada | As execuções foram no simulador iOS e no emulador Android, pelo que os telemóveis estão em pré-visualização. A cadência de fotogramas num dispositivo Android e uma compilação assinada para a loja não foram experimentadas |
| Browser | Um head para browser: a mesma vista WPF numa tela WebGPU em WebAssembly, em .NET 11, com Mono AOT para publicação. A introdução, a área de transferência, o toque, o cursor do rato e os métodos de introdução (através do TextCore) são reencaminhados da página | Uma versão de pré-visualização. O head não tem acessibilidade, vista Web, impressão, janelas de ficheiros nem Windows Forms. Experimentado no Chromium e no Safari em macOS e no Safari num iPhone (primeiro fotograma após cerca de 12 segundos com Mono AOT e Brotli). Precisa da carga de trabalho `wasm-tools` e de um browser com WebGPU e WebAssembly exnref (Chrome 137 ou posterior). Não experimentados: Firefox, um telemóvel Android real e um ambiente de trabalho Linux com GPU. Um browser não tem tipos de letra de sistema, pelo que uma aplicação para chinês, japonês ou coreano disponibiliza o seu próprio tipo de letra |
| Conteúdo Web | O controlo `WebBrowser`, com a vista Web do sistema | Funciona em macOS, iOS e Android; não em Linux. Não tem `Document`, e a sua página fica por cima de tudo o resto que o WPF desenha na janela |
| WebView2 | A API WebView2 nos espaços de nomes da Microsoft, como `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) sobre a vista Web do sistema. É um subconjunto da API da Microsoft (37 de 127 tipos do núcleo), pelo que o código só compila sem alterações quando utiliza esse subconjunto. O `WebBrowser` do WPF e do Windows Forms funciona sobre ela | A partir da preview.199: macOS, o simulador iOS, o emulador Android e Windows (x64 e ARM64), com cookies, objetos de anfitrião, permissões, transferências e novas janelas. Em Windows, o exemplo WPF passou 40 de 42 verificações; as duas que falharam são sobre transferências, que estão incluídas mas não totalmente verificadas. O controlo Windows Forms não foi experimentado em Windows. Não há backend para Linux nem para o browser |
| Área de transferência e arrastar e largar | Texto, HTML, RTF, imagens, ficheiros e formatos próprios, trocados com outros programas, para WPF e Windows Forms | A partir da 12.0.0-preview.225, em Windows, macOS e Linux. O arrasto de e para outros programas não funciona em telemóveis nem no browser. As [notas do OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) indicam os limites. Experimentado em Windows, com um programa WPF e um Windows Forms: colar uma imagem da Ferramenta de Recorte e largar um ficheiro do Explorador de Ficheiros. Os outros formatos, arrastar para fora de um programa, o macOS e o Linux não foram experimentados |
| Impressão em WPF | CUPS em macOS e Linux, o ecrã de impressão do sistema no iOS e Android | Executado nesses sistemas. O Windows Forms só imprime em Windows |
| Acessibilidade | Pontes de plataforma dos peers de automação do WPF para as API de acessibilidade nativas | Parcial em Windows, macOS, iOS e Android, e ausente em Linux e no browser. Ainda nenhum leitor de ecrã o qualificou. Teste com a tecnologia de apoio que suporta |
| `WindowsFormsHost` | Alojar Windows Forms dentro de WPF | Funciona em macOS e Linux (arm64). Em Windows, o formulário alojado aparece; a introdução, o foco e o redimensionamento não foram verificados |

Para ver os exemplos atuais e as respetivas configurações testadas, consulte o [repositório do OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples).

## Obter os pacotes {#get-the-packages}

[Utilizar os pacotes OpenAvalon](use-openavalon.md) explica a origem de pacotes, a versão do SDK e o gerador de código-fonte XAML.

## Comunicar um problema {#report-a-problem}

Abra um issue no [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Inclua a versão do pacote, o sistema operativo e a arquitetura, e um pequeno programa que reproduza o problema.
