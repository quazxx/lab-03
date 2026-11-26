"""Демонстрация каталога."""

from transport_catalog.catalog import Catalog
from transport_catalog.errors import DuplicateIdError
from transport_catalog.route import Route


def main() -> None:
    """Показать добавление и ошибку дубликата."""
    catalog = Catalog()
    first = Route(
        "m1",
        "Сокольническая",
        "Метро",
        "1935",
        "Сокольники",
        "Парк культуры",
    )
    second = Route(
        "m2",
        "Замоскворецкая",
        "Метро",
        "1938",
        "Сокол",
        "Автозаводская",
    )
    duplicate = Route(
        "m1",
        "Арбатско-Покровская",
        "Метро",
        "1938",
        "Курская",
        "Киевская",
    )
    catalog.add(first)
    catalog.add(second)
    try:
        catalog.add(duplicate)
    except DuplicateIdError as error:
        print(error)
    print(len(catalog))
    for route in catalog:
        print(route.name)


if __name__ == "__main__":
    main()