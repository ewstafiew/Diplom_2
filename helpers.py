import random
import string

import allure
import requests

from data import (INGREDIENTS_URL, LOGIN_USER_URL, ORDERS_URL,
                  REGISTER_USER_URL, USER_URL)

REQUEST_TIMEOUT = 60


@allure.step('Генерируем случайную строку из {length} букв нижнего регистра')
def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


@allure.step('Генерируем данные нового пользователя')
def generate_user_data():
    return {
        'email': f'{generate_random_string(10)}@example.com',
        'password': generate_random_string(10),
        'name': generate_random_string(10),
    }


@allure.step('Отправляем запрос на регистрацию пользователя')
def register_user(user_data):
    return requests.post(REGISTER_USER_URL, json=user_data, timeout=REQUEST_TIMEOUT)


@allure.step('Отправляем запрос на авторизацию пользователя')
def login_user(email, password):
    return requests.post(
        LOGIN_USER_URL, json={'email': email, 'password': password},
        timeout=REQUEST_TIMEOUT)


@allure.step('Отправляем запрос на изменение данных пользователя')
def update_user(user_data, token=None):
    headers = {'Authorization': token} if token else {}
    return requests.patch(USER_URL, json=user_data, headers=headers, timeout=REQUEST_TIMEOUT)


@allure.step('Удаляем пользователя')
def delete_user(token):
    return requests.delete(USER_URL, headers={'Authorization': token}, timeout=REQUEST_TIMEOUT)


@allure.step('Получаем id двух ингредиентов из списка доступных')
def get_ingredient_ids():
    response = requests.get(INGREDIENTS_URL, timeout=REQUEST_TIMEOUT)
    ingredients = response.json()['data']
    return [ingredients[0]['_id'], ingredients[1]['_id']]


@allure.step('Отправляем запрос на создание заказа')
def create_order(ingredients, token=None):
    headers = {'Authorization': token} if token else {}
    return requests.post(
        ORDERS_URL, json={'ingredients': ingredients}, headers=headers,
        timeout=REQUEST_TIMEOUT)


@allure.step('Отправляем запрос на получение заказов пользователя')
def get_user_orders(token=None):
    headers = {'Authorization': token} if token else {}
    return requests.get(ORDERS_URL, headers=headers, timeout=REQUEST_TIMEOUT)
