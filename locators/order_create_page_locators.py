from selenium.webdriver.common.by import By


class OrderCreatePageLocators:
    """Локаторы для страницы создания заказа"""
    
    # Конкретные ингредиенты (для клика - изображение)
    INGREDIENT_KRATORNAYA_BULKA = (By.XPATH, ".//*[@alt='Краторная булка N-200i']")
    INGREDIENT_TRADITIONAL_SAUCE = (By.XPATH, "//img[@alt='Соус традиционный галактический']")
    INGREDIENT_BIOKOTLETA = (By.XPATH, "//img[@alt='Биокотлета из марсианской Магнолии']")
    INGREDIENT_FALLENIAN_FRUITS = (By.XPATH, "//img[@alt='Плоды Фалленианского дерева']")
    INGREDIENT_ASTEROID_CHEESE = (By.XPATH, "//img[@alt='Сыр с астероидной плесенью']")
    
    # Модальное окно с деталями ингредиента
    INGREDIENT_MODAL_WINDOW = (By.XPATH, "//section[@class='Modal_modal_opened__3ISw4 Modal_modal__P3_V5']")
    INGREDIENT_MODAL_DESCRIPTION = (By.XPATH, "//p[@class='text text_type_main-medium mb-8']")
    INGREDIENT_MODAL_CLOSE_BUTTON = (By.XPATH, "//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")
    
    # Конструктор заказа (правая часть)
    ORDER_CONSTRUCTOR_BUN_BOTTOM = (By.CLASS_NAME, 'BurgerConstructor_basket__list__l9dp_')
    
    # Кнопка оформления заказа
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ') or contains(text(), 'оформить заказ')]")
    
    # Модальное окно успешного заказа
    ORDER_MODAL_WINDOW = (By.XPATH, "//div[@class='Modal_modal__container__Wo2l_']")
    ORDER_MODAL_WINDOW_WITHOUT_LOADER = (By.XPATH, "//div[@class='Modal_modal__P3_V5']")
    ORDER_SUCCESS_NUMBER = (By.XPATH, "//h2[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']")
    ORDER_MODAL_CLOSE_BUTTON = (By.XPATH, "//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")
    
    #Общая стоимость заказа
    PRICE = (By.XPATH, "//p[@class='text text_type_digits-medium mr-3']")

