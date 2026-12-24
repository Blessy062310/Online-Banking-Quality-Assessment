
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_registration_form():
    driver = webdriver.Chrome()

    try:
        driver.get(
            "https://parabank.parasoft.com/parabank/register.htm"
        )

        wait = WebDriverWait(driver, 15)

        fields = [
            "customer.firstName",
            "customer.lastName",
            "customer.address.street",
            "customer.address.city",
            "customer.address.state",
            "customer.address.zipCode",
            "customer.ssn",
            "customer.username",
            "customer.password",
            "repeatedPassword"
        ]

        for field in fields:
            element = wait.until(
                EC.visibility_of_element_located((By.NAME, field))
            )
            assert element.is_displayed()

        print("Registration form test passed!")

    finally:
        driver.quit()
