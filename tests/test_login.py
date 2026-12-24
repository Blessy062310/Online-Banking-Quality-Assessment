
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_invalid_login():
    driver = webdriver.Chrome()

    try:
        driver.get(
            "https://parabank.parasoft.com/parabank/index.htm"
        )

        driver.find_element(By.NAME, "username").send_keys(
            "wrong_user_123"
        )
        driver.find_element(By.NAME, "password").send_keys(
            "wrong_password_123"
        )
        driver.find_element(
            By.CSS_SELECTOR, "input[value='Log In']"
        ).click()

        error = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "p.error")
            )
        )

        assert error.is_displayed()
        print("Invalid login test passed!")

    finally:
        driver.quit()
