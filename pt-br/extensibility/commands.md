# Comandos

Um comando é algo que o usuário pode executar a partir de um menu, de uma barra de ferramentas ou do teclado. Derive de `Command`, marque a classe com `[Contribution]` e descreva-a em `CommandConfiguration`.

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

O código completo está no exemplo [InsertGuid](../../extensibility/samples/InsertGuid).

## Onde um comando aparece {#where-a-command-appears}

`CommandPlacement.KnownPlacements` lista os menus, os menus de contexto e as barras de ferramentas do IDE. Um comando pode ter vários posicionamentos.

| Para | Use |
|---|---|
| Ordenar seus comandos em um menu | `Order`, e `SeparatorBefore` para uma linha acima |
| Colocar um comando ao lado de um dos itens do IDE | `InsertBefore` ou `InsertAfter`, com o id desse item |
| Usar uma ordem diferente em apenas um posicionamento | `placement.WithPriority(...)` ou `placement.WithInsertPosition(...)` |
| Criar um submenu | `CommandPlacement.Submenu(...)`, ou um `MenuConfiguration` com os filhos |

## A aparência {#how-it-looks}

- `Icon` recebe um dos `ImageMoniker.KnownValues` ou o nome de um recurso de imagem do IDE.
- `IconSettings` escolhe entre o ícone sozinho e o ícone com o texto.
- `TooltipText` é a dica de ferramenta.

## Atalhos {#shortcuts}

Um `CommandShortcut` é uma tecla com modificadores, ou duas em sequência para uma combinação como `Ctrl+K, Ctrl+C`. As teclas têm os nomes da enumeração `Key` do WPF: `G`, `F8`, `D1`, `OemPlus`. Os atalhos são apenas padrões. Os usuários os alteram em **Ferramentas > Opções > Geral > Teclado**.

Defina o `ActivationConstraint` de um atalho quando a tecla deva executar o comando apenas em alguns lugares. Enquanto a restrição não for satisfeita, outros comandos podem usar a tecla. Um atalho escolhido pelo usuário sempre funciona.

## Quando ele está disponível {#when-it-is-available}

Use `EnabledWhen` e `VisibleWhen` para condições que o IDE pode avaliar sozinho; [Como as extensões funcionam](concepts.md#5-constraints-are-data) as descreve. Se somente o seu código souber a resposta, chame `SetEnabledState` ou `SetVisibilityState`. Ambos sobrepõem a restrição até que você passe `null`.

Defina `DisableDuringExecution` para ignorar o comando enquanto ele ainda estiver em execução.

## O que o usuário estava vendo {#what-the-user-was-looking-at}

O `IClientContext` descreve o momento em que o usuário executou o comando:

| Chamada | Resultado |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | O documento ativo |
| `context.GetSelectedPathAsync(...)` | O item que foi clicado, como um arquivo no Gerenciador de Soluções |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | O texto, a seleção e o cursor do editor ativo |

Todos retornam `null` se não houver tal coisa, portanto verifique isso.

## Outros tipos de comando {#other-kinds-of-commands}

- **Caixa de seleção:** derive de `ToggleCommand` e defina `IsChecked`.
- **A cada inicialização:** defina `RunAtStartup`. Isso faz o IDE iniciar o seu processo todas as vezes, portanto use com moderação.
- **Uma lista conhecida somente em tempo de execução:** consulte `DynamicCommandAnchor`.

A [referência](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) tem os detalhes.
