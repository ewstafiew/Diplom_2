import allure
import pytest

from helpers import delete_user, generate_user_data, login_user, register_user


@pytest.fixture
def user_credentials():
    """Генерирует уникальные данные пользователя.
    После теста удаляет пользователя, если он был создан."""
    credentials = generate_user_data()
    yield credentials

    with allure.step('Удаляем тестового пользователя после теста'):
        response = login_user(credentials['email'], credentials['password'])
        if response.status_code == 200:
            delete_user(response.json()['accessToken'])


@pytest.fixture
def user(user_credentials):
    """Регистрирует пользователя перед тестом, после теста удаляет его.
    Возвращает словарь с данными пользователя, токеном и ответом на регистрацию."""
    register_response = register_user(user_credentials)
    yield {
        'data': user_credentials,
        'token': register_response.json().get('accessToken'),
        'register_response': register_response,
    }
