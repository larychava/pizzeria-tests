import pytest
import requests
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.base_page import BasePage
from pages.auth_page import AuthPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from seleniumwire import webdriver
from selenium.webdriver.chrome.options import Options
from utils.logger import setup_logger
import allure
from allure_commons.types import AttachmentType


def is_host_available():
    try:
        response = requests.get("https://pizzeria.skillbox.cc/", timeout=5, verify=False)
        return response.status_code < 500
    except requests.exceptions.RequestException:
        return False


def response_interceptor(request, response):
    if "wc-ajax=apply_coupon" in request.url:
        response.status_code = 500
        response.headers['Content-Type'] = 'application/json'
        response.body = b'{"error": "Server error"}'


@pytest.fixture
def browser():
    if not is_host_available():
        pytest.xfail("Host https://pizzeria.skillbox.cc/ is unavailable")
        return  # останавливаем фикстуру

    service = Service(ChromeDriverManager().install())

    chrome_options = Options()
    chrome_options.add_argument("--ignore-certificate-errors")
    chrome_options.add_argument("--allow-insecure-localhost")
    chrome_options.add_argument("--allow-running-insecure-content")

    seleniumwire_options = {
        'verify_ssl': False,
        'mitm_http2': False,
        'ignore_http_methods': ['GET'],
        'addr': '127.0.0.1',  # явный адрес прокси
        'port': 8088,         # явный порт, чтобы не было конфликтов
    }

    driver = webdriver.Chrome(
        service=service,
        seleniumwire_options=seleniumwire_options,
        options=chrome_options
    )

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def authorized_user_with_cart(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    cart = CartPage(browser)
    cart.clear_cart()
    browser.get("https://pizzeria.skillbox.cc/product/пицца-4-в-1/")
    product = ProductsPage(browser)
    product.add_to_cart()
    product.go_to_cart()
    return browser


@pytest.fixture(scope="session", autouse=True)
def configure_logging():
    setup_logger()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()

    if result.failed:
        browser = item.funcargs.get("browser")
        if browser:
            allure.attach(
                browser.get_screenshot_as_png(),
                name="Скриншот при ошибке",
                attachment_type=AttachmentType.PNG
            )
