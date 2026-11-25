"""Модель транспортного маршрута."""

from dataclasses import dataclass

from transport_catalog.errors import InvalidRouteError


@dataclass
class Route:
    """Маршрут."""

    id: str
    name: str
    category: str
    date: str
    origin: str
    destination: str

    def __post_init__(self) -> None:
        """Проверка полей."""

        if not isinstance(self.id, str) or self.id.strip() == "":
            raise InvalidRouteError("ID должен быть непустой строкой.")

        if not isinstance(self.name, str) or self.name.strip() == "":
            raise InvalidRouteError("Название должно быть непустой строкой.")

        if not isinstance(self.category, str) or self.category.strip() == "":
            raise InvalidRouteError("Категория должна быть непустой строкой.")

        if not isinstance(self.date, str) or self.date.strip() == "":
            raise InvalidRouteError("Дата должна быть непустой строкой.")

        if not isinstance(self.origin, str) or self.origin.strip() == "":
            raise InvalidRouteError("Пункт отправления должен быть непустой строкой.")

        if not isinstance(self.destination, str) or self.destination.strip() == "":
            raise InvalidRouteError("Пункт назначения должен быть непустой строкой.")

        if self.origin.strip().lower() == self.destination.strip().lower():
            raise InvalidRouteError("Пункт отправления не должен совпадать с пунктом назначения.")

