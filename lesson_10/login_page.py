from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        """
        Инициализация страницы входа.
        :param driver: Экземпляр веб-драйвера (webdriver.Firefox)
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_page(self) -> None:
        """
        Открывает главную страницу интернет-магазина Sauce Demo.
        :return: None
        """
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """
        Вводит логин и пароль, затем нажимает кнопку входа.
        :param username: Имя пользователя (строка)
        :param password: Пароль пользователя (строка)
        :return: None
        """

        user_name = self.driver.find_element(*self.USERNAME)
        user_name.clear()
        user_name.send_keys(username)

        user_password = self.driver.find_element(*self.PASSWORD)
        user_password.clear()
        user_password.send_keys(password)

        self.driver.find_element(*self.LOGIN_BUTTON).click()
