"""Каталог."""

from collections.abc import Iterator

from transport_catalog.errors import (
    CatalogError,
    DuplicateIdError,
    InvalidRouteError,
    NotFoundError,
)
from transport_catalog.route import Route


class Catalog:
    """Каталог маршрутов."""

    def __init__(self) -> None:
        self._items: dict[str, Route] = {}

    def add(self, item: Route) -> None:
        if not isinstance(item, Route):
            raise InvalidRouteError("Ошибка добавления маршрута. Проверьте вводимые данные.")
        if item.id in self._items:
            raise DuplicateIdError("ID уже существует.")
        self._items[item.id] = item

    def get(self, item_id: str) -> Route:
        if not isinstance(item_id, str):
            raise CatalogError("ID должен быть строкой.")
        if item_id not in self._items:
            raise NotFoundError("ID не существует.")
        return self._items[item_id]

    def remove(self, item_id: str) -> None:
        if not isinstance(item_id, str):
            raise CatalogError("ID должен быть строкой.")
        if item_id not in self._items:
            raise NotFoundError("ID не существует.")
        del self._items[item_id]

    def find_by_category(self, category: str) -> tuple[Route, ...]:
        if not isinstance(category, str):
            raise CatalogError("Категория должна быть строкой.")
        return tuple(route for route in self._items.values() if route.category == category)

    def find_by_name(self, query: str) -> tuple[Route, ...]:
        if not isinstance(query, str):
            raise CatalogError("Название должно быть строкой.")
        return tuple(route for route in self._items.values() if route.name.lower() == query.lower())

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[Route]:
        return iter(self._items.values())

    def __contains__(self, item_id: object) -> bool:
        if not isinstance(item_id, str):
            return False
        return item_id in self._items
