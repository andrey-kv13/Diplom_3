import allure


@allure.feature("Восстановление пароля")
class TestPasswordReset:
    @allure.story("Навигация")
    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_password_recovery_page(self, authorization_page, main_page):
        with allure.step("Переход на страницу авторизации"):
            main_page.click_login_to_account_button()
        
        with allure.step("Переход на страницу восстановления пароля"):
            authorization_page.click_recover_password_button()
        
        with allure.step("Проверка URL страницы восстановления пароля"):
            current_url = authorization_page.check_page_url('/forgot-password')
            assert '/forgot-password' in current_url, \
                f"Ожидался URL содержащий '/forgot-password', получен: {current_url}"

    @allure.story("Восстановление пароля")
    @allure.title("Ввод email и отправка формы восстановления пароля")
    def test_enter_email_and_click_recover(self, authorization_page, main_page):
        with allure.step("Переход на страницу авторизации"):
            main_page.click_login_to_account_button()
        
        with allure.step("Переход на страницу восстановления пароля"):
            authorization_page.click_recover_password_button()
        
        with allure.step("Ввод email"):
            email = authorization_page.input_email()
        
        with allure.step("Отправка формы восстановления пароля"):
            authorization_page.click_recover_btn()
        
        with allure.step("Проверка ввода email"):
            assert email is not None and len(email) > 0, \
                f"Email не был введен или пуст. Получено: {email}"

    @allure.story("Отображение пароля")
    @allure.title("Проверка работы кнопки показать/скрыть пароль")
    def test_show_password_button_makes_field_active(self, authorization_page, main_page):
        with allure.step("Переход на страницу авторизации"):
            main_page.click_login_to_account_button()
        
        with allure.step("Переход на страницу восстановления пароля"):
            authorization_page.click_recover_password_button()
        
        with allure.step("Заполнение формы восстановления пароля"):
            authorization_page.input_email()
            authorization_page.click_recover_btn()
            authorization_page.input_password()
        
        with allure.step("Проверка, что пароль скрыт до клика на кнопку"):
            password_hidden_before = not authorization_page.is_password_visible()
            assert password_hidden_before, \
                "Пароль должен быть скрыт до клика на кнопку показать пароль"
        
        with allure.step("Клик по кнопке показать пароль"):
            authorization_page.click_show_password_button()
        
        with allure.step("Проверка, что пароль стал видимым"):
            assert authorization_page.is_password_visible(), \
                "Пароль должен быть видимым после клика на кнопку показать пароль"