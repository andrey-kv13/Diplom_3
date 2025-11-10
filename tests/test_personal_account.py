import allure
@allure.feature("Личный кабинет")
class TestPersonalAccount:
    @allure.story("Навигация")
    @allure.title("Открытие личного кабинета")
    def test_open_personal_account(self, create_and_delete_user, personal_account_page, authorization_page, main_page):
        with allure.step("Авторизация пользователя"):
            email, password, _ = create_and_delete_user
            authorization_page.login(main_page, email, password)
        
        with allure.step("Переход в личный кабинет"):
            personal_account_page.click_profile_button()
        
        with allure.step("Проверка URL страницы личного кабинета"):
            current_url = authorization_page.check_page_url('/profile')
            assert '/profile' in current_url, \
                f"Ожидался URL содержащий '/profile', получен: {current_url}"
    
    @allure.story("История заказов")
    @allure.title("Открытие истории заказов")
    def test_open_orders_history(self, create_and_delete_user, personal_account_page, authorization_page, main_page):
        with allure.step("Авторизация пользователя"):
            email, password, _ = create_and_delete_user
            authorization_page.login(main_page, email, password)
        
        with allure.step("Переход в личный кабинет"):
            personal_account_page.click_profile_button()
        
        with allure.step("Переход в историю заказов"):
            personal_account_page.click_orders_history_button()
        
        with allure.step("Проверка URL страницы истории заказов"):
            current_url = authorization_page.check_page_url('/order-history')
            assert '/order-history' in current_url, \
                f"Ожидался URL содержащий '/order-history', получен: {current_url}"
    
    @allure.story("Выход из аккаунта")
    @allure.title("Выход из личного кабинета")
    def test_logout(self, create_and_delete_user, personal_account_page, authorization_page, main_page):
        with allure.step("Авторизация пользователя"):
            email, password, _ = create_and_delete_user
            authorization_page.login(main_page, email, password)
        
        with allure.step("Переход в личный кабинет"):
            personal_account_page.click_profile_button()
            
        with allure.step("Проверка URL страницы личного кабинета"):
            current_url = authorization_page.check_page_url('/profile')
            assert '/profile' in current_url, \
                f"Ожидался URL содержащий '/profile', получен: {current_url}"
            
        with allure.step("Выход из аккаунта"):
            personal_account_page.click_logout_button()
        
        with allure.step("Проверка перехода на страницу авторизации"):
            current_url = authorization_page.check_page_url('/login')
            assert '/login' in current_url, \
                f"Ожидался URL содержащий '/login' после выхода из аккаунта, получен: {current_url}"