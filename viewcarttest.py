
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Browser setup
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    # Open website
    driver.get("https://automationexercise.com/")
    driver.maximize_window()

    # Open Products page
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

    # Wait for confirmation popup
    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "modal-content")
        )
    )

    # Click View Cart
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@class='modal-content']//a[@href='/view_cart']")
        )
    ).click()

    # Wait for cart page
    cart_row = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//tr[contains(@id,'product-')]")
        )
    )

    # Get product details
    product_name = cart_row.find_element(
        By.CLASS_NAME, "cart_description"
    ).text

    price = cart_row.find_element(
        By.CLASS_NAME, "cart_price"
    ).text

    quantity = cart_row.find_element(
        By.CLASS_NAME, "cart_quantity"
    ).text

    total = cart_row.find_element(
        By.CLASS_NAME, "cart_total"
    ).text

    # Verify cart details
    assert product_name, "Product name missing"
    assert price, "Product price missing"
    assert quantity == "1", "Incorrect product quantity"
    assert total, "Product total missing"

    # Verify total price calculation
    price_value = int(price.replace("Rs.", "").strip())
    total_value = int(total.replace("Rs.", "").strip())

    assert total_value == price_value * int(quantity)

    # Display result
    print("ATC009 PASS - Cart details verified")
    print("--------------------------------")
    print("Product Name :", product_name)
    print("Product Price:", price)
    print("Quantity     :", quantity)
    print("Total Price  :", total)
    print("--------------------------------")

except Exception as e:
    print("ATC009 FAIL:", e)

finally:
    driver.quit()
