# Каталог транспортных маршрутов

Лабораторная работа: каталог объектов предметной области «транспортные маршруты».

Каталог хранит маршруты в памяти. У каждого маршрута есть уникальный строковый id, название, категория, дата, пункт отправления и пункт назначения. Неверный маршрут не создаётся и в каталог не попадает. Каталог можно сохранить в JSON и загрузить обратно.

## Требования

- Python 3.12 или новее. В этой работе используется 3.14.
- [uv](https://docs.astral.sh/uv/) для виртуального окружения.

Команды ниже запускаются из корня репозитория, из папки `lab-03`.

## Установка

### macOS и Linux

```bash
uv venv --python 3.14
source .venv/bin/activate
uv pip install -r requirements-dev.txt
```

Дальше можно вызывать `python`, `pytest`, `ruff` и `mypy` напрямую. Без активации окружения те же команды выглядят так:

```bash
.venv/bin/python demo.py
.venv/bin/python -m pytest -v
.venv/bin/ruff check .
.venv/bin/mypy transport_catalog tests demo.py
```

### Windows

В PowerShell:

```powershell
uv venv --python 3.14
.venv\Scripts\Activate.ps1
uv pip install -r requirements-dev.txt
```

В cmd:

```bat
uv venv --python 3.14
.venv\Scripts\activate.bat
uv pip install -r requirements-dev.txt
```

Без активации окружения:

```bat
.venv\Scripts\python demo.py
.venv\Scripts\python -m pytest -v
.venv\Scripts\ruff check .
.venv\Scripts\mypy transport_catalog tests demo.py
```

`uv sync` здесь не ставит инструменты: pytest, ruff, mypy и pre-commit перечислены в `requirements-dev.txt`.

## Демонстрация

```bash
python demo.py
```

Скрипт создаёт два маршрута, пытается добавить третий с уже занятым id и печатает ошибку. После ошибки программа не останавливается и выводит число маршрутов и их названия:

```text
ID уже существует.
2
Сокольническая
Замоскворецкая
```

## Тесты

```bash
python -m pytest -v
```

Проверяются создание маршрута, ошибки при неверных данных, добавление, поиск, удаление, повторный id, порядок обхода, сохранение и загрузка JSON, повреждённый файл и неподдерживаемая версия формата.

## Проверки

```bash
ruff check .
mypy transport_catalog tests demo.py
```

Перед коммитом те же проверки запускает pre-commit. Хук ставится один раз:

```bash
pre-commit install
```

## Сохранение в JSON

Демонстрация файл не создаёт. Сохранение вызывается отдельно и пишет туда, какой путь передан:

```bash
python -c "from transport_catalog.catalog import Catalog; from transport_catalog.route import Route; from transport_catalog.json_io import save_catalog, load_catalog; catalog = Catalog(); catalog.add(Route('m1', 'Сокольническая', 'Метро', '1935', 'Сокольники', 'Парк культуры')); save_catalog(catalog, 'catalog.json'); print(load_catalog('catalog.json').get('m1').name)"
```

В корне появится `catalog.json`. В корне файла поле `format_version` всегда равно 1: это версия схемы, а не номер изменения данных. Загрузчик принимает только версию 1. Файл сначала читается как обычные данные, затем из них создаются маршруты. Если файл повреждён, загрузка выбрасывает ошибку и не возвращает каталог.

После показа файл можно удалить: `rm catalog.json` на macOS и Linux, `del catalog.json` в Windows.

## Состав

- `transport_catalog/route.py` — маршрут и проверка полей
- `transport_catalog/catalog.py` — каталог: добавление, поиск, удаление, длина, обход и проверка id
- `transport_catalog/json_io.py` — сохранение и загрузка
- `transport_catalog/errors.py` — ошибки предметной области
- `demo.py` — пример работы
- `tests/` — тесты

Поиск по категории сравнивает строку целиком. Поиск по названию не учитывает регистр. Обход идёт в порядке добавления. Методы поиска возвращают новый кортеж, а не внутреннее хранилище каталога.
