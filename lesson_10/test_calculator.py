import allure
import pytest
from selenium import webdriver
from calculator_page import CalculatorPage


@pytest.fixture()
def driver():
    with allure.step("Инициализация и запуск браузера Chrome"):
        driver = webdriver.Chrome()
        driver.maximize_window()

    yield driver

    with allure.step("Закрытие браузера"):
        driver.quit()


@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Проверка сложения чисел 7 и 8 с заданной задержкой")
@allure.description(
    "Тест открывает страницу медленного калькулятора, "
    "устанавливает задержку ответа, "
    "вводит выражение '7 + 8 =' и проверяет, "
    "что на экране отображается правильный результат '15'."
)
def test_calculator(driver):

    with allure.step("Создать экземпляр страницы CalculatorPage"):
        page = CalculatorPage(driver)

    with allure.step("Открыть страницу калькулятора"):
        page.open_page()

    with allure.step("Установить задержку ответа 45 секунд"):
        page.set_delay(45)

    with allure.step("Ввести выражение '7 + 8 ='"):
        page.click_button()

    with allure.step("Проверка: результат на экране равен '15'"):
        result = page.get_result()
        assert result == "15", f"Ожидалось '15', но на экране: '{result}'"
