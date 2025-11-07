from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    """Локаторы для страницы ленты заказов"""
    
    # Заголовок страницы
    ORDER_FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    
    # Контейнер с заказами
    ORDER_FEED_CONTAINER = (By.XPATH, "//ul[@class='OrderHistory_ingrList__FtHXe']//li")
    
    # Список заказов
    ORDER_FEED_LIST = (By.XPATH, "//ul[@class='OrderFeed_list__OLh59']")
    
    # Первый заказ в ленте
    FIRST_ORDER = (By.XPATH, "//ul[contains(@class, 'OrderHistory')]//li[1]")
    
    # Модальное окно с деталями заказа
    ORDER_MODAL_WINDOW = (By.XPATH, "//div[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']")
    ORDER_MODAL_CLOSE_BUTTON = (By.XPATH, "//div[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']/following-sibling::button")
    
    # Счётчики статистики
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    
    # Раздел "В работе"
    ORDER_IN_PROGRESS = (By.XPATH, ".//ul[contains(@class, 'orderListReady')]/li[contains(@class, 'default mb-2')]")
