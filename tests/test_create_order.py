import allure

from data import MESSAGE_INVALID_INGREDIENT_IDS, MESSAGE_NO_INGREDIENTS
from helpers import create_order, get_ingredient_ids


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией: код 200 и номер заказа')
    @allure.description('Создаём заказ с ингредиентами и токеном авторизации '
                        'и проверяем код ответа, флаг success и номер заказа')
    def test_create_order_with_auth_returns_200_and_order_number(self, user):
        response = create_order(get_ingredient_ids(), token=user['token'])

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'number' in response.json()['order']

    @allure.title('Создание заказа без авторизации: код 200 и номер заказа')
    @allure.description('Создаём заказ с ингредиентами без токена авторизации '
                        'и проверяем код ответа, флаг success и номер заказа')
    def test_create_order_without_auth_returns_200_and_order_number(self):
        response = create_order(get_ingredient_ids(), token=None)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'number' in response.json()['order']

    @allure.title('Создание заказа без ингредиентов возвращает 400 и текст ошибки')
    @allure.description('Отправляем запрос на создание заказа с пустым списком '
                        'ингредиентов и проверяем код ответа и сообщение об ошибке')
    def test_create_order_without_ingredients_returns_400_and_error_message(self):
        response = create_order([])

        assert response.status_code == 400
        assert response.json()['message'] == MESSAGE_NO_INGREDIENTS

    @allure.title('Создание заказа с неверным хешем ингредиентов возвращает 500')
    @allure.description('По документации: при передаче невалидного хеша ингредиента '
                        'возвращается 500 Internal Server Error. Проверено вручную: '
                        'строка не в формате ObjectId вызывает 500, а несуществующий '
                        'хеш в формате ObjectId — 400')
    def test_create_order_with_invalid_ingredient_hash_returns_500(self):
        response = create_order(['invalid_ingredient_hash'])

        assert response.status_code == 500
        assert 'Internal Server Error' in response.text

    @allure.title('Создание заказа с несуществующим хешем в формате ObjectId: 400 и ошибка')
    @allure.description('Проверено вручную: если хеш соответствует формату ObjectId, '
                        'но ингредиента с таким id нет, сервис возвращает 400 '
                        'и сообщение об ошибке')
    def test_create_order_with_nonexistent_ingredient_id_returns_400_and_error_message(self):
        response = create_order(['aaaaaaaaaaaaaaaaaaaaaaaa'])

        assert response.status_code == 400
        assert response.json()['message'] == MESSAGE_INVALID_INGREDIENT_IDS
