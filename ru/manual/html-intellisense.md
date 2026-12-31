# IntelliSense для HTML

OpenDevelop открывает и раскрашивает файлы HTML без всякой настройки. Для автодополнения, сведений при наведении, ошибок, форматирования и структуры нужны две вещи, которые OpenDevelop не устанавливает:

1. [Node.js](https://nodejs.org).
2. Пакет npm `vscode-langservers-extracted`, содержащий языковой сервер HTML.

Файлы Razor используют тот же сервер для своих частей HTML. Их поддержка C# работает без него.

## Установка {#install}

Установите Node.js, затем выполните:

```bash
npm install --global vscode-langservers-extracted
```

Перезапустите OpenDevelop: при запуске она ищет и то и другое.

## Если они не найдены {#if-it-is-not-found}

У программы, запущенной с рабочего стола, `PATH` может отличаться от того, что в вашем терминале. Так бывает, например, с `nvm`. Либо запустите OpenDevelop из терминала, в котором `node` работает, либо назовите сервер сами перед запуском:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

В Windows задайте переменной полный путь к `vscode-html-language-server.cmd`. `OD_NODE_BIN` таким же образом называет программу Node.js.

В журнале OpenDevelop сказано, чего не хватает: `NodeMissing` означает, что не найден Node.js, а `LanguageServerMissing` — что не найден пакет.
