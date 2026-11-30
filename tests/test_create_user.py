import allure
import pytest

from data import MESSAGE_REQUIRED_FIELDS, MESSAGE_USER_ALREADY_EXISTS
from helpers import register_user


@allure.feature('Создание пользователя')
class TestCreateUser:

    @allure.title('Можно создать уникального пользователя: код 200 и success: true')
    @allure.description('Регистрируем пользователя с уникальными данными и проверяем '
                        'код ответа, флаг success и наличие токена в теле ответа')
    def test_create_unique_user_returns_200_and_success_true(self, user):
        response = user['register_response']

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'accessToken' in response.json()

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован: 403 и ошибка')
    @allure.description('Повторно отправляем запрос на регистрацию с данными '
                        'существующего пользователя и проверяем код ответа '
                        'и сообщение об ошибке')
    def test_create_existing_user_returns_403_and_error_message(self, user):
        response = register_user(user['data'])

        assert response.status_code == 403
        assert response.json()['message'] == MESSAGE_USER_ALREADY_EXISTS

    @allure.title('При отсутствии обязательного поля «{missing_field}» возвращается 403 и ошибка')
    @allure.description('Отправляем запрос на регистрацию без одного из обязательных '
                        'полей и проверяем код ответа и сообщение об ошибке')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_without_required_field_returns_403_and_error_message(
            self, user_credentials, missing_field):
        user_data = user_credentials.copy()
        del user_data[missing_field]
        response = register_user(user_data)

        assert response.status_code == 403
        assert response.json()['message'] == MESSAGE_REQUIRED_FIELDS
