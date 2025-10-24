# Проект "Where to Go" — Карта достопримечательностей

Это веб-приложение на Django, которое отображает интерактивную карту с местами и их деталями (описаниями и фотографиями).
Проект выполнен как тестовое задание, с учётом заданных шагов и требований. 
Некоторые аспекты не реализованы в полном объёме или упрощены.

Фронтенд, фото и описания взяты из репозитория: https://github.com/devmanorg/where-to-go-frontend/tree/master

Демо: https://cherletskiy.pythonanywhere.com/

## Описание
- **Карта:** Использует библиотеку Leaflet для отображения меток на основе GeoJSON.
- **API:** Предоставляет эндпоинты для получения данных мест и их деталей.
- **Админка:** Позволяет добавлять, редактировать места и загружать фото.

## Требования
- Python 3.10+
- Django 5.2+
- SQLite (по умолчанию) или PostgreSQL (опционально)

## Установка

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/Cherletskiy/where_to_go_django.git
   cd where-to-go-django
   ```

2. **Создайте виртуальное окружение:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # На Linux/Mac
   .venv\Scripts\activate     # На Windows
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Настройте переменные окружения:**
   - Создайте файл `.env` в корне проекта или переименуйте `_env`:
     ```
     SECRET_KEY=your-very-secure-secret-key-here
     DEBUG=True
     ```
   - (Для PostgreSQL, если нужно: добавьте `DB_NAME`, `DB_USER` и т.д.) подробнее в файле `_env`

5. **Примените миграции:**
   ```bash
   python manage.py migrate
   ```

6. **Создайте суперпользователя (админа):**
   ```bash
   python manage.py createsuperuser
   ```
   - Следуйте инструкциям: введи имя пользователя, email и пароль. Это позволит войти в админку.

7. **Запустите сервер:**
   ```bash
   python manage.py runserver
   ```
   Откройте [http://127.0.0.1:8000/](http://127.0.0.1:8000/) в браузере.

## Тестирование

Проект включает комплекс автотестов с высоким покрытием кода:

- **12 автотестов** покрывают ключевую функциональность
- **Валидация данных** - проверка координат, создание объектов
- **API тесты** - корректность эндпоинтов и форматов ответов  
- **Тесты моделей** - создание мест, загрузка изображений
- **Тесты с медиафайлами** - обработка изображений

### Покрытие кода

```
Name             Stmts   Miss  Cover
------------------------------------
core\admin.py       22      3    86%
core\apps.py         4      0   100%
core\models.py      29      0   100%
core\views.py       40      4    90%
------------------------------------
TOTAL               95      7    93%
```

**Запуск тестов:**
```bash
python manage.py test
```

**Проверка покрытия:**
```bash
coverage run manage.py test
coverage report
```

## Использование
- Добавляйте места через админку: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).
- Кликните на метку на карте, чтобы увидеть детали и фото.

## Структура проекта
- `artem_map/`: Основной проект Django.
- `core/`: Приложение с моделями, видами и шаблонами.
- `core/static/`: Статические файлы (CSS, JS).
- `media/`: Загруженные фото.
- `db.sqlite3`: Файл базы данных (SQLite).

## API Documentation

### Эндпоинты

#### `GET /api/places/`
Возвращает GeoJSON со всеми местами для отображения на карте.

**Response:**
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "geometry": {
        "type": "Point", 
        "coordinates": [37.62, 55.793676]
      },
      "properties": {
        "title": "Легенды Москвы",
        "placeId": "1",
        "detailsUrl": "/api/place/1/"
      }
    },
    ...
    }
  ]
}
```

#### `GET /api/place/<id>/`
Возвращает детальную информацию о конкретном месте.

**Response:**
```json
{
  "title": "Легенды Москвы",
  "imgs": [
    "/media/places_images/photo1.jpg",
    "/media/places_images/photo2.jpg",
    "/media/places_images/photo3.jpg"
  ],
  "description_short": "Краткое описание места...",
  "description_long": "<p>Подробное описание с HTML разметкой...</p>"
}
```

## Примечания
- Для продакшена настройте `DEBUG=False` и используйте сервер (например, Gunicorn).
- Рассмотрите переход на PostgreSQL.