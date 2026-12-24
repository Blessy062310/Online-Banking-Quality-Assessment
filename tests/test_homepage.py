
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_parabank_homepage():

    driver = webdriver.Chrome()

    try:
        driver.get(
            "https://parabank.parasoft.com/parabank/index.htm"
        )

        wait = WebDriverWait(driver, 15)

        assert "ParaBank" in driver.title

        username = wait.until(
            EC.visibility_of_element_located(
                (By.NAME, "username")
            )
        )

        password = driver.find_element(
            By.NAME, "password"
        )

        assert username.is_displayed()
        assert password.is_displayed()

        print("Homepage test passed!")

    finally:
        driver.quit()
