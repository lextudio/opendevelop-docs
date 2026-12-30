<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Escrever uma aplicação Web com Blazor

Crie uma página que reage ao utilizador, em C# e sem JavaScript.

Este é o guia passo a passo **Escrever uma aplicação Web com Blazor** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar uma aplicação Blazor {#create}

Escolha "Blazor Web App", introduza um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Ver as páginas de exemplo {#run}

Prima F5. A aplicação abre-se no browser. O botão da página Counter executa o método C# em Components/Pages/Counter.razor.

Botão no IDE: **Iniciar depuração**

## 3. Adicionar uma página {#page}

Pare o programa com Shift+F5. Na pasta Components/Pages, crie um ficheiro vazio com o nome Greeting.razor e escreva nele estas linhas:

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

@bind liga a caixa de texto à variável nos dois sentidos.

## 4. Adicionar uma ligação para a página {#link}

Abra Components/Layout/NavMenu.razor e adicione estas linhas acima de \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Prima F5, escolha Greeting e escreva um nome. O texto por baixo muda a cada tecla.

Depois marque este passo como concluído.

## 5. Parar num ponto de interrupção {#breakpoint}

Em Counter.razor, clique na margem à esquerda da linha com currentCount++ para definir um ponto de interrupção. Prima F5 e clique no botão da página Counter: o programa para nessa linha. F5 continua.

## Saber mais {#read-more}

- [Web projects](../../../manual/web-projects.md)
