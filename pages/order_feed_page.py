from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):
    """Класс для работы со страницей ленты заказов"""
    
    def click_order_feed_modal(self):
        self.click(OrderFeedPageLocators.FIRST_ORDER)
    
    def order_feed_modal_window_is_visible(self):
        """Проверяет, видно ли модальное окно с деталями заказа"""
        return self.is_element_visible(OrderFeedPageLocators.ORDER_MODAL_WINDOW)
    
    def click_order_feed_modal_close_button(self):
        """Закрывает модальное окно с деталями заказа"""
        self.click(OrderFeedPageLocators.ORDER_MODAL_CLOSE_BUTTON)
    
    def order_feed_modal_window_is_invisible(self):
        """Проверяет, что модальное окно с деталями заказа закрыто"""
        return self.is_element_invisible(OrderFeedPageLocators.ORDER_MODAL_WINDOW)
        
    def order_feed_title(self):
        return self.get_element_text(OrderFeedPageLocators.ORDER_FEED_TITLE)
    
    def order_feed_container(self):
        return self.find_element(OrderFeedPageLocators.ORDER_FEED_CONTAINER)
    
    def order_feed_list(self):
        return self.find_elements(OrderFeedPageLocators.ORDER_FEED_LIST)
    
    def order_feed_first_order(self):
        return self.find_element(OrderFeedPageLocators.FIRST_ORDER)
    
    def is_order_in_order_feed(self, order_number):
        """Проверяет, есть ли заказ с указанным номером в ленте заказов"""
        order_elements = self.find_elements(OrderFeedPageLocators.ORDER_FEED_LIST)
        for element in order_elements:
            try:
                order_text = element.text
                if f"#{order_number}" in order_text or f"#{str(order_number).zfill(7)}" in order_text:
                    return True
            except Exception:
                continue
        return False
    
    def get_today_orders_count(self):
        return int(self.get_element_text(OrderFeedPageLocators.TODAY_ORDERS_COUNT))
    
    def get_total_orders_count(self):
        return int(self.get_element_text(OrderFeedPageLocators.TOTAL_ORDERS_COUNT))

    def is_today_order_visible(self):
        self.is_element_visible(OrderFeedPageLocators.ORDER_IN_PROGRESS)
        return self.get_element_text(OrderFeedPageLocators.ORDER_IN_PROGRESS)
