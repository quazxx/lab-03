"""Ошибки каталога транспортных маршрутов."""


class CatalogError(Exception):
    """Базовая ошибка."""


class InvalidRouteError(CatalogError):
    """Неверная сущность."""


class DuplicateIdError(CatalogError):
    """Дубликат ID."""


class NotFoundError(CatalogError):
    """Объект не найден."""


class UnsupportedFormatVersionError(CatalogError):
    """Неподдерживаемая версия формата."""


class CorruptedFileError(CatalogError):
    """Поврежденный файл."""
