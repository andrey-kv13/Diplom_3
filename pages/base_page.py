from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from seletools.actions import drag_and_drop
from config.config import Config
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import ElementNotInteractableException
class BasePage:
    """Базовый класс с общими методами для работы со страницами"""
    
    def __init__(self, driver):
        self.driver = driver
        self.timeout = Config.TIMEOUT
        self.wait = WebDriverWait(driver, Config.TIMEOUT)
        
    def find_element(self, locator):
        """Поиск элемента с ожиданием его видимости"""       
        try:
            element =self.wait.until(EC.visibility_of_element_located(locator))
            return element
        except TimeoutException:
            print(f"Элемент {locator} не найден за отведенное время")
            return None
    
    def find_elements(self, locator):
        """Поиск всех элементов по локатору"""        
        try:
            elements = self.wait.until(EC.presence_of_all_elements_located(locator))
            return elements
        except TimeoutException:
            print(f"Элементы {locator} не найдены за отведенное время")
            return []
        
    def is_element_visible(self, locator):
        """Проверяет, виден ли элемент на странице."""
        try:
            WebDriverWait(self.driver, 20, poll_frequency=1).until(EC.visibility_of_element_located(locator))
            return  True
        except TimeoutException:
            return False
        
    def is_element_invisible(self, locator):
        """Проверяет, не виден ли элемент на странице."""
        try:
            self.wait.until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def click(self, locator):
        """Клик по элементу с ожиданием кликабельности и прокруткой"""
        
        element = self.find_element(locator)
        # Прокручиваем к элементу
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.click()
        except (ElementNotInteractableException, Exception):
            # Если обычный клик не работает, используем JavaScript клик
            self.driver.execute_script("arguments[0].click();", element)
    
    def send_keys(self, locator, text):
        """Ввод текста в поле"""   
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def get_element_text(self, locator):
        return self.find_element(locator).text
    
    def get_attribute(self, locator, attribute):
        return self.find_element(locator).get_attribute(attribute)
    
    def safe_drag_and_drop(self, source_locator, target_locator, timeout=None):
        element = self.find_element(source_locator)
        target = self.find_element(target_locator)
        drag_and_drop(self.driver, element, target)
    
    def wait_until_url_not_contains(self, url_part):
        """Ожидает, пока в URL страницы не исчезнет указанная часть."""
        def url_changed(driver):
            current_url = driver.current_url
            return url_part not in current_url
        
        self.wait.until(url_changed)