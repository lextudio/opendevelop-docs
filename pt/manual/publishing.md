# Publicar um programa

Quando o seu programa estiver pronto para os outros, o OpenDevelop pode criar o que eles instalam: uma imagem de disco para macOS, um pacote para Windows ou Linux, uma aplicação Android ou uma pasta para um servidor Web.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Publicar uma aplicação OpenAvalon](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## O que pode criar {#formats}

| Resultado | Para | Criado em |
|---|---|---|
| Imagem de disco (`.dmg`) ou aplicação (`.app`, também como `.zip`) | macOS | macOS |
| Pacote (`.msix`) | Windows e a Microsoft Store | Windows |
| Pacote (`.deb`) | Debian e Ubuntu | Linux ou macOS |
| Bundle (`.aab`) ou ficheiro para instalação direta (`.apk`) | Android e Google Play | Qualquer sistema |
| Pasta para um servidor Web | Browsers | Qualquer sistema |

O comando existe para programas que utilizam o OpenAvalon, para programas de ambiente de trabalho da Uno Platform e para projetos Android e de browser. Os pacotes para Windows e Linux precisam do `OpenAvalon.Sdk` 12.0.0-preview.236 ou mais recente.

Outros programas com janelas obtêm apenas os formatos para macOS, e só se tiverem como destino uma framework simples como `net10.0`. Um projeto para o WPF ou o Windows Forms da Microsoft, com um destino como `net10.0-windows`, não tem o comando: utilize `dotnet publish` no [Terminal](terminal.md). Um projeto ASP.NET Core tem [**Publicar para pasta**](web-projects.md#publish).

## Publicar {#publish}

1. No painel **Projetos**, clique com o botão direito no projeto e escolha **Publicar**.
2. **O que criar:** escolha o resultado. O que não pode ser criado no seu computador aparece a cinzento, com o motivo.
3. **Acerca da aplicação:** introduza o nome, o ID da aplicação, como `com.example.notes`, e a versão. Para um `.deb`, introduza também o **Responsável pela manutenção**, como `Name <name@example.com>`. Todos os que obtiverem o pacote o podem ler. Estes valores são guardados no ficheiro de projeto.
4. **Opções:** escolha o processador e [a assinatura](#signing). Estas escolhas são suas e não alteram o projeto.
5. Escolha a **Pasta para o resultado** e inicie. Um resultado anterior nessa pasta é mantido.
6. A última página apresenta os passos, com um visto e o tempo de cada um. Quando terminar, **Mostrar na pasta** abre a pasta.

Se falhar, o painel **Saída** mostra porquê.

A última página mostra também o comando: é um único `dotnet publish` com propriedades. Copie-o para fazer o mesmo num script ou em CI. As palavras-passe não estão nele.

Em macOS, **Personalizar** cria ficheiros no projeto, como `Platforms/macOS/Info.plist`, onde pode acrescentar mais informação. São utilizados a partir daí.

## Precisa de uma assinatura? {#signing}

Uma assinatura diz ao sistema quem criou o programa. Para um primeiro teste, pode passar sem uma sua:

| Para | Sem a sua assinatura | Com ela |
|---|---|---|
| macOS | O macOS bloqueia inicialmente a transferência. Os utilizadores permitem-na em **System Settings > Privacy & Security** | Abre-se normalmente, depois de a Apple a ter verificado |
| Windows | A Microsoft Store aceita o pacote e assina-o ela própria. Fora da Store, o Windows não o instala | O Windows instala-o onde o certificado é de confiança |
| Linux | Um `.deb` não é assinado | |
| Android | Uma chave de teste, apenas para experiências | O Google Play aceita-a |

As chaves e os certificados pertencem-lhe a si e não ao projeto. Estão em **Ferramentas > Opções > Ferramentas**, numa página para cada tipo. As palavras-passe são guardadas no armazenamento de segredos do seu sistema. Um computador Linux sem tal armazenamento pede a palavra-passe de cada vez.

### macOS {#macos}

Precisa de uma adesão paga ao Apple Developer Program e de uma chave do App Store Connect. Escolha **Adicionar equipa** junto a **Assinatura** e siga os passos. A chave precisa do acesso **Admin**, e a Apple só disponibiliza o seu ficheiro uma vez, por isso guarde-o num local seguro. O OpenDevelop guarda-o no porta-chaves do Mac. Este não é o início de sessão com o Xcode que as [aplicações iOS](ios-apps.md#sign-the-app) utilizam.

Se o seu Mac ainda não tiver um certificado **Developer ID Application**, o OpenDevelop guia-o pelo pedido. Depois assina o programa, envia-o à Apple para verificação e anexa a resposta ao resultado.

Os passos na última página são assinar, criar a imagem de disco, enviá-la à Apple, aguardar a verificação da Apple e anexar a resposta. Enquanto assina, conta os ficheiros, como "60 / 87". A verificação da Apple demora normalmente alguns minutos, por vezes mais.

- Se o macOS pedir a palavra-passe do porta-chaves, selecione **Always Allow**. Caso contrário, volta a pedir para cada ficheiro.
- O macOS não consegue assinar uma aplicação que tenha uma pasta com um ponto no nome junto ao programa, em `Contents/MacOS`. O OpenDevelop indica-o no início. Essas pastas pertencem a `Contents/Resources`.

Para uma aplicação que já compilou, utilize **Ferramentas > Assinar aplicação Mac**. Trabalha numa cópia e não altera a própria aplicação.

### Windows {#windows}

**Assinatura Windows** apresenta os seus certificados de assinatura de código. Se a chave estiver num token de assinatura, uma janela do token pode pedir o PIN.

**Criar certificado de teste** cria um certificado válido durante um ano. O OpenDevelop guarda-o num ficheiro, não no arquivo de certificados do Windows. O Windows só instala um pacote assinado com ele em computadores onde o certificado é de confiança: escolha **Guardar certificado**, leve o ficheiro para lá e confie nele você mesmo. O OpenDevelop não faz isso.

Para a Microsoft Store, escolha **Não assinado, para a Microsoft Store** e introduza o **Editor** que o Partner Center mostra.

### Android {#android}

**Assinatura Android** tem as suas chaves. **Adicionar chave Android** cria uma nova ou obtém uma de um ficheiro.

::: warning Guarde uma cópia da chave
Cada atualização de uma aplicação precisa da mesma chave anterior. Se perder a chave ou a respetiva palavra-passe, poderá não conseguir atualizar a aplicação. Utilize **Guardar uma cópia**.
:::

Remover uma chave da lista não elimina o respetivo ficheiro.

## O que foi experimentado {#what-was-tried}

Os programadores experimentaram estes antes do lançamento da 6.0.0:

| Resultado | O que foi experimentado |
|---|---|
| `.msix` | Criado com o assistente em Windows x64, não assinado. O programa nele arranca; o pacote não foi instalado |
| `.deb` | Criado com o assistente em Ubuntu 26.04 em ARM64, e o conteúdo verificado. O programa arranca. A instalação com `apt` não foi experimentada |
| `.app` e `.zip` | Criados em macOS com o mesmo comando, sem certificado. O programa não foi arrancado |
| `.apk` | Assinado com uma chave criada pelo OpenDevelop e verificado com o `apksigner` da Google. Não instalado |
| `.dmg`, `.aab`, pasta para um servidor Web | Não experimentado |
| Páginas de chaves Android e Windows | Adicionar, guardar e remover uma chave Android, em Windows e Ubuntu |

A assinatura com um certificado real da Apple foi experimentada uma vez em **Assinar aplicação Mac**. O certificado funcionou, mas o macOS recusou a aplicação, porque tinha uma pasta com um ponto no nome junto ao programa. A verificação da Apple não foi experimentada a partir desta janela nem a partir de **Publicar**.
