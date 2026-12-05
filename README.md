
# DataGuard — анализатор качества CSV-данных

**DataGuard** — приложение на Python для автоматического анализа качества данных в CSV-файлах. Оно обнаруживает распространённые проблемы в данных и формирует отчёты с результатами проверки.

Проект разработан в рамках AI Engineering Lab 2026.

## 1. Возможности проекта

DataGuard выполняет следующие проверки:

- Обнаружение пропущенных значений.
- Поиск дублирующихся строк.
- Проверка корректности адресов электронной почты.
- Проверка значений возраста.
- Подсчёт количества строк и столбцов.
- Определение проблем качества данных.

По результатам анализа программа создаёт:

- **HTML-отчёт** — визуальное представление результатов анализа.
- **JSON-файл** — результаты проверки в структурированном формате.

Приложение имеет интерфейс командной строки (CLI).

## 2. Используемые технологии

- **Python** — основной язык программирования.
- **Pandas** — обработка и анализ CSV-данных.
- **Pytest** — автоматизированное тестирование.
- **pytest-cov** — измерение покрытия кода тестами.
- **Ruff** — проверка качества и форматирования кода.
- **MyPy** — статическая проверка типов.
- **GitHub Actions** — автоматизация CI/CD.

## 3. Структура проекта

```text
dataguard-ai-engineering-lab/
│
├── .github/
│   └── workflows/
│       ├── 01-quality.yml
│       └── 02-project.yml
│
├── data/
│   └── sample.csv
│
├── reports/
│
├── src/
│   └── dataguard/
│       ├── __init__.py
│       ├── analyzer.py
│       ├── cli.py
│       ├── report.py
│       └── validators.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_report.py
│   ├── test_validators.py
│   └── test_cli.py
│
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── README.md
├── SUBMISSION.md
└── AI_MODELS.md
```

## 4. Установка проекта

Клонируйте репозиторий:

```bash
git clone https://github.com/lina-doubleR/dataguard-ai-engineering-lab.git
```

Перейдите в папку проекта:

```bash
cd dataguard-ai-engineering-lab
```

Установите зависимости:

```bash
python -m pip install -r requirements.txt
```

Установите проект:

```bash
python -m pip install -e .
```

## 5. Запуск приложения

Для анализа демонстрационного CSV-файла выполните:

```bash
dataguard data/sample.csv
```

Для указания собственных путей сохранения отчётов используйте:

```bash
dataguard data/sample.csv --output reports/report.html --json reports/results.json
```

После выполнения анализа приложение выводит информацию о результатах проверки и сохраняет отчёты.

## 6. Тестирование

Для запуска автоматизированных тестов:

```bash
python -m pytest -v
```

Для запуска тестов с измерением покрытия кода:

```bash
python -m pytest -v --cov=dataguard --cov-report=term-missing
```

## 7. Проверка качества кода

Проверка качества Python-кода:

```bash
python -m ruff check .
```

Проверка форматирования:

```bash
python -m ruff format --check .
```

Статическая проверка типов:

```bash
python -m mypy src/dataguard
```

## 8. GitHub Actions — автоматизация CI/CD

В проекте настроены два отдельных процесса GitHub Actions.

### 8.1. Quality CI

Файл: `.github/workflows/01-quality.yml`

Quality CI автоматически проверяет качество и корректность проекта.

Включает:

- Установку зависимостей.
- Проверку кода с помощью Ruff.
- Проверку форматирования с помощью Ruff Format.
- Запуск автоматизированных тестов Pytest.
- Измерение покрытия кода тестами.
- Проверку типов с помощью MyPy.

При обнаружении ошибок процесс завершается неуспешно.

[Открыть запуски Quality CI](https://github.com/lina-doubleR/dataguard-ai-engineering-lab/actions/workflows/01-quality.yml)

### 8.2. Project CI

Файл: `.github/workflows/02-project.yml`

Project CI проверяет работу самого приложения на демонстрационном CSV-файле.

Выполняемые действия:

1. Создание демонстрационного CSV-файла.
2. Запуск DataGuard для анализа данных.
3. Генерация HTML-отчёта.
4. Создание JSON-файла с результатами.
5. Проверка наличия созданных отчётов.
6. Загрузка результатов в GitHub Actions Artifacts.

[Открыть запуски Project CI](https://github.com/lina-doubleR/dataguard-ai-engineering-lab/actions/workflows/02-project.yml)

## 9. Результаты работы Project CI

После успешного выполнения Project CI результаты доступны в разделе **Artifacts** соответствующего запуска GitHub Actions.

Архив `dataguard-analysis-reports` содержит:

- `report.html` — HTML-отчёт с результатами анализа.
- `analysis-results.json` — результаты анализа в формате JSON.

Таким образом, Project CI проверяет не только запуск приложения, но и фактическое создание файлов с результатами.

## 10. Документация проекта

В репозитории также доступны следующие документы:

- `README.md` — описание проекта, установка и инструкции по запуску.
- `SUBMISSION.md` — информация о проекте и результатах выполнения CI.
- `AI_MODELS.md` — описание использования искусственного интеллекта при разработке проекта.

## 11. Авторство и использование ИИ

Проект разрабатывался самостоятельно с использованием Python и GitHub Actions.

ChatGPT использовался как вспомогательный инструмент для технических рекомендаций, объяснения ошибок и работы над документацией.

Подробная информация представлена в файле [AI_MODELS.md](AI_MODELS.md).

## 12. Репозиторий

[DataGuard AI Engineering Lab — GitHub](https://github.com/lina-doubleR/dataguard-ai-engineering-lab)
