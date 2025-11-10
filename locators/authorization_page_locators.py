from selenium.webdriver.common.by import By


class AuthorizationPageLocators:
    """Локаторы для страницы авторизации и восстановления пароля"""
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BTN = (By.XPATH, "//button[text()='Войти']")
    RECOVER_PASSWORD = (By.XPATH, "//a[text()='Восстановить пароль']")
    RECOVER_BTN = (By.XPATH, "//button[text()='Восстановить']")
    NEW_PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    SHOW_PASSWORD_BUTTON = (By.XPATH, ".//div[contains(@class, 'input__icon-action')]")
