from helpers.api_client import ApiClient
from helpers.common_generator import CommonGenerator

class UserGenerator:
    
    @staticmethod
    def generate_user_data(email=None, password=None, name=None):
        """Генерация данных для создания пользователя"""
        return {
            "name": name or CommonGenerator.generate_random_string(10),
            "email": email or f'{CommonGenerator.generate_random_string(10)}@yandex.ru',
            "password": password or CommonGenerator.generate_random_string(10),
        }
    
    @staticmethod
    def register_new_user():
        """Регистрация нового пользователя в системе"""
        payload = UserGenerator.generate_user_data()
        
        response = ApiClient.post_request_create_user(payload)
        
        if response.status_code == 200:
            return payload
        else:
            return None
    
    @staticmethod
    def get_user_auth_token(payload):
        """Получение токена пользователя"""
        response = ApiClient.post_request_login_user(payload)
        auth_token =  response.json()['accessToken']
        auth_token = auth_token.replace('Bearer ', '', 1)
        headers = {
            "Authorization": f"Bearer {auth_token}"
        }
        return headers

