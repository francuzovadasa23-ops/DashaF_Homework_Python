import pytest
import allure
from selenium import webdriver
from login_page import LoginPage
from main_shop_page import MainShopPage
from cart_page import CartPage
from checkout_page import CheckoutPage


@pytest.fixture()
def driver():
    with allure.step("Инициализация и запуск браузера Firefox"):
        driver = webdriver.Firefox()
        driver.maximize_window()

    yield driver

    with allure.step("Закрытие браузера"):
        driver.quit()


@allure.feature("Интернет-магазин Sauce Demo")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Полный цикл покупки: логин, добавление товаров, "
              "оформление заказа")
@allure.description(
    "Тест проверяет успешное прохождение полного пути "
    "пользователя (End-to-End): "
    "авторизация, добавление 3-х товаров в корзину, переход к оформлению, "
    "ввод персональных данных и проверка итоговой суммы заказа."
)
def test_shop(driver):
    with allure.step("Открыть страницу и авторизоваться"):
        login_page = LoginPage(driver)
        login_page.open_page()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить товары в корзину и перейти в неё"):
        main_page = MainShopPage(driver)
        main_page.add_items_and_go_to_cart()

    with allure.step("Проверить заголовок корзины и нажать Checkout"):
        cart_page = CartPage(driver)
        assert cart_page.get_cart_title() == "Your Cart", \
            "Заголовок корзины неверный!"
        cart_page.click_checkout_button()

    with allure.step("Заполнить данные для доставки"):
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_personal_info("Даша", "Кошкина", "241000")

    with allure.step("Проверка: итоговая сумма заказа равна $58.29"):
        total_price = checkout_page.get_total_price()
        assert total_price == "Total: $58.29", \
            f"Ожидалась сумма $58.29, но получено: {total_price}"
