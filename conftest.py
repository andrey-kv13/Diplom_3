import sys
import os
import pytest
from config.config import Config
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from helpers.api_client import ApiClient
from helpers.user_generator import UserGenerator

def pytest_configure():
    """Настройка путей перед выполнением тестов"""
    
    # Получаем абсолютный путь к корневой директории проекта
    project_root = os.path.dirname(os.path.abspath(__file__))
    
    # Добавляем корневую директорию в sys.path
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    
    print(f"Project root added to path: {project_root}")
    
@pytest.fixture
def create_and_delete_user():
    """
    Фикстура для создания пользователя перед тестом и удаления после теста.
    
    Returns:
        tuple: (payload, headers) - данные пользователя и заголовки авторизации
    """
    # Создаём пользователя
    payload = UserGenerator.register_new_user()
    email = payload['email']
    password = payload['password']
    
    # Авторизуемся
    ApiClient.post_request_login_user(payload)
    
    # Получаем заголовки с токеном
    headers = UserGenerator.get_user_auth_token(payload)
    
    # Передаём данные тесту
    yield email, password, headers
    
    # Очистка после теста - удаляем пользователя
    ApiClient.post_request_delete_user(headers)
    
@pytest.fixture(scope="function")
def base_page(driver):
    """Фикстура для базовых методов страниц"""
    from pages.base_page import BasePage
    return BasePage(driver)

@pytest.fixture(scope="function")
def main_page(driver):
    """Фикстура для методов главной страницы"""
    from pages.main_page import MainPage
    return MainPage(driver)

@pytest.fixture(scope="function")
def authorization_page(driver):
    """Фикстура для методов страницы восстановления пароля"""
    from pages.authorization_page import AuthorizationPage
    return AuthorizationPage(driver)

@pytest.fixture(scope="function")
def create_order_page(driver):
    """Фикстура для методов страницы создания заказа"""
    from pages.order_create_page import OrderCreatePage
    return OrderCreatePage(driver)

@pytest.fixture(scope="function")
def personal_account_page(driver):
    """Фикстура для методов страницы личного кабинета"""
    from pages.account_page import AccountPage
    return AccountPage(driver)

@pytest.fixture(scope="function")
def order_feed_page(driver):
    """Фикстура для методов страницы ленты заказов"""
    from pages.order_feed_page import OrderFeedPage
    return OrderFeedPage(driver)
    
# Глобальный кэш для предотвращения создания нескольких драйверов одновременно
_active_drivers = {}

def pytest_generate_tests(metafunc):
    """Автоматически параметризует все тесты для запуска в Firefox и Chrome"""
    if "browser" in metafunc.fixturenames:
        metafunc.parametrize("browser", ["firefox", "chrome"], indirect=True)

@pytest.fixture(scope="function")
def browser(request):
    """Фикстура для параметра браузера"""
    return request.param

@pytest.fixture(scope="function")
def driver(request, browser):
    """
    Фикстура для инициализации WebDriver.
    Запускает тесты поочередно в Firefox и Chrome.
    Защита от повторного создания драйвера при двойном запуске тестов (VS Code плагин).
    """
    import threading
    
    # Получаем идентификатор текущего потока и теста
    thread_id = threading.current_thread().ident
    test_id = f"{thread_id}_{request.node.nodeid}_{browser}"
    
    # Проверяем, не создан ли уже драйвер для этого теста в этом потоке
    if test_id in _active_drivers:
        existing_driver = _active_drivers[test_id]
        # Проверяем, что драйвер еще активен
        try:
            _ = existing_driver.current_url
            # Драйвер активен, возвращаем его
            return existing_driver
        except Exception:
            # Драйвер не активен, удаляем из кэша
            del _active_drivers[test_id]
    
    browser_name = browser.lower()

    if browser_name == "firefox":
        options = FirefoxOptions()
        options.add_argument("-private")  # приватное окно
        driver = webdriver.Firefox(options=options)
    elif browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--incognito")
        driver = webdriver.Chrome(options=options)
    else:
        raise RuntimeError(f"Неизвестный браузер: {browser_name}")
    
    # Сохраняем драйвер в кэш
    _active_drivers[test_id] = driver
    
    driver.implicitly_wait(0)  # ЯВНО отключаем неявные ожидания - они запрещены!
    driver.maximize_window()
    driver.get(Config.BASE_URL)
    
    yield driver
    
    # Удаляем из кэша и закрываем драйвер
    if test_id in _active_drivers:
        del _active_drivers[test_id]
    driver.quit()