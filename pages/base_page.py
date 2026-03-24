from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait

from config import TIMEOUT


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open(self, url: str) -> None:
        self.driver.get(url)

    def scroll_to_element(self, element: WebElement) -> None:
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def click_by_js(self, element: WebElement) -> None:
        self.driver.execute_script("arguments[0].click();", element)
