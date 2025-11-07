from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.order_create_page_locators import OrderCreatePageLocators


class OrderCreatePage(BasePage):
    """Класс для работы со страницей создания заказа"""
    
    def order_title(self):
        element = self.find_element(MainPageLocators.ORDER_TITLE)
        return element.text
    
    def ingredients_menu_title(self):
        element = self.find_element(MainPageLocators.INGREDIENTS_MENU_TITLE)
        return element.text
    
    def click_constructor_ingredients_button(self):
        self.click(MainPageLocators.CONSTRUCTOR_INGREDIENTS_BUTTON)
    
    def open_ingredient_info(self, ingredient_name):
        """
        Открывает информацию об ингредиенте по его названию.
        
        Args:
            ingredient_name: Название ингредиента. Должно соответствовать одному из:
                            - 'Краторная булка N-200i'
                            - 'Соус традиционный галактический'
                            - 'Биокотлета из марсианской Магнолии'
                            - 'Плоды Фалленианского дерева'
                            - 'Сыр с астероидной плесенью'
        """
        # Используем match/case для выбора правильного локатора
        match ingredient_name:
            case 'Краторная булка N-200i':
                self.click(OrderCreatePageLocators.INGREDIENT_KRATORNAYA_BULKA)
            case 'Соус традиционный галактический':
                self.click(OrderCreatePageLocators.INGREDIENT_TRADITIONAL_SAUCE)
            case 'Биокотлета из марсианской Магнолии':
                self.click(OrderCreatePageLocators.INGREDIENT_BIOKOTLETA)
            case 'Плоды Фалленианского дерева':
                self.click(OrderCreatePageLocators.INGREDIENT_FALLENIAN_FRUITS)
            case 'Сыр с астероидной плесенью':
                self.click(OrderCreatePageLocators.INGREDIENT_ASTEROID_CHEESE)
            case _:
                raise ValueError(f"Неизвестный ингредиент: {ingredient_name}")
    
    def get_ingredient_locator(self, ingredient_name):
        """Получает локатор ингредиента для клика"""
        match ingredient_name:
            case 'Краторная булка N-200i':
                return OrderCreatePageLocators.INGREDIENT_KRATORNAYA_BULKA
            case 'Соус традиционный галактический':
                return OrderCreatePageLocators.INGREDIENT_TRADITIONAL_SAUCE
            case 'Биокотлета из марсианской Магнолии':
                return OrderCreatePageLocators.INGREDIENT_BIOKOTLETA
            case 'Плоды Фалленианского дерева':
                return OrderCreatePageLocators.INGREDIENT_FALLENIAN_FRUITS
            case 'Сыр с астероидной плесенью':
                return OrderCreatePageLocators.INGREDIENT_ASTEROID_CHEESE
            case _:
                raise ValueError(f"Неизвестный ингредиент: {ingredient_name}")
            
    def ingredient_modal_description(self):
        return self.find_element(OrderCreatePageLocators.INGREDIENT_MODAL_DESCRIPTION).text
    
    def close_ingredient_modal(self):
        """Закрывает модальное окно с информацией об ингредиенте"""
        self.click(OrderCreatePageLocators.INGREDIENT_MODAL_CLOSE_BUTTON)
        
    def ingredient_modal_window_is_invisible(self):
        element = OrderCreatePageLocators.INGREDIENT_MODAL_WINDOW
        return self.is_element_invisible(element)
    
    def add_ingredient_to_constructor(self, ingredient_name):
        """Добавляет ингредиент в конструктор заказа через drag and drop."""
        # Получаем локатор карточки ингредиента
        ingredient_card_locator = self.get_ingredient_locator(ingredient_name)
        
        # Перетаскиваем карточку ингредиента в конструктор
        self.safe_drag_and_drop(ingredient_card_locator, OrderCreatePageLocators.ORDER_CONSTRUCTOR_BUN_BOTTOM)
    
    def get_price(self):
        return self.get_element_text(OrderCreatePageLocators.PRICE)
    
    def click_order_button(self):
        """Клик по кнопке оформления заказа"""
        self.click(OrderCreatePageLocators.ORDER_BUTTON)
    
    def create_order_authorized_user(self):
        self.add_ingredient_to_constructor('Краторная булка N-200i')
        self.click_order_button()
        self.find_element(OrderCreatePageLocators.ORDER_MODAL_WINDOW_WITHOUT_LOADER)
        order_number = self.get_element_text(OrderCreatePageLocators.ORDER_SUCCESS_NUMBER)
        return f'0{order_number}'
    
    def order_modal_window_is_invisible(self):
        self.click(OrderCreatePageLocators.ORDER_MODAL_CLOSE_BUTTON)
        return self.is_element_invisible(OrderCreatePageLocators.ORDER_MODAL_WINDOW)

