import allure


@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.story("Проверка отображения ленты заказов")
    @allure.title("Проверка наличия заказов в ленте заказов")
    def test_orders_present_in_order_feed(self, main_page, authorization_page, order_feed_page):
        with allure.step("Переход на страницу ленты заказов"):
            main_page.click_order_feed_button()
            current_url = authorization_page.check_page_url('/feed')
        
        with allure.step("Проверка URL страницы"):
            assert '/feed' in current_url, \
                f"Ожидался URL содержащий '/feed', получен: {current_url}"
        
        with allure.step("Проверка заголовка страницы"):
            actual_title = order_feed_page.order_feed_title()
            assert actual_title == "Лента заказов", \
                f"Ожидался заголовок 'Лента заказов', получен: {actual_title}"
        
        with allure.step("Проверка наличия контейнера с заказами"):
            container = order_feed_page.order_feed_container()
            assert container is not None, \
                "Контейнер с заказами не найден на странице"
        
        with allure.step("Проверка наличия списка заказов"):
            order_list = order_feed_page.order_feed_list()
            assert order_list is not None, \
                "Список заказов не найден на странице"
        
        with allure.step("Проверка наличия первого заказа"):
            first_order = order_feed_page.order_feed_first_order()
            assert first_order is not None, \
                "Первый заказ не найден в ленте заказов"

    @allure.story("Работа с модальным окном заказа")
    @allure.title("Открытие модального окна с деталями заказа")
    def test_open_order_feed_modal(self, main_page, order_feed_page):
        with allure.step("Переход на страницу ленты заказов"):
            main_page.click_order_feed_button()
        
        with allure.step("Открытие модального окна с деталями заказа"):
            order_feed_page.click_order_feed_modal()
        
        with allure.step("Проверка видимости модального окна"):
            assert order_feed_page.order_feed_modal_window_is_visible(), \
                "Модальное окно с деталями заказа не отображается на странице"

    @allure.story("Работа с модальным окном заказа")
    @allure.title("Закрытие модального окна с деталями заказа")
    def test_close_order_feed_modal_window(self, main_page, order_feed_page):
        with allure.step("Переход на страницу ленты заказов"):
            main_page.click_order_feed_button()
        
        with allure.step("Открытие модального окна с деталями заказа"):
            order_feed_page.click_order_feed_modal()
        
        with allure.step("Закрытие модального окна"):
            order_feed_page.click_order_feed_modal_close_button()
        
        with allure.step("Проверка закрытия модального окна"):
            assert order_feed_page.order_feed_modal_window_is_invisible(), \
                "Модальное окно с деталями заказа не закрыто или все еще отображается"

    @allure.story("Синхронизация заказов")
    @allure.title("Проверка отображения заказа в ленте заказов и истории заказов")
    def test_order_in_feed_and_history(self, main_page, create_and_delete_user, authorization_page,
                                       create_order_page, personal_account_page, order_feed_page):
        with allure.step("Авторизация пользователя"):
            email, password, _ = create_and_delete_user
            authorization_page.login(main_page, email, password)
        
        with allure.step("Создание заказа"):
            create_order_page.create_order_authorized_user()
        
        with allure.step("Закрытие модального окна успешного заказа"):
            assert create_order_page.order_modal_window_is_invisible(), \
                "Модальное окно с успешным заказом не закрыто"
        
        with allure.step("Переход в историю заказов"):
            main_page.click_profile_button()
            personal_account_page.click_orders_history_button()
            order_number = personal_account_page.get_last_order_number()
        
        with allure.step("Переход на страницу ленты заказов"):
            main_page.click_order_feed_button()
        
        with allure.step(f"Проверка наличия заказа {order_number} в ленте заказов"):
            assert order_feed_page.is_order_in_order_feed(order_number), \
                f"Заказ с номером {order_number} не найден в ленте заказов"

    @allure.story("Счетчики заказов")
    @allure.title("Проверка изменения счетчиков заказов после создания нового заказа")
    def test_order_counters_changed_after_new_order(self, create_and_delete_user, authorization_page, main_page, create_order_page, order_feed_page):
        with allure.step("Авторизация пользователя"):
            email, password, _ = create_and_delete_user
            authorization_page.login(main_page, email, password)
        
        with allure.step("Получение начальных значений счетчиков"):
            main_page.click_order_feed_button()
            today_orders_count = order_feed_page.get_today_orders_count()
            total_orders_count = order_feed_page.get_total_orders_count()
        
        with allure.step("Создание нового заказа"):
            main_page.click_constructor_button()
            create_order_page.create_order_authorized_user()
        
        with allure.step("Закрытие модального окна успешного заказа"):
            assert create_order_page.order_modal_window_is_invisible(), \
                "Модальное окно с успешным заказом не закрыто"
        
        with allure.step("Проверка изменения счетчиков"):
            main_page.click_order_feed_button()
            new_today_count = order_feed_page.get_today_orders_count()
            new_total_count = order_feed_page.get_total_orders_count()
            
            assert new_today_count == today_orders_count + 1, \
                f"Счетчик заказов за сегодня не изменился. Ожидалось: {today_orders_count + 1}, получено: {new_today_count}"
            assert new_total_count == total_orders_count + 1, \
                f"Счетчик заказов за всё время не изменился. Ожидалось: {total_orders_count + 1}, получено: {new_total_count}"

    @allure.story("Статус заказов")
    @allure.title("Проверка отображения заказа в разделе 'В работе'")
    def test_order_in_progress_section(self, create_and_delete_user, authorization_page, main_page, order_feed_page, create_order_page):
        with allure.step("Авторизация пользователя"):
            email, password, _ = create_and_delete_user
            authorization_page.login(main_page, email, password)
        
        with allure.step("Создание заказа"):
            order_number = create_order_page.create_order_authorized_user()
        
        with allure.step("Закрытие модального окна успешного заказа"):
            assert create_order_page.order_modal_window_is_invisible(), \
                "Модальное окно с успешным заказом не закрыто"
        
        with allure.step("Проверка отображения заказа в разделе 'В работе'"):
            main_page.click_order_feed_button()
            at_work_orders = order_feed_page.is_today_order_visible()
            assert order_number == at_work_orders, \
                f"Заказ с номером {order_number} не найден в разделе 'В работе'. Найден заказ: {at_work_orders}"