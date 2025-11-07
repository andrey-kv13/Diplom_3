import pytest
import allure


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.story("Конструктор бургера")
    @allure.title("Открытие конструктора бургера")
    def test_open_constructor(self, main_page, create_order_page):
        with allure.step("Переход в конструктор"):
            main_page.click_constructor_button()
        
        with allure.step("Проверка заголовка страницы конструктора"):
            actual_title = create_order_page.order_title()
            assert actual_title == "Соберите бургер", \
                f"Ожидался заголовок 'Соберите бургер', получен: {actual_title}"

    @allure.story("Меню ингредиентов")
    @allure.title("Открытие меню ингредиентов")
    def test_open_ingredients_menu(self, create_order_page):
        with allure.step("Открытие меню ингредиентов"):
            create_order_page.click_constructor_ingredients_button()
        
        with allure.step("Проверка заголовка меню ингредиентов"):
            actual_title = create_order_page.ingredients_menu_title()
            assert actual_title == "Булки", \
                f"Ожидался заголовок 'Булки', получен: {actual_title}"
     
    @allure.story("Информация об ингредиентах")
    @pytest.mark.parametrize("ingredient_name", [
         "Краторная булка N-200i", 
         "Соус традиционный галактический", 
         "Биокотлета из марсианской Магнолии", 
         "Плоды Фалленианского дерева", 
         "Сыр с астероидной плесенью"], ids = ["Open ingredient info: bun", 
               "Open ingredient info: sauce", 
               "Open ingredient info: cutlet", 
               "Open ingredient info: filling 1", 
               "Open ingredient info: filling 2"])
    @allure.title("Открытие информации об ингредиенте: {ingredient_name}")
    def test_open_ingredient_info(self, create_order_page, ingredient_name):
        with allure.step(f"Открытие информации об ингредиенте '{ingredient_name}'"):
            create_order_page.open_ingredient_info(ingredient_name)
        
        with allure.step("Проверка отображения модального окна с информацией"):
            actual_description = create_order_page.ingredient_modal_description()
            assert actual_description == ingredient_name, \
                f"Ожидалось название ингредиента '{ingredient_name}', получено: {actual_description}"

    @allure.story("Информация об ингредиентах")
    @pytest.mark.parametrize("ingredient_name", [
         "Краторная булка N-200i", 
         "Соус традиционный галактический", 
         "Биокотлета из марсианской Магнолии", 
         "Плоды Фалленианского дерева", 
         "Сыр с астероидной плесенью"], 
        ids = ["Close ingredient info: bun", 
               "Close ingredient info: sauce", 
               "Close ingredient info: cutlet", 
               "Close ingredient info: filling 1", 
               "Close ingredient info: filling 2"])
    @allure.title("Закрытие модального окна с информацией об ингредиенте: {ingredient_name}")
    def test_close_ingredient_modal(self, create_order_page, ingredient_name):
        with allure.step(f"Открытие информации об ингредиенте '{ingredient_name}'"):
            create_order_page.open_ingredient_info(ingredient_name)
        
        with allure.step("Закрытие модального окна"):
            create_order_page.close_ingredient_modal()
        
        with allure.step("Проверка закрытия модального окна"):
            assert create_order_page.ingredient_modal_window_is_invisible(), \
                "Модальное окно с информацией об ингредиенте не закрыто или все еще отображается"

    @allure.story("Добавление ингредиентов в конструктор")
    @pytest.mark.parametrize("ingredient_name", [
         "Краторная булка N-200i", 
         "Соус традиционный галактический", 
         "Биокотлета из марсианской Магнолии", 
         "Плоды Фалленианского дерева", 
         "Сыр с астероидной плесенью"],  
        ids = ["Add ingredient to constructor: bun", 
               "Add ingredient to constructor: sauce", 
               "Add ingredient to constructor: cutlet", 
               "Add ingredient to constructor: filling 1", 
               "Add ingredient to constructor: filling 2"])
    @allure.title("Добавление ингредиента в конструктор: {ingredient_name}")
    def test_add_ingredient_to_order(self, create_and_delete_user, authorization_page, create_order_page,
                                     main_page, ingredient_name):
        with allure.step("Авторизация пользователя"):
            email, password, _ = create_and_delete_user
            authorization_page.login(main_page, email, password)
        
        with allure.step("Получение начальной стоимости заказа"):
            start_price = create_order_page.get_price()
        
        with allure.step(f"Добавление ингредиента '{ingredient_name}' в конструктор"):
            create_order_page.add_ingredient_to_constructor(ingredient_name)
        
        with allure.step("Проверка изменения стоимости заказа"):
            end_price = create_order_page.get_price()
            assert start_price != end_price, \
                f"Стоимость заказа не изменилась после добавления ингредиента. Начальная стоимость: {start_price}, конечная: {end_price}"

    @allure.story("Оформление заказа")
    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_authorized_user(self, create_and_delete_user, authorization_page, create_order_page,
                                         main_page):
        with allure.step("Авторизация пользователя"):
            email, password, _ = create_and_delete_user
            authorization_page.login(main_page, email, password)
        
        with allure.step("Создание заказа"):
            order_number = create_order_page.create_order_authorized_user()
        
        with allure.step("Проверка получения номера заказа"):
            assert order_number is not None, \
                "Номер успешного заказа не был получен после создания заказа"
        
        with allure.step("Закрытие модального окна успешного заказа"):
            assert create_order_page.order_modal_window_is_invisible(), \
                "Модальное окно с успешным заказом не закрыто или все еще отображается"
