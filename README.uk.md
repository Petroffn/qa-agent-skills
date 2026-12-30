# QA Agent Skills

[English](README.md) · **Українська**

[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Skills: 12](https://img.shields.io/badge/skills-12-blue)](#каталог)
[![Workflows](https://img.shields.io/badge/Workflows-3-blue)](#робочі-процеси)
[![Testing types](https://img.shields.io/badge/Testing%20types-7-blue)](#види-тестування)
[![Skill engineering](https://img.shields.io/badge/Skill%20engineering-2-blue)](#інженерія-скілів)
[![skills.sh](https://img.shields.io/badge/ecosystem-skills.sh-black)](https://skills.sh/)

Я досліджую, як агенти можуть допомагати тестувати реальні проєкти — від перевірки pull request до виконання сценарію на віртуальному телефоні. Це відкритий набір таких інструментів для Codex і Claude Code англійською та українською.

[Швидкий старт](#швидкий-старт) · [Вибір скіла](#вибір-скіла) · [Повний каталог](#каталог) · [Мобільний MCP](#мобільний-mcp) · [Ліцензія MIT](LICENSE)

## Що всередині

| Компонент | Що ви отримаєте |
|---|---|
| 10 QA-скілів | Перевірка змін, підготовка тест-кейсів, відтворення багів, перевірка вебсценаріїв, API й мобільних застосунків, написання автотестів. |
| 2 скіли для оцінювання скілів | Перевірка того, як агент використовує скіл і чи правильно він працює після зміни. |
| Мобільний MCP | Запуск застосунків, натискання, введення тексту та знімки екрана на iOS Simulator або Android Emulator. |

Усі 12 скілів доступні двома мовами. Можна встановити окремі скіли або всю збірку. Інструкції, команди тестування й середовища агент бере з вашого проєкту.

## Швидкий старт

Клонуйте репозиторій з облікового запису, який має доступ. У каталозі проєкту виконайте:

```sh
python3 /absolute/path/to/qa-agent-skills/scripts/install-skills.py --agent codex --lang uk
```

Для Claude Code використовуйте `--agent claude`, для англійської версії — `--lang en`, для окремого скіла — `--skill qa-review`. За замовчуванням скіли встановлюються в проєкт. Дивіться [встановлення й оновлення](docs/install.uk.md) та [налаштування мобільного MCP](docs/mobile-setup.uk.md).

Приклад запиту: «Використай qa-review, перевір цю зміну та покажи виконані перевірки з доказами».

## Вибір скіла

| Хочу… | З чого почати |
|---|---|
| Перевірити pull request і побачити, які перевірки пройшли | `qa-review` |
| Перетворити скаргу користувача на відтворювані кроки | `qa-bug-investigation` |
| Підготувати тест-кейси для нової функції | `qa-test-design` |
| Виконати сценарій на віртуальному телефоні | `qa-mobile-flow` |

## Каталог

### Робочі процеси

| Скіл | Результат |
|---|---|
| [qa-review](skills/uk/qa-review/SKILL.md) | Висновок QA і докази для конкретної ревізії |
| [qa-regression-selection](skills/uk/qa-regression-selection/SKILL.md) | Регресійне покриття змін з урахуванням ризиків |
| [qa-bug-investigation](skills/uk/qa-bug-investigation/SKILL.md) | Кроки відтворення помилки та докази |

### Види тестування

| Скіл | Результат |
|---|---|
| [qa-requirements-review](skills/uk/qa-requirements-review/SKILL.md) | Пріоритезовані питання щодо неясних або нетестованих вимог |
| [qa-test-design](skills/uk/qa-test-design/SKILL.md) | Пріоритезовані тест-кейси зі спостережуваними результатами |
| [qa-explore](skills/uk/qa-explore/SKILL.md) | Знахідки й покриття дослідницької сесії |
| [qa-web-flow](skills/uk/qa-web-flow/SKILL.md) | Результати браузерного сценарію та докази |
| [qa-api-contract](skills/uk/qa-api-contract/SKILL.md) | Спостережувані розбіжності з контрактом API |
| [qa-mobile-flow](skills/uk/qa-mobile-flow/SKILL.md) | Результати мобільного сценарію для кожної платформи |
| [qa-automation](skills/uk/qa-automation/SKILL.md) | Автотест у стеку проєкту та результат запуску |

### Інженерія скілів

| Скіл | Результат |
|---|---|
| [skill-evaluation](skills/uk/skill-evaluation/SKILL.md) | Оцінювання агента за спостережуваними критеріями |
| [skill-change-verification](skills/uk/skill-change-verification/SKILL.md) | Перевірки, що відповідають змінам скіла |

## Мобільний MCP

Передайте агенту свою збірку `.app` для симулятора або `.apk` для емулятора та сценарій перевірки. Щоб спочатку перевірити підключення, відкрийте системні налаштування і зробіть знімок екрана.

Перехід у налаштуваннях і знімки екрана перевірено на Android Emulator та iPhone 17 Pro Max з iOS 26.5. Після [налаштування мобільного MCP](docs/mobile-setup.uk.md#ios-smoke) відкрийте запущений симулятор і виконайте в корені репозиторію:

```sh
.venv/bin/python scripts/smoke-mobile.py --ios-settings
```

Команда відкриває Settings, натискає General за міткою доступності, перевіряє заголовок General і зберігає два PNG у `smoke-artifacts/`.

## Перевірка

Запустіть `python3 scripts/validate-skills.py` для перевірки пакетів. [Поведінкові сценарії](evals/README.md) можна виконувати обома мовами й в обох агентах. [Ліцензія MIT](LICENSE).
