/** The words around the pages in one language: navigation, groups of the sidebar, search box, footer. */
export interface Language {
  /** The language in its own words, for the language menu. */
  label: string
  /** The language tag of the pages. */
  lang: string
  /** The language for Open Graph. */
  ogLocale: string
  /** The issue of lextudio/OpenDevelop that collects corrections of the translation. */
  feedback: number
  description: string
  posterAlt: string
  features: string
  manual: string
  extensibility: string
  uiFramework: string
  more: string
  history: string
  download: string
  apiReference: string
  tutorials: string
  howTo: string
  setUp: string
  writeCode: string
  buildRunTest: string
  otherTools: string
  fixProblems: string
  reference: string
  explanation: string
  onlyEnglish: string
  outline: string
  previous: string
  next: string
  edit: string
  appearance: string
  menu: string
  toTop: string
  colon: string
  license: string
  and: string
  notices: string
  privacy: string
  languageMenu: string
  search: string
  clear: string
  noResults: string
  select: string
  navigate: string
  close: string
  details: string
  back: string
}

/**
 * The languages of the site besides English, which is at the root, by folder: the first part of the address. A language is
 * on the site as soon as its folder has an index.md. A page that it does not have is in its sidebar in English.
 */
export const languages: Record<string, Language> = {
  'zh-hans': {
    label: '简体中文', lang: 'zh-Hans', ogLocale: 'zh_CN', feedback: 57,
    description: '免费开源的 C# 和 .NET 集成开发环境，支持 Windows、macOS 和 Linux',
    posterAlt: 'OpenAvalon 桌面、移动端和 Web 展示',
    features: '功能', manual: '用户手册', extensibility: '扩展开发', uiFramework: 'UI 框架',
    more: '更多', history: '历史', download: '下载', apiReference: 'API 参考',
    tutorials: '教程', howTo: '操作指南', setUp: '安装与设置', writeCode: '编写代码',
    buildRunTest: '生成、运行和测试', otherTools: '其他工具', fixProblems: '解决问题',
    reference: '参考', explanation: '原理说明', onlyEnglish: '（英文）',
    outline: '本页内容', previous: '上一页', next: '下一页', edit: '在 GitHub 上编辑此页',
    appearance: '外观', menu: '菜单', toTop: '回到顶部', colon: '：',
    license: '许可证', and: '和', notices: '第三方声明', privacy: '隐私',
    languageMenu: '切换语言', search: '搜索', clear: '清除搜索条件', noResults: '没有找到相关结果：',
    select: '选择', navigate: '切换', close: '关闭', details: '显示详细列表', back: '返回'
  },
  'zh-hant': {
    label: '繁體中文', lang: 'zh-Hant', ogLocale: 'zh_TW', feedback: 58,
    description: '免費開源的 C# 與 .NET 整合式開發環境，支援 Windows、macOS 和 Linux',
    posterAlt: 'OpenAvalon 桌面、行動裝置和 Web 展示',
    features: '功能', manual: '使用手冊', extensibility: '擴充開發', uiFramework: 'UI 框架',
    more: '更多', history: '歷史', download: '下載', apiReference: 'API 參考',
    tutorials: '教學', howTo: '操作指南', setUp: '安裝與設定', writeCode: '撰寫程式碼',
    buildRunTest: '建置、執行與測試', otherTools: '其他工具', fixProblems: '解決問題',
    reference: '參考', explanation: '原理說明', onlyEnglish: '（英文）',
    outline: '本頁內容', previous: '上一頁', next: '下一頁', edit: '在 GitHub 上編輯此頁',
    appearance: '外觀', menu: '功能表', toTop: '回到頂端', colon: '：',
    license: '授權條款', and: '與', notices: '第三方聲明', privacy: '隱私權',
    languageMenu: '切換語言', search: '搜尋', clear: '清除搜尋條件', noResults: '找不到相關結果：',
    select: '選取', navigate: '切換', close: '關閉', details: '顯示詳細清單', back: '返回'
  },
  ja: {
    label: '日本語', lang: 'ja', ogLocale: 'ja_JP', feedback: 66,
    description: 'Windows、macOS、Linux で使える、C# と .NET のための無料のオープンソース IDE',
    posterAlt: 'デスクトップ、モバイル、Web で動く OpenAvalon のデモ',
    features: '機能', manual: 'ユーザーマニュアル', extensibility: '拡張機能', uiFramework: 'UI フレームワーク',
    more: 'その他', history: '歴史', download: 'ダウンロード', apiReference: 'API リファレンス',
    tutorials: 'チュートリアル', howTo: '操作ガイド', setUp: 'インストールと設定', writeCode: 'コードを書く',
    buildRunTest: 'ビルド、実行、テスト', otherTools: 'その他のツール', fixProblems: '問題を解決する',
    reference: 'リファレンス', explanation: '解説', onlyEnglish: '（英語）',
    outline: 'このページの内容', previous: '前のページ', next: '次のページ', edit: 'GitHub でこのページを編集',
    appearance: '外観', menu: 'メニュー', toTop: 'トップへ戻る', colon: ': ',
    license: 'ライセンス', and: 'と', notices: 'サードパーティに関する通知', privacy: 'プライバシー',
    languageMenu: '言語を変更', search: '検索', clear: '検索をクリア', noResults: '見つかりませんでした:',
    select: '選択', navigate: '移動', close: '閉じる', details: '詳細な一覧を表示', back: '戻る'
  },
  ko: {
    label: '한국어', lang: 'ko', ogLocale: 'ko_KR', feedback: 67,
    description: 'Windows, macOS, Linux에서 사용하는 C# 및 .NET용 무료 오픈 소스 IDE',
    posterAlt: '데스크톱, 모바일, 웹에서 실행되는 OpenAvalon 데모',
    features: '기능', manual: '사용 설명서', extensibility: '확장', uiFramework: 'UI 프레임워크',
    more: '더 보기', history: '역사', download: '다운로드', apiReference: 'API 참조',
    tutorials: '자습서', howTo: '사용 방법', setUp: '설치 및 설정', writeCode: '코드 작성',
    buildRunTest: '빌드, 실행 및 테스트', otherTools: '기타 도구', fixProblems: '문제 해결',
    reference: '참조', explanation: '개념 설명', onlyEnglish: ' (영어)',
    outline: '이 페이지의 내용', previous: '이전 페이지', next: '다음 페이지', edit: 'GitHub에서 이 페이지 편집',
    appearance: '모양', menu: '메뉴', toTop: '맨 위로', colon: ': ',
    license: '라이선스', and: ' 및 ', notices: '타사 고지 사항', privacy: '개인정보처리방침',
    languageMenu: '언어 변경', search: '검색', clear: '검색 지우기', noResults: '검색 결과가 없습니다:',
    select: '선택', navigate: '이동', close: '닫기', details: '자세한 목록 표시', back: '뒤로'
  },
  de: {
    label: 'Deutsch', lang: 'de', ogLocale: 'de_DE', feedback: 63,
    description: 'Eine kostenlose Open-Source-IDE für C# und .NET unter Windows, macOS und Linux',
    posterAlt: 'OpenAvalon-Demo auf Desktop, Mobilgeräten und im Web',
    features: 'Funktionen', manual: 'Handbuch', extensibility: 'Erweiterungen', uiFramework: 'UI-Framework',
    more: 'Mehr', history: 'Geschichte', download: 'Download', apiReference: 'API-Referenz',
    tutorials: 'Tutorials', howTo: 'Anleitungen', setUp: 'Einrichten', writeCode: 'Code schreiben',
    buildRunTest: 'Erstellen, ausführen und testen', otherTools: 'Weitere Werkzeuge', fixProblems: 'Probleme lösen',
    reference: 'Referenz', explanation: 'Hintergrund', onlyEnglish: ' (Englisch)',
    outline: 'Auf dieser Seite', previous: 'Vorherige Seite', next: 'Nächste Seite', edit: 'Diese Seite auf GitHub bearbeiten',
    appearance: 'Darstellung', menu: 'Menü', toTop: 'Nach oben', colon: ': ',
    license: 'Lizenz', and: ' und ', notices: 'Hinweise zu Drittanbietern', privacy: 'Datenschutz',
    languageMenu: 'Sprache wechseln', search: 'Suchen', clear: 'Suche zurücksetzen', noResults: 'Keine Ergebnisse für',
    select: 'auswählen', navigate: 'navigieren', close: 'schließen', details: 'Ausführliche Liste anzeigen', back: 'Zurück'
  },
  fr: {
    label: 'Français', lang: 'fr', ogLocale: 'fr_FR', feedback: 62,
    description: 'Un IDE gratuit et open source pour C# et .NET sous Windows, macOS et Linux',
    posterAlt: 'Démonstration d’OpenAvalon sur ordinateur, sur mobile et sur le web',
    features: 'Fonctionnalités', manual: 'Manuel', extensibility: 'Extensions', uiFramework: 'Framework UI',
    more: 'Plus', history: 'Histoire', download: 'Télécharger', apiReference: 'Référence de l’API',
    tutorials: 'Tutoriels', howTo: 'Guides pratiques', setUp: 'Installer et configurer', writeCode: 'Écrire du code',
    buildRunTest: 'Générer, exécuter et tester', otherTools: 'Autres outils', fixProblems: 'Résoudre les problèmes',
    reference: 'Référence', explanation: 'Explications', onlyEnglish: ' (en anglais)',
    outline: 'Sur cette page', previous: 'Page précédente', next: 'Page suivante', edit: 'Modifier cette page sur GitHub',
    appearance: 'Apparence', menu: 'Menu', toTop: 'Retour en haut', colon: ' : ',
    license: 'Licence', and: ' et ', notices: 'mentions des composants tiers', privacy: 'Confidentialité',
    languageMenu: 'Changer de langue', search: 'Rechercher', clear: 'Effacer la recherche', noResults: 'Aucun résultat pour',
    select: 'sélectionner', navigate: 'naviguer', close: 'fermer', details: 'Afficher la liste détaillée', back: 'Retour'
  },
  es: {
    label: 'Español', lang: 'es', ogLocale: 'es_ES', feedback: 73,
    description: 'Un IDE gratuito y de código abierto para C# y .NET en Windows, macOS y Linux',
    posterAlt: 'Demostración de OpenAvalon en el escritorio, en móviles y en la web',
    features: 'Características', manual: 'Manual', extensibility: 'Extensiones', uiFramework: 'Framework de UI',
    more: 'Más', history: 'Historia', download: 'Descargar', apiReference: 'Referencia de la API',
    tutorials: 'Tutoriales', howTo: 'Guías prácticas', setUp: 'Instalar y configurar', writeCode: 'Escribir código',
    buildRunTest: 'Compilar, ejecutar y probar', otherTools: 'Otras herramientas', fixProblems: 'Resolver problemas',
    reference: 'Referencia', explanation: 'Explicaciones', onlyEnglish: ' (en inglés)',
    outline: 'En esta página', previous: 'Página anterior', next: 'Página siguiente', edit: 'Editar esta página en GitHub',
    appearance: 'Apariencia', menu: 'Menú', toTop: 'Volver arriba', colon: ': ',
    license: 'Licencia', and: ' y ', notices: 'avisos de terceros', privacy: 'Privacidad',
    languageMenu: 'Cambiar idioma', search: 'Buscar', clear: 'Borrar la búsqueda', noResults: 'No hay resultados para',
    select: 'seleccionar', navigate: 'navegar', close: 'cerrar', details: 'Mostrar la lista detallada', back: 'Atrás'
  },
  'pt-br': {
    label: 'Português (Brasil)', lang: 'pt-BR', ogLocale: 'pt_BR', feedback: 70,
    description: 'Um IDE gratuito e de código aberto para C# e .NET no Windows, macOS e Linux',
    posterAlt: 'Demonstração do OpenAvalon no desktop, em dispositivos móveis e na web',
    features: 'Recursos', manual: 'Manual', extensibility: 'Extensões', uiFramework: 'Framework de UI',
    more: 'Mais', history: 'História', download: 'Baixar', apiReference: 'Referência da API',
    tutorials: 'Tutoriais', howTo: 'Guias práticos', setUp: 'Instalar e configurar', writeCode: 'Escrever código',
    buildRunTest: 'Compilar, executar e testar', otherTools: 'Outras ferramentas', fixProblems: 'Resolver problemas',
    reference: 'Referência', explanation: 'Explicações', onlyEnglish: ' (em inglês)',
    outline: 'Nesta página', previous: 'Página anterior', next: 'Próxima página', edit: 'Editar esta página no GitHub',
    appearance: 'Aparência', menu: 'Menu', toTop: 'Voltar ao topo', colon: ': ',
    license: 'Licença', and: ' e ', notices: 'avisos de terceiros', privacy: 'Privacidade',
    languageMenu: 'Mudar idioma', search: 'Pesquisar', clear: 'Limpar pesquisa', noResults: 'Nenhum resultado para',
    select: 'selecionar', navigate: 'navegar', close: 'fechar', details: 'Mostrar a lista detalhada', back: 'Voltar'
  },
  ru: {
    label: 'Русский', lang: 'ru', ogLocale: 'ru_RU', feedback: 72,
    description: 'Бесплатная среда разработки с открытым исходным кодом для C# и .NET в Windows, macOS и Linux',
    posterAlt: 'Демонстрация OpenAvalon на компьютере, мобильных устройствах и в браузере',
    features: 'Возможности', manual: 'Руководство', extensibility: 'Расширения', uiFramework: 'UI-фреймворк',
    more: 'Ещё', history: 'История', download: 'Скачать', apiReference: 'Справочник по API',
    tutorials: 'Учебники', howTo: 'Инструкции', setUp: 'Установка и настройка', writeCode: 'Написание кода',
    buildRunTest: 'Сборка, запуск и тестирование', otherTools: 'Другие инструменты', fixProblems: 'Решение проблем',
    reference: 'Справочник', explanation: 'Пояснения', onlyEnglish: ' (на английском)',
    outline: 'На этой странице', previous: 'Предыдущая страница', next: 'Следующая страница', edit: 'Изменить эту страницу на GitHub',
    appearance: 'Оформление', menu: 'Меню', toTop: 'Наверх', colon: ': ',
    license: 'Лицензия', and: ' и ', notices: 'уведомления о сторонних компонентах', privacy: 'Конфиденциальность',
    languageMenu: 'Сменить язык', search: 'Поиск', clear: 'Очистить поиск', noResults: 'Ничего не найдено по запросу',
    select: 'выбрать', navigate: 'перейти', close: 'закрыть', details: 'Показать подробный список', back: 'Назад'
  },
  it: {
    label: 'Italiano', lang: 'it', ogLocale: 'it_IT', feedback: 65,
    description: 'Un IDE gratuito e open source per C# e .NET su Windows, macOS e Linux', posterAlt: 'Dimostrazione di OpenAvalon su desktop, dispositivi mobili e web',
    features: 'Funzionalità', manual: 'Manuale', extensibility: 'Estensioni', uiFramework: 'Framework UI',
    more: 'Altro', history: 'Storia', download: 'Scarica', apiReference: 'Riferimento API',
    tutorials: 'Esercitazioni', howTo: 'Guide pratiche', setUp: 'Installare e configurare', writeCode: 'Scrivere codice',
    buildRunTest: 'Compilare, eseguire e testare', otherTools: 'Altri strumenti', fixProblems: 'Risolvere i problemi',
    reference: 'Riferimento', explanation: 'Spiegazioni', onlyEnglish: ' (in inglese)',
    outline: 'In questa pagina', previous: 'Pagina precedente', next: 'Pagina successiva', edit: 'Modifica questa pagina su GitHub',
    appearance: 'Aspetto', menu: 'Menu', toTop: 'Torna all’inizio', colon: ': ',
    license: 'Licenza', and: ' e ', notices: 'note sui componenti di terze parti', privacy: 'Privacy',
    languageMenu: 'Cambia lingua', search: 'Cerca', clear: 'Cancella la ricerca', noResults: 'Nessun risultato per',
    select: 'selezionare', navigate: 'navigare', close: 'chiudere', details: 'Mostra l’elenco dettagliato', back: 'Indietro'
  },
  pt: {
    label: 'Português (Portugal)', lang: 'pt-PT', ogLocale: 'pt_PT', feedback: 71,
    description: 'Um IDE gratuito e de código aberto para C# e .NET no Windows, macOS e Linux', posterAlt: 'Demonstração do OpenAvalon no computador, em dispositivos móveis e na Web',
    features: 'Funcionalidades', manual: 'Manual', extensibility: 'Extensões', uiFramework: 'Framework de IU',
    more: 'Mais', history: 'História', download: 'Transferir', apiReference: 'Referência da API',
    tutorials: 'Tutoriais', howTo: 'Guias práticos', setUp: 'Instalar e configurar', writeCode: 'Escrever código',
    buildRunTest: 'Compilar, executar e testar', otherTools: 'Outras ferramentas', fixProblems: 'Resolver problemas',
    reference: 'Referência', explanation: 'Explicações', onlyEnglish: ' (em inglês)',
    outline: 'Nesta página', previous: 'Página anterior', next: 'Página seguinte', edit: 'Editar esta página no GitHub',
    appearance: 'Aspeto', menu: 'Menu', toTop: 'Voltar ao início', colon: ': ',
    license: 'Licença', and: ' e ', notices: 'avisos de terceiros', privacy: 'Privacidade',
    languageMenu: 'Mudar de idioma', search: 'Procurar', clear: 'Limpar a procura', noResults: 'Nenhum resultado para',
    select: 'selecionar', navigate: 'navegar', close: 'fechar', details: 'Mostrar a lista detalhada', back: 'Voltar'
  },
  'es-mx': {
    label: 'Español (México)', lang: 'es-MX', ogLocale: 'es_MX', feedback: 74,
    description: 'Un IDE gratuito y de código abierto para C# y .NET en Windows, macOS y Linux', posterAlt: 'Demostración de OpenAvalon en computadoras, dispositivos móviles y la web',
    features: 'Características', manual: 'Manual', extensibility: 'Extensiones', uiFramework: 'Framework de UI',
    more: 'Más', history: 'Historia', download: 'Descargar', apiReference: 'Referencia de la API',
    tutorials: 'Tutoriales', howTo: 'Guías prácticas', setUp: 'Instalar y configurar', writeCode: 'Escribir código',
    buildRunTest: 'Compilar, ejecutar y probar', otherTools: 'Otras herramientas', fixProblems: 'Resolver problemas',
    reference: 'Referencia', explanation: 'Explicaciones', onlyEnglish: ' (en inglés)',
    outline: 'En esta página', previous: 'Página anterior', next: 'Página siguiente', edit: 'Editar esta página en GitHub',
    appearance: 'Apariencia', menu: 'Menú', toTop: 'Volver arriba', colon: ': ',
    license: 'Licencia', and: ' y ', notices: 'avisos de terceros', privacy: 'Privacidad',
    languageMenu: 'Cambiar idioma', search: 'Buscar', clear: 'Borrar la búsqueda', noResults: 'No hay resultados para',
    select: 'seleccionar', navigate: 'navegar', close: 'cerrar', details: 'Mostrar la lista detallada', back: 'Atrás'
  },
  nl: {
    label: 'Nederlands', lang: 'nl', ogLocale: 'nl_NL', feedback: 60,
    description: 'Een gratis, opensource-IDE voor C# en .NET op Windows, macOS en Linux', posterAlt: 'Demonstratie van OpenAvalon op desktop, mobiele apparaten en het web',
    features: 'Functies', manual: 'Handleiding', extensibility: 'Uitbreidingen', uiFramework: 'UI-framework',
    more: 'Meer', history: 'Geschiedenis', download: 'Downloaden', apiReference: 'API-naslag',
    tutorials: 'Zelfstudies', howTo: 'Instructies', setUp: 'Installeren en instellen', writeCode: 'Code schrijven',
    buildRunTest: 'Bouwen, uitvoeren en testen', otherTools: 'Andere hulpmiddelen', fixProblems: 'Problemen oplossen',
    reference: 'Naslag', explanation: 'Achtergrond', onlyEnglish: ' (Engels)',
    outline: 'Op deze pagina', previous: 'Vorige pagina', next: 'Volgende pagina', edit: 'Deze pagina bewerken op GitHub',
    appearance: 'Weergave', menu: 'Menu', toTop: 'Terug naar boven', colon: ': ',
    license: 'Licentie', and: ' en ', notices: 'kennisgevingen van derden', privacy: 'Privacy',
    languageMenu: 'Taal wijzigen', search: 'Zoeken', clear: 'Zoekopdracht wissen', noResults: 'Geen resultaten voor',
    select: 'selecteren', navigate: 'navigeren', close: 'sluiten', details: 'Gedetailleerde lijst tonen', back: 'Terug'
  },
  sv: {
    label: 'Svenska', lang: 'sv', ogLocale: 'sv_SE', feedback: 75,
    description: 'En kostnadsfri IDE med öppen källkod för C# och .NET på Windows, macOS och Linux', posterAlt: 'Demonstration av OpenAvalon på datorn, mobila enheter och webben',
    features: 'Funktioner', manual: 'Handbok', extensibility: 'Tillägg', uiFramework: 'UI-ramverk',
    more: 'Mer', history: 'Historia', download: 'Ladda ned', apiReference: 'API-referens',
    tutorials: 'Självstudier', howTo: 'Instruktioner', setUp: 'Installera och konfigurera', writeCode: 'Skriva kod',
    buildRunTest: 'Bygga, köra och testa', otherTools: 'Andra verktyg', fixProblems: 'Lösa problem',
    reference: 'Referens', explanation: 'Förklaringar', onlyEnglish: ' (på engelska)',
    outline: 'På den här sidan', previous: 'Föregående sida', next: 'Nästa sida', edit: 'Redigera sidan på GitHub',
    appearance: 'Utseende', menu: 'Meny', toTop: 'Till toppen', colon: ': ',
    license: 'Licens', and: ' och ', notices: 'meddelanden från tredje part', privacy: 'Sekretess',
    languageMenu: 'Byt språk', search: 'Sök', clear: 'Rensa sökningen', noResults: 'Inga resultat för',
    select: 'välj', navigate: 'navigera', close: 'stäng', details: 'Visa detaljerad lista', back: 'Tillbaka'
  },
  no: {
    label: 'Norsk bokmål', lang: 'no', ogLocale: 'nb_NO', feedback: 68,
    description: 'En gratis IDE med åpen kildekode for C# og .NET på Windows, macOS og Linux', posterAlt: 'Demonstrasjon av OpenAvalon på datamaskin, mobile enheter og nettet',
    features: 'Funksjoner', manual: 'Håndbok', extensibility: 'Utvidelser', uiFramework: 'UI-rammeverk',
    more: 'Mer', history: 'Historie', download: 'Last ned', apiReference: 'API-referanse',
    tutorials: 'Opplæring', howTo: 'Veiledninger', setUp: 'Installere og konfigurere', writeCode: 'Skrive kode',
    buildRunTest: 'Bygge, kjøre og teste', otherTools: 'Andre verktøy', fixProblems: 'Løse problemer',
    reference: 'Referanse', explanation: 'Forklaringer', onlyEnglish: ' (på engelsk)',
    outline: 'På denne siden', previous: 'Forrige side', next: 'Neste side', edit: 'Rediger denne siden på GitHub',
    appearance: 'Utseende', menu: 'Meny', toTop: 'Til toppen', colon: ': ',
    license: 'Lisens', and: ' og ', notices: 'merknader om tredjeparter', privacy: 'Personvern',
    languageMenu: 'Bytt språk', search: 'Søk', clear: 'Tøm søket', noResults: 'Ingen resultater for',
    select: 'velg', navigate: 'naviger', close: 'lukk', details: 'Vis detaljert liste', back: 'Tilbake'
  },
  fi: {
    label: 'Suomi', lang: 'fi', ogLocale: 'fi_FI', feedback: 61,
    description: 'Maksuton avoimen lähdekoodin IDE C#:lle ja .NETille Windowsissa, macOS:ssä ja Linuxissa', posterAlt: 'OpenAvalonin esittely työpöydällä, mobiililaitteissa ja verkossa',
    features: 'Ominaisuudet', manual: 'Käyttöopas', extensibility: 'Laajennukset', uiFramework: 'Käyttöliittymäkehys',
    more: 'Lisää', history: 'Historia', download: 'Lataa', apiReference: 'API-viite',
    tutorials: 'Opetusohjelmat', howTo: 'Ohjeet', setUp: 'Asennus ja asetukset', writeCode: 'Koodin kirjoittaminen',
    buildRunTest: 'Kääntäminen, suorittaminen ja testaaminen', otherTools: 'Muut työkalut', fixProblems: 'Ongelmien ratkaiseminen',
    reference: 'Viite', explanation: 'Taustatiedot', onlyEnglish: ' (englanniksi)',
    outline: 'Tällä sivulla', previous: 'Edellinen sivu', next: 'Seuraava sivu', edit: 'Muokkaa tätä sivua GitHubissa',
    appearance: 'Ulkoasu', menu: 'Valikko', toTop: 'Takaisin ylös', colon: ': ',
    license: 'Lisenssi', and: ' ja ', notices: 'kolmansien osapuolten ilmoitukset', privacy: 'Tietosuoja',
    languageMenu: 'Vaihda kieltä', search: 'Haku', clear: 'Tyhjennä haku', noResults: 'Ei tuloksia haulle',
    select: 'valitse', navigate: 'siirry', close: 'sulje', details: 'Näytä yksityiskohtainen luettelo', back: 'Takaisin'
  },
  pl: {
    label: 'Polski', lang: 'pl', ogLocale: 'pl_PL', feedback: 69,
    description: 'Bezpłatne środowisko IDE typu open source dla C# i .NET w systemach Windows, macOS i Linux', posterAlt: 'Prezentacja OpenAvalon na komputerze, urządzeniach mobilnych i w przeglądarce',
    features: 'Funkcje', manual: 'Podręcznik', extensibility: 'Rozszerzenia', uiFramework: 'Framework UI',
    more: 'Więcej', history: 'Historia', download: 'Pobierz', apiReference: 'Dokumentacja API',
    tutorials: 'Samouczki', howTo: 'Instrukcje', setUp: 'Instalacja i konfiguracja', writeCode: 'Pisanie kodu',
    buildRunTest: 'Kompilowanie, uruchamianie i testowanie', otherTools: 'Inne narzędzia', fixProblems: 'Rozwiązywanie problemów',
    reference: 'Informacje szczegółowe', explanation: 'Wyjaśnienia', onlyEnglish: ' (po angielsku)',
    outline: 'Na tej stronie', previous: 'Poprzednia strona', next: 'Następna strona', edit: 'Edytuj tę stronę w serwisie GitHub',
    appearance: 'Wygląd', menu: 'Menu', toTop: 'Do góry', colon: ': ',
    license: 'Licencja', and: ' i ', notices: 'informacje o składnikach innych firm', privacy: 'Prywatność',
    languageMenu: 'Zmień język', search: 'Szukaj', clear: 'Wyczyść wyszukiwanie', noResults: 'Brak wyników dla',
    select: 'wybierz', navigate: 'przejdź', close: 'zamknij', details: 'Pokaż szczegółową listę', back: 'Wstecz'
  },
  cs: {
    label: 'Čeština', lang: 'cs', ogLocale: 'cs_CZ', feedback: 59,
    description: 'Bezplatné opensourcové IDE pro C# a .NET ve Windows, macOS a Linuxu', posterAlt: 'Ukázka OpenAvalonu na počítači, mobilních zařízeních a na webu',
    features: 'Funkce', manual: 'Příručka', extensibility: 'Rozšíření', uiFramework: 'UI framework',
    more: 'Další', history: 'Historie', download: 'Stáhnout', apiReference: 'Referenční dokumentace API',
    tutorials: 'Kurzy', howTo: 'Postupy', setUp: 'Instalace a nastavení', writeCode: 'Psaní kódu',
    buildRunTest: 'Sestavení, spuštění a testování', otherTools: 'Další nástroje', fixProblems: 'Řešení problémů',
    reference: 'Referenční informace', explanation: 'Vysvětlení', onlyEnglish: ' (anglicky)',
    outline: 'Na této stránce', previous: 'Předchozí stránka', next: 'Další stránka', edit: 'Upravit tuto stránku na GitHubu',
    appearance: 'Vzhled', menu: 'Nabídka', toTop: 'Zpět nahoru', colon: ': ',
    license: 'Licence', and: ' a ', notices: 'oznámení třetích stran', privacy: 'Ochrana osobních údajů',
    languageMenu: 'Změnit jazyk', search: 'Hledat', clear: 'Vymazat hledání', noResults: 'Žádné výsledky pro',
    select: 'vybrat', navigate: 'procházet', close: 'zavřít', details: 'Zobrazit podrobný seznam', back: 'Zpět'
  },
  hu: {
    label: 'Magyar', lang: 'hu', ogLocale: 'hu_HU', feedback: 64,
    description: 'Ingyenes, nyílt forráskódú IDE C#-hoz és .NET-hez Windowson, macOS-en és Linuxon', posterAlt: 'Az OpenAvalon bemutatója asztali gépen, mobileszközön és a weben',
    features: 'Funkciók', manual: 'Kézikönyv', extensibility: 'Bővítmények', uiFramework: 'UI-keretrendszer',
    more: 'Egyebek', history: 'Történet', download: 'Letöltés', apiReference: 'API-referencia',
    tutorials: 'Oktatóanyagok', howTo: 'Útmutatások', setUp: 'Telepítés és beállítás', writeCode: 'Kódírás',
    buildRunTest: 'Fordítás, futtatás és tesztelés', otherTools: 'Egyéb eszközök', fixProblems: 'Hibaelhárítás',
    reference: 'Referencia', explanation: 'Háttér', onlyEnglish: ' (angolul)',
    outline: 'Ezen az oldalon', previous: 'Előző oldal', next: 'Következő oldal', edit: 'Az oldal szerkesztése a GitHubon',
    appearance: 'Megjelenés', menu: 'Menü', toTop: 'Vissza a tetejére', colon: ': ',
    license: 'Licenc', and: ' és ', notices: 'harmadik felek közleményei', privacy: 'Adatvédelem',
    languageMenu: 'Nyelv váltása', search: 'Keresés', clear: 'Keresés törlése', noResults: 'Nincs találat erre:',
    select: 'kiválasztás', navigate: 'navigálás', close: 'bezárás', details: 'Részletes lista megjelenítése', back: 'Vissza'
  },
  ro: {
    label: 'Română', lang: 'ro', ogLocale: 'ro_RO', feedback: 79,
    description: 'Un IDE gratuit, cu sursă deschisă, pentru C# și .NET pe Windows, macOS și Linux', posterAlt: 'Demonstrație OpenAvalon pe desktop, pe dispozitive mobile și pe web',
    features: 'Funcționalități', manual: 'Manual', extensibility: 'Extensii', uiFramework: 'Framework UI',
    more: 'Mai multe', history: 'Istoric', download: 'Descărcare', apiReference: 'Referință API',
    tutorials: 'Tutoriale', howTo: 'Ghiduri practice', setUp: 'Instalare și configurare', writeCode: 'Scrierea codului',
    buildRunTest: 'Compilare, rulare și testare', otherTools: 'Alte instrumente', fixProblems: 'Rezolvarea problemelor',
    reference: 'Referință', explanation: 'Explicații', onlyEnglish: ' (în engleză)',
    outline: 'Pe această pagină', previous: 'Pagina anterioară', next: 'Pagina următoare', edit: 'Editați această pagină pe GitHub',
    appearance: 'Aspect', menu: 'Meniu', toTop: 'Înapoi sus', colon: ': ',
    license: 'Licență', and: ' și ', notices: 'notificări privind componentele terțe', privacy: 'Confidențialitate',
    languageMenu: 'Schimbați limba', search: 'Căutare', clear: 'Ștergeți căutarea', noResults: 'Niciun rezultat pentru',
    select: 'selectare', navigate: 'navigare', close: 'închidere', details: 'Afișați lista detaliată', back: 'Înapoi'
  },
  tr: {
    label: 'Türkçe', lang: 'tr', ogLocale: 'tr_TR', feedback: 76,
    description: 'Windows, macOS ve Linux’ta C# ve .NET için ücretsiz, açık kaynaklı bir IDE', posterAlt: 'Masaüstünde, mobil cihazlarda ve web’de OpenAvalon gösterimi',
    features: 'Özellikler', manual: 'Kılavuz', extensibility: 'Uzantılar', uiFramework: 'UI çerçevesi',
    more: 'Diğer', history: 'Geçmiş', download: 'İndir', apiReference: 'API başvurusu',
    tutorials: 'Öğreticiler', howTo: 'Nasıl yapılır kılavuzları', setUp: 'Kurulum ve ayarlar', writeCode: 'Kod yazma',
    buildRunTest: 'Derleme, çalıştırma ve test etme', otherTools: 'Diğer araçlar', fixProblems: 'Sorun giderme',
    reference: 'Başvuru', explanation: 'Açıklamalar', onlyEnglish: ' (İngilizce)',
    outline: 'Bu sayfada', previous: 'Önceki sayfa', next: 'Sonraki sayfa', edit: 'Bu sayfayı GitHub’da düzenle',
    appearance: 'Görünüm', menu: 'Menü', toTop: 'Başa dön', colon: ': ',
    license: 'Lisans', and: ' ve ', notices: 'üçüncü taraf bildirimleri', privacy: 'Gizlilik',
    languageMenu: 'Dili değiştir', search: 'Ara', clear: 'Aramayı temizle', noResults: 'Sonuç bulunamadı:',
    select: 'seç', navigate: 'gezin', close: 'kapat', details: 'Ayrıntılı listeyi göster', back: 'Geri'
  }
}
