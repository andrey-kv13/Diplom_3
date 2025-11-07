# Автотесты для Stellar Burgers

Проект автоматизированного тестирования веб-приложения Stellar Burgers с использованием Selenium WebDriver, pytest и Allure.

## Описание

Проект содержит автоматизированные тесты для проверки функциональности веб-приложения Stellar Burgers:
- Восстановление пароля
- Личный кабинет
- Создание заказов
- Лента заказов

## Технологии

- **Python 3.10+**
- **Selenium WebDriver** - для автоматизации браузера
- **pytest** - фреймворк для тестирования
- **Allure** - для генерации отчетов
- **Page Object Model** - паттерн для организации кода
- **API** - для создания и удаления тестовых пользователей

## Структура проекта

```
.
├── config/              # Конфигурационные файлы
│   ├── config.py       # Настройки проекта
│   └── api_config.py   # Настройки API
├── helpers/            # Вспомогательные модули
│   ├── api_client.py   # Клиент для работы с API
│   ├── user_generator.py  # Генератор тестовых пользователей
│   └── common_generator.py # Общие генераторы
├── locators/           # Локаторы элементов страниц
│   ├── account_page_locators.py
│   ├── authorization_page_locators.py
│   ├── main_page_locators.py
│   ├── order_create_page_locators.py
│   └── order_feed_page_locators.py
├── pages/              # Page Object классы
│   ├── base_page.py    # Базовый класс для страниц
│   ├── account_page.py
│   ├── authorization_page.py
│   ├── main_page.py
│   ├── order_create_page.py
│   └── order_feed_page.py
├── tests/              # Тесты
│   ├── test_create_order.py
│   ├── test_order_feed.py
│   ├── test_password_reset.py
│   └── test_personal_account.py
├── conftest.py        # Фикстуры pytest
├── pytest.ini         # Конфигурация pytest
└── requirements.txt   # Зависимости проекта
```

## Установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd Diplom_3_copy
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
```

3. Активируйте виртуальное окружение:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Установите зависимости:
```bash
pip install -r requirements.txt
```

5. Установите Allure:
   - Скачайте Allure с [официального сайта](https://github.com/allure-framework/allure2/releases)
   - Добавьте в PATH или используйте через npm: `npm install -g allure-commandline`

6. Убедитесь, что установлены драйверы для браузеров:
   - **Chrome**: [ChromeDriver](https://chromedriver.chromium.org/)
   - **Firefox**: [GeckoDriver](https://github.com/mozilla/geckodriver/releases)

## Запуск тестов

### Запуск всех тестов

```bash
pytest
```

### Запуск тестов с генерацией Allure отчета

```bash
# Генерация результатов
pytest --alluredir=allure-results

# Генерация HTML отчета
allure generate allure-results -o allure-report --clean

# Открытие отчета через локальный сервер (рекомендуется)
allure serve allure-results
```

### Запуск конкретного теста

```bash
pytest tests/test_personal_account.py::TestPersonalAccount::test_logout
```

### Запуск тестов для конкретного браузера

Тесты автоматически запускаются в обоих браузерах (Firefox и Chrome) поочередно. Каждый тест выполняется дважды - один раз в Firefox, второй раз в Chrome.

## Кроссбраузерное тестирование

Проект поддерживает автоматический запуск тестов в двух браузерах:
- **Firefox** (по умолчанию)
- **Chrome**

Тесты автоматически параметризуются и выполняются в обоих браузерах последовательно.

## Allure отчеты

После запуска тестов с флагом `--alluredir=allure-results` можно сгенерировать HTML отчет:

```bash
# Генерация статического отчета
allure generate allure-results -o allure-report --clean

# Открытие отчета через локальный сервер (правильный способ)
allure serve allure-results
```

**Важно**: Отчеты Allure нужно открывать через `allure serve`, а не напрямую файл `index.html`, так как браузер блокирует загрузку JSON файлов при открытии через `file://` протокол.

## Покрытие тестами

### Восстановление пароля
- ✅ Переход на страницу восстановления пароля
- ✅ Ввод email и отправка формы
- ✅ Работа кнопки показать/скрыть пароль

### Личный кабинет
- ✅ Переход в личный кабинет
- ✅ Переход в историю заказов
- ✅ Выход из аккаунта

### Основной функционал
- ✅ Переход в конструктор
- ✅ Переход в ленту заказов
- ✅ Открытие модального окна с деталями ингредиента
- ✅ Закрытие модального окна
- ✅ Добавление ингредиента в заказ
- ✅ Создание заказа авторизованным пользователем

### Лента заказов
- ✅ Открытие модального окна с деталями заказа
- ✅ Отображение заказов пользователя в ленте
- ✅ Изменение счетчиков заказов
- ✅ Отображение заказа в разделе "В работе"

## Особенности реализации

- **Page Object Model** - все элементы страниц описаны в отдельных классах
- **Явные ожидания** - используются только явные ожидания (WebDriverWait), неявные ожидания отключены
- **Независимость тестов** - каждый тест создает своего пользователя через API и удаляет его после выполнения
- **Кроссбраузерность** - автоматический запуск в Firefox и Chrome
- **Allure интеграция** - подробные отчеты с шагами тестов

## Требования

- Python 3.10+
- Chrome и Firefox браузеры
- ChromeDriver и GeckoDriver
- Allure Framework

## Автор

Проект выполнен в рамках дипломной работы по автоматизации тестирования.

#   D i p l o m _ 3  
 