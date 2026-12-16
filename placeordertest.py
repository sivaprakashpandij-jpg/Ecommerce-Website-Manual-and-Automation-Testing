
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

email = "sivatestautomation1412@example.com"
password = "Test@12345"

try:
    # Open website
    driver.get("https://automationexercise.com/")
    driver.maximize_window()

    # Login
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'Signup / Login')]")
        )
    ).click()

    wait.until(
        EC.visibility_of_element_located((By.NAME, "email"))
    ).send_keys(email)

    driver.find_element(By.NAME, "password").send_keys(password)

    driver.find_element(
        By.XPATH, "//button[@data-qa='login-button']"
    ).click()

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//a[contains(.,'Logged in as')]")
        )
    )

    # Open Products
    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/products']"))
    ).click()

    # Find first product
    product = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "(//div[@class='product-image-wrapper'])[1]")
        )
    )

    # Slowly scroll
    driver.execute_script(
        "arguments[0].scrollIntoView({behavior:'smooth', block:'center'});",
        product
    )
    time.sleep(2)

    # Add product to cart
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "(//a[contains(@class,'add-to-cart')])[1]")
        )
    ).click()

    # View Cart
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@class='modal-content']//a[@href='/view_cart']")
        )
    ).click()

    # Proceed to Checkout
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'Proceed To Checkout')]")
        )
    ).click()

    # Click Place Order
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'Place Order')]")
        )
    ).click()

    # Enter payment details
    wait.until(
        EC.visibility_of_element_located((By.NAME, "name_on_card"))
    ).send_keys("Siva Test")

    driver.find_element(
        By.NAME, "card_number"
    ).send_keys("4111111111111111")

    driver.find_element(
        By.NAME, "cvc"
    ).send_keys("123")

    driver.find_element(
        By.NAME, "expiry_month"
    ).send_keys("12")

    driver.find_element(
        By.NAME, "expiry_year"
    ).send_keys("2028")

    # Pay and confirm order
    driver.find_element(
        By.ID, "submit"
    ).click()

    # Verify order confirmation
    confirmation = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(),'Order Placed!')]")
        )
    )

    assert confirmation.is_displayed()

    print("ATC014 PASS - Order placed successfully")

except Exception as e:
    print("ATC014 FAIL:", e)

finally:
    driver.quit()
