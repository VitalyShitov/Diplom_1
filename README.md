# Stellar Burgers: юнит-тесты

## Задание 1: Юнит-тесты

### Автотесты для проверки программы, которая помогает заказать бургер в Stellar Burgers

### Реализованные сценарии

Созданы юнит-тесты, покрывающие классы `Bun`, `Burger`, `Ingredient`, `Database`

Процент покрытия 100% (отчет: `htmlcov/index.html`)

### Структура проекта

- `praktikum` - пакет, содержащий код программы
- `tests` - пакет, содержащий тесты, разделенные по классам. Например, `bun_test.py`, `burger_test.py` и т.д.
- `pytest.ini` - настройки запуска тестов (пути к тестам и PYTHONPATH)
- `.coveragerc` - настройки отчета о покрытии (исключение блока `__main__`)
- `requirements.txt` - зависимости проекта (pytest, pytest-cov, allure-pytest и др.)

### Запуск автотестов

**Установка зависимостей**

> `$ pip install -r requirements.txt`

**Запуск автотестов с отчетом в консоли**

> `$ pytest --cov=praktikum --cov-report=term-missing`

**Запуск автотестов и создание HTML-отчета о покрытии**

> `$ pytest --cov=praktikum --cov-report=html`

Отчет появится в папке `htmlcov` — открыть файл `index.html` в браузере.