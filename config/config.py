import random as r
class Config:
    """Конфигурация для тестов самокатов"""
    BASE_URL = "https://stellarburgers.education-services.ru/"
    DZEN_PAGE_URL = "dzen.ru"
    BROWSER = "firefox"
    TIMEOUT = 10
    EMAIL = email = f"test{r.randint(1000, 9999)}@yandex.ru"
    PASSWORD = password = f"Test{r.randint(1000, 9999)}"
