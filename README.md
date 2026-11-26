# Каталог транспортных маршрутов

Лабораторная работа: каталог объектов в памяти и сохранение в JSON.

## Запуск

```bash
uv venv --python 3.14
uv pip install -r requirements-dev.txt
```

Демонстрация:

```bash
.venv/bin/python demo.py
```

Тесты:

```bash
.venv/bin/python -m pytest -v
```

## Состав

- `transport_catalog/route.py` — маршрут
- `transport_catalog/catalog.py` — каталог
- `transport_catalog/json_io.py` — сохранение и загрузка
- `transport_catalog/errors.py` — ошибки
- `demo.py` — пример работы