from config.config import Config
from locators.authorization_page_locators import AuthorizationPageLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page_locators import MainPageLocators



class AuthorizationPage(BasePage):
    """Класс для работы со страницей авторизации и восстановления пароля"""
        
    def click_recover_password_button(self):
        """Клик по кнопке восстановления пароля"""
        self.click(AuthorizationPageLocators.RECOVER_PASSWORD)
    
    def input_email(self, email=None):
        """Ввод email"""
        
        if email is None:
            email = Config.EMAIL
        self.send_keys(AuthorizationPageLocators.EMAIL_INPUT, email)
        return email
    
    def click_recover_btn(self):
        """Клик по кнопке восстановления"""
        self.click(AuthorizationPageLocators.RECOVER_BTN)
        
    def input_password(self, password=None):
        """
        Ввод пароля.
        Автоматически определяет, какое поле использовать по URL страницы.
        """
        password = password or Config.PASSWORD
        
        # Определяем, какое поле использовать по URL
        current_url = self.driver.current_url
        
        match current_url:
            case url if 'forgot-password' in url or 'reset-password' in url:
                # Страница восстановления пароля - используем поле для нового пароля
                self.send_keys(AuthorizationPageLocators.NEW_PASSWORD_INPUT, password)
            case _:
                # Страница авторизации - используем обычное поле пароля
                self.send_keys(AuthorizationPageLocators.PASSWORD_INPUT, password)
        
        return password
        
    def click_show_password_button(self):
        """Клик по кнопке показать/скрыть пароль"""
        self.click(AuthorizationPageLocators.SHOW_PASSWORD_BUTTON)
    
    def is_password_visible(self):
        """Проверяет, виден ли пароль в поле ввода"""
        element = self.find_element(AuthorizationPageLocators.NEW_PASSWORD_INPUT)
        input_type = element.get_attribute("type")
        # Если type равен 'password', пароль скрыт; если 'text' или None - виден
        return input_type != "password"
    
    def click_login_button(self):
        """Клик по кнопке войти"""
        self.click(AuthorizationPageLocators.LOGIN_BTN)
    
    
    def login(self, main_page, email, password):
        """
        Выполняет полный цикл авторизации: ввод email, пароля и клик по кнопке входа.
        Ожидает переход на главную страницу после авторизации.
        """
        main_page.click_login_to_account_button()
        self.input_email(email)
        self.input_password(password)
        self.click_login_button()
        # Ожидаем переход на главную страницу после авторизации (убираем /login из URL)
        self.wait_until_url_not_contains('/login')
        # Ждем появления кнопки "Конструктор" как индикатора загрузки главной страницы
        self.find_element(MainPageLocators.CONSTRUCTOR_BUTTON)
    
    def check_page_url(self, string=None):
        """Проверяет, что находимся на странице восстановления пароля"""
        self.wait.until(EC.url_contains(f"{string}"))
        current_url = self.driver.current_url

        return current_url