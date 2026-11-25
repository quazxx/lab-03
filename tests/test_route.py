"""Проверка модели маршрута."""

import pytest

from transport_catalog.errors import InvalidRouteError
from transport_catalog.route import Route


def test_valid_route() -> None:
    """Верный маршрут."""
    route = Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")
    assert route.id == "m1"
    assert route.name == "Сокольническая"
    assert route.category == "Метро"
    assert route.date == "1935"
    assert route.origin == "Сокольники"
    assert route.destination == "Парк культуры"


def test_invalid_id() -> None:
    """Неверный ID."""
    with pytest.raises(InvalidRouteError):
        Route(1, "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")  # type: ignore[arg-type]


def test_invalid_name() -> None:
    """Неверное название."""
    with pytest.raises(InvalidRouteError):
        Route("m1", 2, "Метро", "1935", "Сокольники", "Парк культуры")  # type: ignore[arg-type]


def test_invalid_category() -> None:
    """Неверная категория."""
    with pytest.raises(InvalidRouteError):
        Route("m1", "Сокольническая", 3, "1935", "Сокольники", "Парк культуры")  # type: ignore[arg-type]


def test_invalid_date() -> None:
    """Неверная дата."""
    with pytest.raises(InvalidRouteError):
        Route("m1", "Сокольническая", "Метро", 4, "Сокольники", "Парк культуры")  # type: ignore[arg-type]


def test_invalid_origin() -> None:
    """Неверный пункт отправления."""
    with pytest.raises(InvalidRouteError):
        Route("m1", "Сокольническая", "Метро", "1935", 5, "Парк культуры")  # type: ignore[arg-type]


def test_invalid_destination() -> None:
    """Неверный пункт назначения."""
    with pytest.raises(InvalidRouteError):
        Route("m1", "Сокольническая", "Метро", "1935", "Сокольники", 6)  # type: ignore[arg-type]


def test_empty_id() -> None:
    """Пустое поле ID."""
    with pytest.raises(InvalidRouteError):
        Route("", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")


def test_blank_id() -> None:
    """Поле ID заполнено пробелами."""
    with pytest.raises(InvalidRouteError):
        Route("     ", "Сокольническая", "Метро", "1935", "Сокольники", "Парк культуры")


def test_same_origin_and_destination() -> None:
    """Пункт отправления и пункт назначения совпадают."""
    with pytest.raises(InvalidRouteError):
        Route("m1", "Сокольническая", "Метро", "1935", "парк культуры", "Парк культуры")



