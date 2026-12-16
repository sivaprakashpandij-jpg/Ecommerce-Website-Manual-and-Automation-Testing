
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

# Login credentials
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
        EC.visibility_of_element_located(
            (By.NAME, "email")
        )
    ).send_keys(email)

    driver.find_element(By.NAME, "password").send_keys(password)

    driver.find_element(
        By.XPATH, "//button[@data-qa='login-button']"
    ).click()

    # Verify login
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//a[contains(.,'Logged in as')]")
        )
    )

    print("Login successful")

    # Open Products page
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[@href='/products']")
        )
    ).click()

    # Find first product
    product = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "(//div[@class='product-image-wrapper'])[1]")
        )
    )

    # Slowly scroll to product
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

    # Click View Cart
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@class='modal-content']//a[@href='/view_cart']")
        )
    ).click()

    # Click Proceed To Checkout
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'Proceed To Checkout')]")
        )
    ).click()

    # Verify Checkout page
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h2[contains(text(),'Address Details')]")
        )
    )

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h2[contains(text(),'Review Your Order')]")
        )
    )

    print("ATC012 PASS - Checkout page opened successfully")

except Exception as e:
    print("ATC012 FAIL:", e)

finally:
    driver.quit()
