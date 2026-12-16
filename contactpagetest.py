
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

try:
    # Open website
    driver.get("https://automationexercise.com/")
    driver.maximize_window()
    time.sleep(3)

    # Click Contact Us
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[@href='/contact_us']")
        )
    ).click()
    time.sleep(2)

    # Enter Name
    wait.until(
        EC.visibility_of_element_located((By.NAME, "name"))
    ).send_keys("Siva Prakash")
    time.sleep(2)

    # Enter Email
    driver.find_element(
        By.NAME, "email"
    ).send_keys("sivatest@example.com")
    time.sleep(2)

    # Enter Subject
    driver.find_element(
        By.NAME, "subject"
    ).send_keys("Automation Testing Feedback")
    time.sleep(2)

    # Enter Message
    driver.find_element(
        By.ID, "message"
    ).send_keys(
        "I am testing the Contact Us form using Python and Selenium."
    )
    time.sleep(3)

    print("Contact form details entered")

    # File path
    file_path = r"C:\Users\Siva\Downloads\testfile.pdf"

    # Check file exists
    assert os.path.isfile(file_path), "File not found"

    # Select file
    driver.find_element(
        By.NAME, "upload_file"
    ).send_keys(file_path)

    print("File selected successfully")
    time.sleep(3)

    # Click Submit
    wait.until(
        EC.element_to_be_clickable((By.NAME, "submit"))
    ).click()

    time.sleep(2)

    # Handle confirmation popup
    wait.until(EC.alert_is_present())

    alert = driver.switch_to.alert
    print("Popup:", alert.text)
    alert.accept()

    time.sleep(3)

    # Verify success message
    success_message = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//div[contains(@class,'status alert-success')]")
        )
    )

    assert success_message.is_displayed()

    print("ATC016 PASS - Contact form submitted successfully")

    # Keep browser open
    time.sleep(5)

except Exception as e:
    print("ATC016 FAIL:", e)

finally:
    driver.quit()
