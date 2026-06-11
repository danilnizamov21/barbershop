
from fastapi import HTTPException, status


class AuthenticationError(HTTPException):
    """401 - Неверные credentials"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль"
        )


class UserAlreadyExistsError(HTTPException):
    """409 - Пользователь уже существует"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail="Пользователь с таким именем уже существует"
        )


class MasterNotFoundError(HTTPException):
    """404 - Мастер не найден"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Мастер не найден"
        )


class ServiceNotFoundError(HTTPException):
    """404 - Услуга не найдена"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Услуга не найдена"
        )


class SlotNotAvailableError(HTTPException):
    """409 - Слот недоступен/уже забронирован"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail="Выбранное время уже забронировано"
        )


class BookingConflictError(HTTPException):
    """409 - Конфликт при бронировании"""
    def __init__(self, detail: str = "Конфликт при бронировании"):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=detail
        )


class InvalidBookingError(HTTPException):
    """400 - Неправильное бронирование"""
    def __init__(self, detail: str = "Невозможно создать бронирование"):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail
        )


class ScheduleConflictError(HTTPException):
    """409 - Конфликт расписания"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail="Конфликт в расписании мастера"
        )


class PermissionDeniedError(HTTPException):
    """403 - Нет прав доступа"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Нет прав доступа"
        )


class DatabaseError(HTTPException):
    """500 - Ошибка базы данных"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Ошибка базы данных. Попробуйте позже"
        )


class ValidationError(HTTPException):
    """422 - Ошибка валидации"""
    def __init__(self, detail: str = "Ошибка валидации данных"):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=detail
        )
