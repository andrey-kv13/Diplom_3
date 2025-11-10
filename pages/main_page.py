from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    """Класс для работы с главной страницей"""
    
    def click_login_to_account_button(self):   
        """Клик по кнопке войти в аккаунт"""
        self.click(MainPageLocators.LOGIN_TO_ACCOUNT_BTN)
        
    def click_profile_button(self):
        self.click(MainPageLocators.PROFILE_BUTTON)
    
    def click_constructor_button(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)
    
    def click_order_feed_button(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)
    
    def click_constructor_ingredients_button(self):
        self.click(MainPageLocators.CONSTRUCTOR_INGREDIENTS_BUTTON)