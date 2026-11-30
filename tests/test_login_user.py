import allure

from data import MESSAGE_INCORRECT_CREDENTIALS
from helpers import login_user


@allure.feature('Логин пользователя')
class TestLoginUser:

    @allure.title('Логин под существующим пользователем: код 200 и токены в ответе')
    @allure.description('Авторизуемся с корректными email и паролем зарегистрированного '
                        'пользователя и проверяем код ответа, флаг success и токен')
    def test_login_with_valid_credentials_returns_200_and_tokens(self, user):
        credentials = user['data']
        response = login_user(credentials['email'], credentials['password'])

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'accessToken' in response.json()

    @allure.title('Логин с неверным паролем возвращает 401 и текст ошибки')
    @allure.description('Авторизуемся с корректным email и неверным паролем '
                        'и проверяем код ответа и сообщение об ошибке')
    def test_login_with_wrong_password_returns_401_and_error_message(self, user):
        credentials = user['data']
        response = login_user(credentials['email'], 'wrong_password')

        assert response.status_code == 401
        assert response.json()['message'] == MESSAGE_INCORRECT_CREDENTIALS

    @allure.title('Логин с неверным email возвращает 401 и текст ошибки')
    @allure.description('Авторизуемся с email, которого нет в системе, и проверяем '
                        'код ответа и сообщение об ошибке')
    def test_login_with_nonexistent_email_returns_401_and_error_message(self):
        response = login_user('nonexistent_user@example.com', 'some_password')

        assert response.status_code == 401
        assert response.json()['message'] == MESSAGE_INCORRECT_CREDENTIALS
