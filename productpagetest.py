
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

    # Wait for product list
    wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "features_items"))
    )

    # Get all products
    products = driver.find_elements(
        By.XPATH,
        "//div[@class='features_items']//div[contains(@class,'product-image-wrapper')]"
    )

    # Slow scrolling
    for product in products:
        driver.execute_script(
            "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
            product
        )
        time.sleep(0.5)

    # Verify product count
    product_count = len(driver.find_elements(
        By.XPATH,
        "//div[@class='features_items']//div[contains(@class,'product-image-wrapper')]"
    ))

    assert product_count > 0

    print("ATC006 PASS - All products displayed")
    print("Total Products:", product_count)

except Exception as e:
    print("ATC006 FAIL:", e)

finally:
    driver.quit()
