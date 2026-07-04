# Система бронирования для парикмахерской

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-0.136-009688?logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-✓-316192?logo=postgresql)
![JWT](https://img.shields.io/badge/Auth-JWT-black?logo=jsonwebtokens)

</div>

## О проекте

Barbershop Booking — это веб-приложение для онлайн-записи в парикмахерскую. Система позволяет клиентам самостоятельно бронировать удобное время без звонков администратору, что значительно упрощает работу руководителя и повышает удобство для посетителей.

## Возможности

- Онлайн-запись — выбор свободной даты, времени и мастера

- Выбор специалиста — клиент видит доступных мастеров и может записаться к конкретному

- Email-уведомления — письмо об успешной записи сразу после бронирования

- Подтверждение записи — автоматическое напоминание за сутки до визита


## Как это работает

1. Клиент заходит на сайт и выбирает удобную дату

2. Система показывает свободные временные слоты и доступных мастеров

3. Клиент заполняет контактные данные и подтверждает запись

4. На почту приходит уведомление о записи, а за день до визита письме с возможностью подтверждения 

## Технологии

| Технология | Назначение |
|------------|------------|
| **FastAPI** | Веб-фреймворк для построения API |
| **Uvicorn** | ASGI-сервер для запуска приложения |
| **SQLAlchemy** | ORM для работы с базой данных |
| **PostgreSQL** | Реляционная база данных |
| **Psycopg2** | Драйвер для подключения к PostgreSQL |
| **Pydantic** | Валидация данных и настройки |
| **PyJWT** | Генерация и проверка JWT-токенов |
| **Bcrypt** | Хеширование паролей |
| **AuthX** | Дополнительные инструменты аутентификации |
| **fastapi.testclient** | Для тестирования |

## Установка и запуск

### 1. Клонирование репозитория
```
git clone https://gitlab.com/levsha_spirit/barbershop_booking.git
cd barbershop-booking
```

### 2. Создание виртуального окружения
```
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Установка зависимостей
```
pip install -r requirements.txt
```

### 4. Переменные окружения
создайте файл .env и заполните поля
```
DB_URL = ""
MAIL_USERNAME = ""
MAIL_PASSWORD = ""
JWT_SECRET_KEY = ""
```

### 5. Запуск 
```
uvicorn main:app --reload
```
Документация будет доступна по адресу http://localhost:8000/docs

## Контакты

- Email: [danil1evsha@yandex.ru](mailto:danil1evsha@yandex.ru)
- Telegram: [@www18345](https://t.me/www18345)