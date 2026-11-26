"""Проверка JSON."""

import json
from pathlib import Path

import pytest

from transport_catalog.catalog import Catalog
from transport_catalog.errors import CorruptedFileError, UnsupportedFormatVersionError
from transport_catalog.json_io import load_catalog, save_catalog
from transport_catalog.route import Route


def test_round_trip(tmp_path: Path) -> None:
    """Сохранение и загрузка."""
    catalog = Catalog()
    route = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    catalog.add(route)
    path = tmp_path / "catalog.json"
    save_catalog(catalog, str(path))
    loaded = load_catalog(str(path))
    assert len(loaded) == 1
    assert loaded.get("m1") == route


def test_corrupted_file(tmp_path: Path) -> None:
    """Поврежденный файл."""
    path = tmp_path / "bad.json"
    path.write_text("{", encoding="utf-8")
    with pytest.raises(CorruptedFileError):
        load_catalog(str(path))


def test_unknown_version(tmp_path: Path) -> None:
    """Неподдерживаемая версия."""
    path = tmp_path / "version.json"
    path.write_text(
        json.dumps({"format_version": 2, "routes": []}),
        encoding="utf-8",
    )
    with pytest.raises(UnsupportedFormatVersionError):
        load_catalog(str(path))


def test_failed_load_keeps_catalog(tmp_path: Path) -> None:
    """Неудачная загрузка не меняет каталог."""
    catalog = Catalog()
    route = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    catalog.add(route)
    path = tmp_path / "bad.json"
    path.write_text("{", encoding="utf-8")
    with pytest.raises(CorruptedFileError):
        load_catalog(str(path))
    assert len(catalog) == 1
    assert catalog.get("m1") is route