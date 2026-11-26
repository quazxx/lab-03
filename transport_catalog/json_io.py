"""Сохранение и загрузка каталога."""

import json

from transport_catalog.catalog import Catalog
from transport_catalog.errors import (
    CorruptedFileError,
    DuplicateIdError,
    InvalidRouteError,
    UnsupportedFormatVersionError,
)
from transport_catalog.route import Route


def save_catalog(catalog: Catalog, path: str) -> None:
    """Сохранить каталог."""
    routes = [
        {
            "id": route.id,
            "name": route.name,
            "category": route.category,
            "date": route.date,
            "origin": route.origin,
            "destination": route.destination,
        }
        for route in catalog
    ]
    document = {"format_version": 1, "routes": routes}
    with open(path, "w", encoding="utf-8") as file:
        json.dump(document, file, ensure_ascii=False)


def load_catalog(path: str) -> Catalog:
    """Загрузить каталог."""
    try:
        with open(path, encoding="utf-8") as file:
            document = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        raise CorruptedFileError("Файл поврежден.") from error

    if not isinstance(document, dict):
        raise CorruptedFileError("Файл поврежден.")

    version = document.get("format_version")
    if type(version) is not int:
        raise CorruptedFileError("Файл поврежден.")
    if version != 1:
        raise UnsupportedFormatVersionError("Неподдерживаемая версия формата.")

    rows = document.get("routes")
    if not isinstance(rows, list):
        raise CorruptedFileError("Файл поврежден.")

    catalog = Catalog()
    for row in rows:
        if not isinstance(row, dict):
            raise CorruptedFileError("Файл поврежден.")
        try:
            catalog.add(
                Route(
                    row["id"],
                    row["name"],
                    row["category"],
                    row["date"],
                    row["origin"],
                    row["destination"],
                )
            )
        except (KeyError, InvalidRouteError, DuplicateIdError) as error:
            raise CorruptedFileError("Файл поврежден.") from error
    return catalog