
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    # Open website
    driver.get("https://automationexercise.com/")
    driver.maximize_window()

    # Click Products
    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/products']"))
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

    # Wait for cart product
    cart_row = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//tr[contains(@id,'product-')]")
        )
    )

    print("Product found in cart")

    # Click Remove button
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(@class,'cart_quantity_delete')]")
        )
    ).click()

    # Verify product removed
    wait.until(
        EC.invisibility_of_element_located(
            (By.XPATH, "//tr[contains(@id,'product-')]")
        )
    )

    print("ATC011 PASS - Product removed from cart successfully")

except Exception as e:
    print("ATC011 FAIL:", e)

finally:
    driver.quit()

