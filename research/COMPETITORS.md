# Карта конкурентов и смежных проектов

Дата выборки: 9 декабря 2026. Репозитории ниже отобраны поиском по GitHub и выборочно изучены по README, деревьям файлов и конкретным `SKILL.md`. Списки из 20 ссылок для каждого runtime - **списки для мониторинга**, а не заявление о полном аудите содержимого каждого репозитория.

## 1С-специализированные проекты: самые важные

| Проект | Сильная сторона | Возможность для нашего проекта |
|---|---|---|
| [Desko77/claude-code-skills-1c](https://github.com/Desko77/claude-code-skills-1c) | Широкие операции с XML, метаданными, формами, CFE, валидаторы и дефект-каталог | Не копировать сотни команд; дать навигацию, границы проверок и доказуемый отчет |
| [Nikolay-Shirokov/cc-1c-skills](https://github.com/Nikolay-Shirokov/cc-1c-skills) | Workflow конфигуратора, CFE, EPF, БД, разные runtime-порты | Следить за объемом, дублированием и безопасностью команд |
| [vgtitov/bsl-ai-toolkit](https://github.com/vgtitov/bsl-ai-toolkit) | Роли аналитика, разработчика, тестировщика, DBA, администратора и support | Сильная ширина; усилить доказательность, обучение по уровням и экономный контекст |
| [Muredsa/1C-Enterprise-Agent-Toolkit](https://github.com/Muredsa/1C-Enterprise-Agent-Toolkit) | Изолированные сессии, selective export, lifecycle расширений и cleanup | Заимствовать safety contract и lifecycle |
| [Romandredan/1c-quality-gate](https://github.com/Romandredan/1c-quality-gate) | Риск-ориентированный quality gate, раздельные слои проверок | Встроить уровни риска и `skipped` с причиной |
| [fserg/1c-lsp-mcp-skill](https://github.com/fserg/1c-lsp-mcp-skill) | MCP/CLI-обертка над BSL LSP, диагностика и навигация | Учитывать состояние сервера, индексирование и пределы анализа |
| [1c-syntax/claude-code-bsl-lsp](https://github.com/1c-syntax/claude-code-bsl-lsp) | Claude plugin с LSP, auto-update, hooks и диагностикой | Отделять LSP-интеграцию от прикладных инструкций |
| [SolovievHub/1c-standards-claude-skill](https://github.com/SolovievHub/1c-standards-claude-skill) | Корпус стандартов, контекстная загрузка правил и словарь | Проверять права на распространение стандартов; не копировать неопубликованные тексты |
| [Diversus23/1c-feature-dev](https://github.com/Diversus23/1c-feature-dev) | Адаптивный workflow: исследование → архитектура → согласование → реализация → ревью | Масштабировать по риску, без многоагентности для простых задач |
| [rmartynenko/workflow-dev-1c-claude-code](https://github.com/rmartynenko/workflow-dev-1c-claude-code) | Project memory, правила, агенты и задачи | Не повторять полный контекст в каждом навыке |
| [nixlavr/1c-edt-skills-ai](https://github.com/nixlavr/1c-edt-skills-ai) | EDT build workflow и review по v8std | Указывать prerequisites и границы сборки/запуска |
| [id0mas7er/1c-codex-skills](https://github.com/id0mas7er/1c-codex-skills) | Codex тестирование/ревью, read-only режим, MCP integration | Поддерживать read-only review и тестовые адаптеры как опцию |
| [Mezeo-22/codex-skills-1c](https://github.com/Mezeo-22/codex-skills-1c) | Широкий набор skills с портами для разных сред | Избегать неконтролируемого размножения копий |
| [1c-syntax/bsl-language-server](https://github.com/1c-syntax/bsl-language-server) | Статический анализ и LSP | Правильно вызывать и объяснять пределы диагностики |
| [1c-syntax/1c-syntax](https://github.com/1c-syntax/1c-syntax) | Инструменты и соглашения BSL-экосистемы | Ссылаться на конкретные правила и версии |
| [TAB1C/onec-vibecoding](https://github.com/TAB1C/onec-vibecoding) | AI-assisted 1C development | Использовать как материал для eval cases |
| [andrejkaxz/Vanessa_for_AI](https://github.com/andrejkaxz/Vanessa_for_AI) | Связка Vanessa Automation и AI | Отделять генерацию сценария от реального прогона |
| [artbear/1C-Runtime-Developer-Tools](https://github.com/artbear/1C-Runtime-Developer-Tools) | Runtime-инструменты разработчика | Включать в tooling-карту после проверки актуальных релизов |

## Сопоставление

- **XML/метаданные:** Desko77 и Nikolay-Shirokov.
- **Безопасность сессий и работа с ИБ:** Muredsa.
- **Риск-ориентированная инженерная проверка:** Romandredan.
- **Роли и end-to-end процессы:** vgtitov.
- **Навигация и диагностика кода:** fserg и 1c-syntax.
- **Формальные стандарты:** SolovievHub.
- **Адаптивный feature workflow:** Diversus23.

## Codex и кросс-платформенные Skills: 20 ссылок

Эти проекты относятся к Codex, общему стандарту или имеют Codex-порт. Список полезен как watchlist; не каждый внутренний файл был полностью изучен.

1. [OpenAI plugins](https://github.com/openai/plugins) - актуальные примеры плагинов и Skills.
2. [OpenAI skills (deprecated)](https://github.com/openai/skills) - для истории, не брать как актуальный шаблон.
3. [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) - общий формат.
4. [mattpocock/skills](https://github.com/mattpocock/skills) - инженерные навыки.
5. [vercel-labs/skills](https://github.com/vercel-labs/skills) - skills и tooling.
6. [google/skills](https://github.com/google/skills) - примеры skills.
7. [anthropics/skills](https://github.com/anthropics/skills) - общий формат и skill creator.
8. [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) - каталог skills.
9. [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) - каталог навыков.
10. [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) - специализированные workflows.
11. [wshobson/agents](https://github.com/wshobson/agents) - агенты и workflow.
12. [affaan-m/ECC](https://github.com/affaan-m/ECC) - engineering practices для coding agents.
13. [NVIDIA/skills](https://github.com/NVIDIA/skills) - прикладные skills.
14. [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) - оценка и инструменты skills.
15. [heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills) - каталог.
16. [K-Dense-AI/mimeo](https://github.com/K-Dense-AI/mimeo) - библиотека/обработка знаний.
17. [softaworks/agent-toolkit](https://github.com/softaworks/agent-toolkit) - инструментарий агента.
18. [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) - предметные skills.
19. [manhvann/codexkit](https://github.com/manhvann/codexkit) - Codex toolkit.
20. [ningzimu/codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill) - специализированный Codex skill.

## Claude Code Skills: 20 ссылок

1. [Anthropic skills](https://github.com/anthropics/skills) - официальный каталог.
2. [Claude plugins official](https://github.com/anthropics/claude-plugins-official) - официальные plugin examples.
3. [Claude Code templates](https://github.com/davila7/claude-code-templates) - templates.
4. [Everything Claude Code](https://github.com/WorldFlowAI/everything-claude-code) - большой набор workflow.
5. [Awesome Claude Code](https://github.com/hesreallyhim/awesome-claude-code) - обзор экосистемы.
6. [Claude Code Showcase](https://github.com/ChrisWiles/claude-code-showcase) - примеры конфигураций.
7. [Claude Code Ultimate Guide](https://github.com/FlorianBruniaux/claude-code-ultimate-guide) - руководство.
8. [Claude Code toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit) - инструменты и навыки.
9. [Claude Code infrastructure showcase](https://github.com/diet103/claude-code-infrastructure-showcase) - инфраструктура.
10. [Claude Code guide](https://github.com/zebbern/claude-code-guide) - пользовательские материалы.
11. [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills) - skills catalog.
12. [emilkowalski/skills](https://github.com/emilkowalski/skills) - skills examples.
13. [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips) - практические приемы.
14. [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) - доменные skills.
15. [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) - набор навыков.
16. [alirezarezvani/claude-code-skills](https://github.com/alirezarezvani/claude-code-skills) - skills toolkit.
17. [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) - learning/reasoning patterns.
18. [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) - исследовательские навыки.
19. [ChrisWiles/claude-code-showcase](https://github.com/ChrisWiles/claude-code-showcase) - project setup examples.
20. [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) - контекстные и токенные подходы.

## Наша дифференциация

1. Курс для человека и skills для агента - связанные, но не смешанные слои.
2. Прозрачный version scope: урок не обещает применимость на любом 1С релизе.
3. Контракты качества: нельзя назвать ревью чистым без обязательных проверок.
4. Конкретные лабораторные по ошибкам и краевым условиям, а не демонстрационные «hello world».
5. Skills с ограниченным scope и внешними references, чтобы не сжигать контекст.
6. Socratic Tutor как отдельный учебный режим с накоплением подтвержденной компетенции.
7. Отчет о том, что агент сделал, что инструмент доказал и что осталось непроверенным.

## Что сознательно не копируем

- проприетарные стандарты и тексты, если лицензия на копирование не подтверждена;
- чужие скрипты и бинарные утилиты;
- непроверенные claims о «полной компиляции» без реального компилятора;
- принудительную многоагентность на каждом изменении;
- огромный общий prompt, который всегда загружается независимо от задачи.


## Метод сбора и ограничения

Поиск выполнялся по GitHub-запросам для 1C/BSL, `Claude Code skills 1C`, `1C Codex skill`, Agent Skills и инженерных skills. Деревья репозиториев и README изучались у наиболее релевантных проектов; примеры `SKILL.md` выборочно открывались у Desko77, Muredsa, fserg, SolovievHub и других перечисленных проектов. Не каждый SKILL.md во всех репозиториях прочитан целиком. Публичные поисковые результаты могут быть неполными и изменяться.

Ключевые уроки, извлеченные из конкретных примеров:
- У Desko77 видна ценность детерминированных XML-валидаторов и каталога дефектов с ID, локацией и severity.
- У Muredsa ценны изолированные сессии, выборочная выгрузка объектов, манифест сессии, безопасная очистка и разделение статической проверки от проверки применимости.
- У fserg сильная сторона - отдельные CLI/MCP команды поверх BSL LSP с точными границами capabilities и предупреждением о прогреве индекса.
- У SolovievHub - большая библиотека стандартов, но важно не копировать контент с неподтвержденной лицензией.
- У Romandredan - риск-зависимая глубина проверок, evidence trail, каталог антипаттернов и запрет на verdict «чисто» при непроверенных файлах.
- У vgtitov - ширина ролей от аналитика до DBA; риск - рост объема и контекстной стоимости при чрезмерном количестве глобальных правил.

Наша реалистичная цель не «победить всех по числу навыков», а быть точнее в триггерах, лучше объяснять ограничения, уметь проверять фактические результаты и давать человеку обучающий курс с артефактами.
