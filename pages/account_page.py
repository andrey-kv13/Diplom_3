from pages.base_page import BasePage
from locators.account_page_locators import AccountPageLocators
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC


class AccountPage(BasePage):
    """Класс для работы со страницей личного кабинета"""
    
    def click_profile_button(self):
        """Клик по кнопке 'Личный Кабинет' в меню навигации"""
        self.click(MainPageLocators.PROFILE_BUTTON)
    
    def click_orders_history_button(self):
        self.click(AccountPageLocators.ORDERS_HISTORY_BUTTON)
    
    def click_logout_button(self):
        """Клик по кнопке выхода с ожиданием видимости и кликабельности"""
        # Сначала ждем появления кнопки "История заказов" как индикатора загрузки страницы профиля
        self.wait.until(EC.presence_of_element_located(AccountPageLocators.ORDERS_HISTORY_BUTTON))
        self.click(AccountPageLocators.LOGOUT_BUTTON)
        
    def get_last_order_number(self):
        """Получает номер последнего заказа из истории заказов"""
        order_number_text = self.get_element_text(AccountPageLocators.LAST_ORDER_NUMBER)
        # Убираем символ '#' из начала номера, если он есть
        return order_number_text.lstrip('#')

