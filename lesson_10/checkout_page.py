from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL_PRICE = (By.CSS_SELECTOR, ".summary_total_label")

    def __init__(self, driver):
        """
        Инициализация страницы оформления заказа.
        :param driver: Экземпляр веб-драйвера
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_personal_info(self, first_name: str, last_name: str,
                           postal_code: str) -> None:
        """
        Заполняет поля имени, фамилии и почтового индекса,
        затем нажимает Continue.
        :param first_name: Имя (строка)
        :param last_name: Фамилия (строка)
        :param postal_code: Почтовый индекс (строка)
        :return: None
        """
        self.driver.find_element(*self.FIRST_NAME).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.POSTAL_CODE).send_keys(postal_code)

        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def get_total_price(self) -> str:
        """
        Ожидает появления итоговой суммы и возвращает её текст.
        :return: Строка (str) с итоговой суммой заказа
        """
        total_element = self.wait.until(
            EC.visibility_of_element_located(self.TOTAL_PRICE))
        return total_element.text
