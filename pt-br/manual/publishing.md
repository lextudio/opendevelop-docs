# Publicar um programa

Quando o seu programa estiver pronto para outras pessoas, o OpenDevelop pode criar o que elas instalam: uma imagem de disco para macOS, um pacote para Windows ou Linux, um aplicativo para Android ou uma pasta para um servidor web.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Publique um aplicativo OpenAvalon](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## O que você pode criar {#formats}

| Resultado | Para | Criado em |
|---|---|---|
| Imagem de disco (`.dmg`) ou aplicativo (`.app`, também como `.zip`) | macOS | macOS |
| Pacote (`.msix`) | Windows e a Microsoft Store | Windows |
| Pacote (`.deb`) | Debian e Ubuntu | Linux ou macOS |
| Pacote (`.aab`) ou arquivo para instalação direta (`.apk`) | Android e Google Play | Qualquer sistema |
| Pasta para um servidor web | Navegadores | Qualquer sistema |

O comando existe para programas que usam o OpenAvalon, para programas Uno Platform para desktops e para projetos Android e de navegador. Os pacotes para Windows e Linux precisam do `OpenAvalon.Sdk` 12.0.0-preview.236 ou mais recente.

Outros programas com janelas recebem apenas os formatos para macOS, e somente se tiverem como destino um framework simples, como `net10.0`. Um projeto para o WPF ou o Windows Forms da Microsoft, com um destino como `net10.0-windows`, não tem o comando: use `dotnet publish` no [Terminal](terminal.md). Um projeto ASP.NET Core tem [**Publicar em Pasta...**](web-projects.md#publish).

## Publicar {#publish}

1. No painel **Projetos**, clique com o botão direito no projeto e escolha **Publicar…**.
2. **O que criar:** escolha o resultado. O que não pode ser criado no seu computador fica em cinza, com o motivo.
3. **Sobre o aplicativo:** informe o nome, o ID do aplicativo, como `com.example.notes`, e a versão. Para um `.deb`, informe também o **Mantenedor**, como `Name <name@example.com>`. Todos que receberem o pacote podem lê-lo. Esses valores são salvos no arquivo de projeto.
4. **Opções:** escolha o processador e [a assinatura](#signing). Essas escolhas são suas e não alteram o projeto.
5. Escolha a **Pasta para o resultado** e inicie. Um resultado anterior nessa pasta é mantido.
6. A última página lista os passos, com uma marca e o tempo de cada um. Quando terminar, **Mostrar na pasta** abre a pasta.

Se falhar, o painel **Saída** mostra o motivo.

A última página também mostra o comando: é um `dotnet publish` com propriedades. Copie-o para fazer o mesmo em um script ou em CI. As senhas não estão nele.

No macOS, **Personalizar…** cria arquivos no projeto, como `Platforms/macOS/Info.plist`, nos quais você pode acrescentar mais informações. Eles passam a ser usados a partir daí.

## Você precisa de uma assinatura? {#signing}

Uma assinatura informa ao sistema quem fez o programa. Para um primeiro teste, você pode dispensar uma própria:

| Para | Sem a sua própria assinatura | Com ela |
|---|---|---|
| macOS | O macOS bloqueia o download no início. Os usuários o liberam em **Ajustes do Sistema > Privacidade e Segurança** | Ele abre normalmente, depois que a Apple o verificou |
| Windows | A Microsoft Store recebe o pacote e o assina ela mesma. Fora da Store, o Windows não o instala | O Windows o instala onde o certificado for confiável |
| Linux | Um `.deb` não é assinado | |
| Android | Uma chave para testes, apenas para experimentar | O Google Play o aceita |

As chaves e os certificados pertencem a você, não ao projeto. Eles ficam em **Ferramentas > Opções > Ferramentas**, em uma página para cada tipo. As senhas são mantidas no repositório de segredos do seu sistema. Um computador Linux sem esse repositório pede a senha toda vez.

### macOS {#macos}

Você precisa de uma assinatura paga do Apple Developer Program e de uma chave do App Store Connect. Escolha **Adicionar equipe** ao lado de **Assinatura** e siga os passos. A chave precisa do acesso **Admin**, e a Apple oferece o arquivo dela apenas uma vez, portanto guarde-o em um lugar seguro. O OpenDevelop o mantém nas Chaves (keychain) do Mac. Este não é o login com o Xcode que os [aplicativos para iOS](ios-apps.md#sign-the-app) usam.

Se o seu Mac ainda não tiver um certificado **Developer ID Application**, o OpenDevelop conduz você pela solicitação. Depois ele assina o programa, o envia à Apple para verificação e anexa a resposta ao resultado.

Os passos na última página são assinar, criar a imagem de disco, enviá-la à Apple, esperar a verificação da Apple e anexar a resposta. Enquanto assina, ele conta os arquivos, como "60 / 87". A verificação da Apple normalmente leva alguns minutos, às vezes mais.

- Se o macOS pedir a senha das suas Chaves, selecione **Sempre Permitir**. Caso contrário, ele pergunta de novo para cada arquivo.
- O macOS não consegue assinar um aplicativo que tem, ao lado do programa, em `Contents/MacOS`, uma pasta com um ponto no nome. O OpenDevelop informa isso no início. Essas pastas devem ficar em `Contents/Resources`.

Para um aplicativo que você já compilou, use **Ferramentas > Assinar aplicativo para Mac…**. Ele trabalha em uma cópia e não altera o aplicativo em si.

### Windows {#windows}

**Assinatura do Windows** lista os seus certificados para assinatura de código. Se a chave estiver em um token de assinatura, uma janela do token pode pedir o PIN dele.

**Criar certificado de teste…** cria um certificado válido por um ano. O OpenDevelop o mantém em um arquivo, não no repositório de certificados do Windows. O Windows instala um pacote assinado com ele apenas em computadores onde o certificado é confiável: escolha **Salvar certificado…**, leve o arquivo até lá e confie nele você mesmo. O OpenDevelop não faz isso.

Para a Microsoft Store, escolha **Não assinado, para a Microsoft Store** e informe o **Fornecedor** que o Partner Center mostra.

### Android {#android}

**Assinatura do Android** tem as suas chaves. **Adicionar chave do Android…** cria uma nova ou pega uma de um arquivo.

::: warning Guarde uma cópia da chave
Cada atualização de um aplicativo precisa da mesma chave de antes. Se você perder a chave ou a senha dela, talvez não consiga atualizar o aplicativo. Use **Salvar uma cópia…**.
:::

Remover uma chave da lista não exclui o arquivo dela.

## O que foi testado {#what-was-tried}

Os desenvolvedores testaram estes antes do lançamento da 6.0.0:

| Resultado | O que foi testado |
|---|---|
| `.msix` | Criado com o assistente no Windows x64, sem assinatura. O programa dentro dele inicia; o pacote não foi instalado |
| `.deb` | Criado com o assistente no Ubuntu 26.04 em ARM64, com o conteúdo verificado. O programa inicia. A instalação com `apt` não foi testada |
| `.app` e `.zip` | Criados no macOS com o mesmo comando, sem um certificado. O programa não foi iniciado |
| `.apk` | Assinado com uma chave que o OpenDevelop criou e verificado com o `apksigner` do Google. Não instalado |
| `.dmg`, `.aab`, pasta para um servidor web | Não testados |
| Páginas das chaves do Android e do Windows | Adicionar, salvar e remover uma chave do Android, no Windows e no Ubuntu |

A assinatura com um certificado real da Apple foi testada uma vez em **Assinar aplicativo para Mac**. O certificado funcionou, mas o macOS recusou o aplicativo, porque ele tinha, ao lado do programa, uma pasta com um ponto no nome. A verificação da Apple não foi testada a partir dessa janela nem de **Publicar…**.
