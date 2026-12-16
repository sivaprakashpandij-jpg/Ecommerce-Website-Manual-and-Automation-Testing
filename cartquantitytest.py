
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

    # Click View Product
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "(//a[contains(text(),'View Product')])[1]")
        )
    ).click()

    # Wait for quantity field
    quantity_field = wait.until(
        EC.visibility_of_element_located((By.ID, "quantity"))
    )

    # Clear default quantity and enter 4
    quantity_field.clear()
    quantity_field.send_keys("4")

    # Click Add to Cart
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(@class,'cart')]")
        )
    ).click()

    # Click View Cart
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@class='modal-content']//a[@href='/view_cart']")
        )
    ).click()

    # Verify cart quantity
    cart_row = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//tr[contains(@id,'product-')]")
        )
    )

    quantity = cart_row.find_element(
        By.CLASS_NAME, "cart_quantity"
    ).text

    price = cart_row.find_element(
        By.CLASS_NAME, "cart_price"
    ).text

    total = cart_row.find_element(
        By.CLASS_NAME, "cart_total"
    ).text

    # Verify quantity
    assert quantity == "4", "Quantity update failed"

    # Verify total price
    price_value = int(price.replace("Rs.", "").strip())
    total_value = int(total.replace("Rs.", "").strip())

    assert total_value == price_value * 4

    print("ATC010 PASS - Product quantity updated successfully")
    print("Quantity:", quantity)
    print("Price:", price)
    print("Total:", total)

except Exception as e:
    print("ATC010 FAIL:", e)

finally:
    driver.quit()
