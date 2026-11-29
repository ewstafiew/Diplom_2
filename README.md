# Diplom_2

Задание 2 итогового проекта: автотесты API учебного сервиса Stellar Burgers.

## Технологии

- Python 3
- requests — HTTP-запросы к API
- pytest — фреймворк для тестов (параметризация)
- Allure — отчёт о тестировании

## Структура проекта

- `tests/` — тесты, по одному классу на эндпоинт:
  - `test_create_user.py` — регистрация пользователя;
  - `test_login_user.py` — логин пользователя;
  - `test_update_user.py` — изменение данных пользователя;
  - `test_create_order.py` — создание заказа;
  - `test_get_user_orders.py` — получение заказов пользователя;
- `helpers.py` — генерация тестовых данных и обёртки над запросами;
- `data.py` — URL эндпоинтов и тексты сообщений об ошибках;
- `conftest.py` — фикстуры: создание и удаление тестовых пользователей;
- `allure_results/` — результаты прогона для Allure-отчёта.

## Запуск тестов

```bash
pip install -r requirements.txt
pytest tests --alluredir=allure_results
```

## Просмотр Allure-отчёта

```bash
allure serve allure_results
```
