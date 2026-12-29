# QA Agent Skills

[English](README.md)

QA-процеси для агентів розробки англійською та українською. Для кожного встановлення оберіть одну мову. Скіли використовують інструкції, команди тестування й середовища цільового проєкту.

## Встановлення

Клонуйте репозиторій з облікового запису, який має доступ. У каталозі проєкту виконайте:

```sh
python3 /absolute/path/to/qa-agent-skills/scripts/install-skills.py --agent codex --lang uk
```

Для Claude Code використовуйте `--agent claude`, для англійської версії — `--lang en`, для окремого скіла — `--skill qa-review`. За замовчуванням скіли встановлюються в проєкт. Дивіться [встановлення й оновлення](docs/install.uk.md) та [налаштування мобільного MCP](docs/mobile-setup.uk.md).

Приклад запиту: «Використай qa-review, перевір цю зміну та покажи виконані перевірки з доказами».

## Каталог

| Скіл | Результат |
|---|---|
| [qa-review](skills/uk/qa-review/SKILL.md) | Висновок QA і докази для конкретної ревізії |
| [qa-requirements-review](skills/uk/qa-requirements-review/SKILL.md) | Пріоритезовані питання щодо неясних або нетестованих вимог |
| [qa-test-design](skills/uk/qa-test-design/SKILL.md) | Пріоритезовані тест-кейси зі спостережуваними результатами |
| [qa-regression-selection](skills/uk/qa-regression-selection/SKILL.md) | Регресійне покриття змін з урахуванням ризиків |
| [qa-explore](skills/uk/qa-explore/SKILL.md) | Знахідки й покриття дослідницької сесії |
| [qa-bug-investigation](skills/uk/qa-bug-investigation/SKILL.md) | Кроки відтворення помилки та докази |
| [qa-web-flow](skills/uk/qa-web-flow/SKILL.md) | Результати браузерного сценарію та докази |
| [qa-api-contract](skills/uk/qa-api-contract/SKILL.md) | Спостережувані розбіжності з контрактом API |
| [qa-mobile-flow](skills/uk/qa-mobile-flow/SKILL.md) | Результати мобільного сценарію для кожної платформи |
| [qa-automation](skills/uk/qa-automation/SKILL.md) | Автотест у стеку проєкту та результат запуску |
| [skill-evaluation](skills/uk/skill-evaluation/SKILL.md) | Оцінювання агента за спостережуваними критеріями |
| [skill-change-verification](skills/uk/skill-change-verification/SKILL.md) | Перевірки, що відповідають змінам скіла |

Мобільний MCP підключається до iOS Simulator і Android Emulator та приймає збірки користувача. Для швидкої перевірки інтеграції використовуйте системні налаштування.

## Перевірка

Запустіть `python3 scripts/validate-skills.py` для перевірки пакетів. [Поведінкові сценарії](evals/README.md) можна виконувати обома мовами й в обох агентах. [Ліцензія MIT](LICENSE).
