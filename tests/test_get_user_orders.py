import allure

from data import MESSAGE_NOT_AUTHORISED
from helpers import create_order, get_ingredient_ids, get_user_orders


@allure.feature('Получение заказов конкретного пользователя')
class TestGetUserOrders:

    @allure.title('Авторизованный пользователь получает список своих заказов: код 200')
    @allure.description('Создаём заказ с авторизацией, запрашиваем заказы пользователя '
                        'и проверяем код ответа, флаг success и наличие заказа в списке')
    def test_get_orders_with_auth_returns_200_and_orders_list(self, user):
        create_order(get_ingredient_ids(), token=user['token'])

        response = get_user_orders(token=user['token'])

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert len(response.json()['orders']) == 1

    @allure.title('Неавторизованный пользователь получает 401 и текст ошибки')
    @allure.description('Запрашиваем заказы без токена авторизации и проверяем '
                        'код ответа и сообщение об ошибке')
    def test_get_orders_without_auth_returns_401_and_error_message(self):
        response = get_user_orders(token=None)

        assert response.status_code == 401
        assert response.json()['message'] == MESSAGE_NOT_AUTHORISED
