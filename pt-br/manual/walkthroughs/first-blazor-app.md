<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Escrever um aplicativo Web com Blazor

Crie uma página que reage ao usuário, em C# e sem JavaScript.

Este é o guia passo a passo **Escrever um aplicativo Web com Blazor** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar um aplicativo Blazor {#create}

Escolha "Aplicativo Web Blazor" (Blazor Web App), digite um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Ver as páginas de exemplo {#run}

Pressione F5. O aplicativo abre no navegador. O botão da página Counter executa o método C# em Components/Pages/Counter.razor.

Botão no IDE: **Iniciar depuração**

## 3. Adicionar uma página {#page}

Pare o programa com Shift+F5. Na pasta Components/Pages, crie um arquivo vazio chamado Greeting.razor e escreva nele estas linhas:

```razor
@page "/greeting"
@rendermode InteractiveServer

<h1>Greeting</h1>

<input @bind="name" @bind:event="oninput" />
<p>Hello, @name!</p>

@code {
    string name = "world";
}
```

@bind conecta a caixa de texto à variável nos dois sentidos.

## 4. Adicionar um link para a página {#link}

Abra Components/Layout/NavMenu.razor e adicione estas linhas acima de \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Pressione F5, escolha Greeting e digite um nome. O texto abaixo muda a cada tecla.

Depois marque esta etapa como concluída.

## 5. Parar em um ponto de interrupção {#breakpoint}

Em Counter.razor, clique na margem à esquerda da linha com currentCount++ para definir um ponto de interrupção. Pressione F5 e clique no botão da página Counter: o programa para nessa linha. F5 continua.

## Saiba mais {#read-more}

- [Web projects](../../../manual/web-projects.md)
