
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_account_overview_requires_login():
    driver = webdriver.Chrome()

    try:
        driver.get(
            "https://parabank.parasoft.com/parabank/overview.htm"
        )

        wait = WebDriverWait(driver, 15)

        login_field = wait.until(
            EC.visibility_of_element_located(
                (By.NAME, "username")
            )
        )

        assert login_field.is_displayed()
        print("Unauthenticated account access check passed!")

    finally:
        driver.quit()
