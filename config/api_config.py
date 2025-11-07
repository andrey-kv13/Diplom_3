class ApiConfig:
    """Конфигурация URL-адресов для API Stellar Burgers"""
    
    BASE_URL = 'https://stellarburgers.education-services.ru/api'
    
    """Ручки для взаимодействия с пользователем"""
    
    USER_CREATE_URL = f'{BASE_URL}/auth/register'
    # Создание нового пользователя (регистрация в системе)

    
    USER_LOGIN_URL = f'{BASE_URL}/auth/login'
    # Авторизация пользователя в системе

    
    USER_DELETE_URL = f'{BASE_URL}/auth/user'
    # Удаление пользователя из системы


