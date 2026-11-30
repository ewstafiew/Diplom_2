import allure
import pytest

from data import MESSAGE_NOT_AUTHORISED
from helpers import (delete_user, generate_random_string, login_user,
                     update_user)


@allure.feature('Изменение данных пользователя')
class TestUpdateUser:

    @allure.title('С авторизацией можно изменить поле «{field}»: код 200 и новые данные')
    @allure.description('Изменяем поле пользователя с токеном авторизации и проверяем '
                        'код ответа и обновлённое значение поля в теле ответа')
    @pytest.mark.parametrize('field', ['name', 'email'])
    def test_update_user_with_auth_returns_200_and_updated_data(self, user, field):
        new_value = f'{generate_random_string(10)}@example.com' if field == 'email' \
            else generate_random_string(10)

        response = update_user({field: new_value}, token=user['token'])

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user'][field] == new_value

        # email изменился, поэтому удаляем пользователя в самом тесте:
        # логинимся с новым email и старым паролем
        if field == 'email':
            login_response = login_user(new_value, user['data']['password'])
            delete_user(login_response.json()['accessToken'])

    @allure.title('С авторизацией можно изменить пароль: логин с новым паролем успешен')
    @allure.description('Изменяем пароль с токеном авторизации и проверяем, '
                        'что авторизация с новым паролем проходит успешно')
    def test_update_password_with_auth_allows_login_with_new_password(self, user):
        new_password = generate_random_string(10)
        response = update_user({'password': new_password}, token=user['token'])

        assert response.status_code == 200
        assert response.json()['success'] is True

        credentials = user['data']
        login_response = login_user(credentials['email'], new_password)
        assert login_response.status_code == 200

        # пароль изменился, поэтому удаляем пользователя в самом тесте:
        # логинимся со старым email и новым паролем
        delete_user(login_response.json()['accessToken'])

    @allure.title('Без авторизации изменение поля «{field}» возвращает 401 и ошибку')
    @allure.description('Отправляем запрос на изменение данных без токена авторизации '
                        'и проверяем код ответа и сообщение об ошибке')
    @pytest.mark.parametrize('field', ['name', 'email'])
    def test_update_user_without_auth_returns_401_and_error_message(self, user, field):
        response = update_user({field: 'new_value'}, token=None)

        assert response.status_code == 401
        assert response.json()['message'] == MESSAGE_NOT_AUTHORISED
