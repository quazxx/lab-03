"""Проверка каталога."""

import pytest

from transport_catalog.catalog import Catalog
from transport_catalog.errors import (
    CatalogError,
    DuplicateIdError,
    InvalidRouteError,
    NotFoundError,
)
from transport_catalog.route import Route


def test_valid_catalog() -> None:
    """Правильный каталог."""
    catalog = Catalog()
    route1 = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    catalog.add(route1)
    assert catalog.get("m1") is route1
    assert len(catalog) == 1
    route2 = Route("m2", "Замоскворецкая", "Метро", "1938", "Сокол", "Автозаводская")
    catalog.add(route2)
    assert catalog.get("m2") is route2
    assert len(catalog) == 2


def test_duplicate_error() -> None:
    """Дубликат."""
    route1 = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    route2 = Route("m1", "Замоскворецкая", "Метро", "1938", "Сокол", "Автозаводская")
    catalog = Catalog()
    catalog.add(route1)
    with pytest.raises(DuplicateIdError): 
        catalog.add(route2)
    assert len(catalog) == 1


def test_get_missing() -> None:
    """Ошибка отсутствия."""
    route1 = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    catalog = Catalog()
    catalog.add(route1)
    with pytest.raises(NotFoundError):
        catalog.get("m5")


def test_remove() -> None:
    """Тест удаления."""
    route1 = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    route2 = Route("m2", "Замоскворецкая", "Метро", "1938", "Сокол", "Автозаводская")
    catalog = Catalog()
    catalog.add(route1)
    catalog.add(route2)
    catalog.remove("m1")
    assert len(catalog) == 1
    assert "m1" not in catalog
    with pytest.raises(NotFoundError):
        catalog.remove("m5")


def test_find_by_category() -> None:
    """Поиск по категории."""
    route1 = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    route2 = Route("m2", "Замоскворецкая", "Метро", "1938", "Сокол", "Автозаводская")
    route3 = Route("a1", "Тройка", "Автобус", "2020", "Китай-город", "Лубянка")
    catalog = Catalog()
    catalog.add(route1)
    catalog.add(route2)
    catalog.add(route3)
    assert catalog.find_by_category("Метро") == (route1, route2)
    assert catalog.find_by_category("метро") == ()


def test_find_by_name() -> None:
    """Поиск по имени."""
    route1 = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    route2 = Route("m2", "Замоскворецкая", "Метро", "1938", "Сокол", "Автозаводская")
    catalog = Catalog()
    catalog.add(route1)
    catalog.add(route2)
    assert catalog.find_by_name("Сокольническая") == (route1,)
    assert catalog.find_by_name("сокольническая") == (route1,)
    assert catalog.find_by_name("Замоскворецкая") == (route2,)
    assert catalog.find_by_name("замоскворецкая") == (route2,)


def test_iteration_order() -> None:
    """Тест порядка добавлений."""
    route1 = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    route2 = Route("m2", "Замоскворецкая", "Метро", "1938", "Сокол", "Автозаводская")
    catalog = Catalog()
    catalog.add(route1)
    catalog.add(route2)
    assert tuple(catalog) == (route1, route2)


def test_get_no_str() -> None:
    """Ошибка неверного типа данных."""
    catalog = Catalog()
    with pytest.raises(CatalogError):
        catalog.get(1)  # type: ignore[arg-type] 


def test_add_not_route() -> None:
    """Объект не является маршрутом."""
    catalog = Catalog()
    with pytest.raises(InvalidRouteError):
        catalog.add("не маршрут")  # type: ignore[arg-type] 