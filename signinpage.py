
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    # 1. Open website
    driver.get("https://automationexercise.com/")
    driver.maximize_window()

    # 2. Click Signup / Login
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'Signup / Login')]")
        )
    ).click()

    # 3. Enter name and email
    wait.until(
        EC.visibility_of_element_located((By.NAME, "name"))
    ).send_keys("Siva Test")

    driver.find_element(
        By.XPATH, "//input[@data-qa='signup-email']"
    ).send_keys("sivanewtest2026@example.com")

    # 4. Click Signup button
    driver.find_element(
        By.XPATH, "//button[@data-qa='signup-button']"
    ).click()

    # 5. Verify account information page
    wait.until(
        EC.visibility_of_element_located((By.ID, "id_gender1"))
    )

    # 6. Enter account information
    driver.find_element(By.ID, "id_gender1").click()

    driver.find_element(By.ID, "password").send_keys("Test@12345")

    Select(driver.find_element(By.ID, "days")).select_by_value("14")
    Select(driver.find_element(By.ID, "months")).select_by_value("12")
    Select(driver.find_element(By.ID, "years")).select_by_value("2000")

    # 7. Select checkboxes
    driver.find_element(By.ID, "newsletter").click()
    driver.find_element(By.ID, "optin").click()

    # 8. Enter personal information
    driver.find_element(By.ID, "first_name").send_keys("Siva")
    driver.find_element(By.ID, "last_name").send_keys("Test")
    driver.find_element(By.ID, "company").send_keys("ABC Technologies")
    driver.find_element(By.ID, "address1").send_keys("10 Main Road")

    Select(driver.find_element(By.ID, "country")).select_by_visible_text("India")

    driver.find_element(By.ID, "state").send_keys("Tamil Nadu")
    driver.find_element(By.ID, "city").send_keys("Madurai")
    driver.find_element(By.ID, "zipcode").send_keys("625007")
    driver.find_element(By.ID, "mobile_number").send_keys("9876543210")

    # 9. Click Create Account
    driver.find_element(
        By.XPATH, "//button[@data-qa='create-account']"
    ).click()

    # 10. Verify account created
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//b[text()='Account Created!']")
        )
    )

    print("ATC001 PASS - Account created successfully")

except Exception as e:
    print("ATC001 FAIL:", e)

finally:
    driver.quit()
