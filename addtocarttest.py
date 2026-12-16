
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
    first_product = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "(//div[@class='product-image-wrapper'])[1]")
        )
    )

    # Slowly scroll to first product
    driver.execute_script(
        "arguments[0].scrollIntoView({behavior:'smooth', block:'center'});",
        first_product
    )

    time.sleep(2)

    # Find Add to Cart button
    add_to_cart = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "(//a[contains(@class,'add-to-cart')])[1]")
        )
    )

    # Click Add to Cart
    add_to_cart.click()

    # Wait for confirmation popup
    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "modal-content")
        )
    )

    print("Product added to cart")

    # Click View Cart
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@class='modal-content']//a[@href='/view_cart']")
        )
    ).click()

    # Verify product in cart
    cart_product = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//tr[contains(@id,'product-')]")
        )
    )

    assert cart_product.is_displayed()

    print("ATC008 PASS - Product added to cart successfully")

except Exception as e:
    print("ATC008 FAIL:", e)

finally:
    driver.quit()
