from selenium.webdriver.common.by import By


class AccountPageLocators:
    """Локаторы для страницы личного кабинета"""
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    ORDERS_HISTORY_BUTTON = (By.XPATH, "//a[text()='История заказов']")
    LAST_ORDER_NUMBER = (By.XPATH, "//ul[@class='OrderHistory_profileList__374GU OrderHistory_list__KcLDB']/li[last()]//*/p")