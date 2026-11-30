# URL API учебного сервиса Stellar Burgers
BASE_URL = 'https://stellarburgers.education-services.ru/api'
REGISTER_USER_URL = f'{BASE_URL}/auth/register'
LOGIN_USER_URL = f'{BASE_URL}/auth/login'
USER_URL = f'{BASE_URL}/auth/user'
ORDERS_URL = f'{BASE_URL}/orders'
INGREDIENTS_URL = f'{BASE_URL}/ingredients'

# Ожидаемые тексты сообщений об ошибках
MESSAGE_USER_ALREADY_EXISTS = 'User already exists'
MESSAGE_REQUIRED_FIELDS = 'Email, password and name are required fields'
MESSAGE_INCORRECT_CREDENTIALS = 'email or password are incorrect'
MESSAGE_NOT_AUTHORISED = 'You should be authorised'
MESSAGE_NO_INGREDIENTS = 'Ingredient ids must be provided'
MESSAGE_INVALID_INGREDIENT_IDS = 'One or more ids provided are incorrect'
