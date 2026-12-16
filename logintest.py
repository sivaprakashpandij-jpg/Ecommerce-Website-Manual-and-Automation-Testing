
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Test data
email = "sivanewtest2026@example.com"
password = "Test@12345"

# Open Chrome
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    # Open website
    driver.get("https://automationexercise.com/")
    driver.maximize_window()

    # Click Signup / Login
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'Signup / Login')]")
        )
    ).click()

    # Enter email
    wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "email")
        )
    ).send_keys(email)

    # Enter password
    driver.find_element(
        By.NAME, "password"
    ).send_keys(password)

    # Click Login button
    driver.find_element(
        By.XPATH, "//button[@data-qa='login-button']"
    ).click()

    # Verify successful login
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//a[contains(.,'Logged in as')]")
        )
    )

    print("ATC002 PASS - Login successful")

except Exception as e:
    print("ATC002 FAIL:", e)

finally:
    driver.quit()
