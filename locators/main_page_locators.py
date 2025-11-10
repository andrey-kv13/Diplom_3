from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы для главной страницы"""
    LOGIN_TO_ACCOUNT_BTN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    PROFILE_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    ORDER_FEED_BUTTON = (By.XPATH, "//a[@href='/feed']")
    CONSTRUCTOR_INGREDIENTS_BUTTON = (By.XPATH, "//span[text()='Булки']")
    INGREDIENTS_MENU_TITLE = (By.XPATH, "//h2[text()='Булки']")