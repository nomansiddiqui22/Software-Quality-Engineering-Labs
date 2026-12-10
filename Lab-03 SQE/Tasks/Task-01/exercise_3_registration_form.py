"""
SQE Lab 03 - Exercise 3: Registration Form Basics
Student: Muhammad Noman Siddiqui (CSC-23F-091)
Course Instructor: Sir Hasan Soomro
"""

import os
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def create_driver() -> webdriver.Chrome:
    options = Options()
    if os.environ.get("HEADLESS", "0") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1440,900")
    return webdriver.Chrome(options=options)


def main() -> None:
    screenshots_dir = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)

    driver = create_driver()
    wait = WebDriverWait(driver, 15)

    try:
        url = "https://demoqa.com/automation-practice-form"
        driver.get(url)
        print(f"Opened URL: {driver.current_url}")

        # Locate fields
        first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
        last_name = driver.find_element(By.ID, "lastName")
        email = driver.find_element(By.ID, "userEmail")
        male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
        male_input = driver.find_element(By.ID, "gender-radio-1")
        mobile = driver.find_element(By.ID, "userNumber")

        # Fill registration form fields
        first_name.clear()
        first_name.send_keys("Muhammad Noman")

        last_name.clear()
        last_name.send_keys("Siddiqui")

        email.clear()
        email.send_keys("nomantahasiddiqui@gmail.com")

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", male_label)
        male_label.click()

        mobile.clear()
        mobile.send_keys("0300987654")

        # Verify entered values
        actual_first = first_name.get_attribute("value")
        actual_last = last_name.get_attribute("value")
        actual_email = email.get_attribute("value")
        actual_gender_selected = male_input.is_selected()
        actual_mobile = mobile.get_attribute("value")

        assert actual_first == "Muhammad Noman", f"Expected 'Muhammad Noman', got {actual_first}"
        assert actual_last == "Siddiqui", f"Expected 'Siddiqui', got {actual_last}"
        assert actual_email == "nomantahasiddiqui@gmail.com", f"Expected email, got {actual_email}"
        assert actual_gender_selected is True, "Expected Male radio button to be selected"
        assert actual_mobile == "0300987654", f"Expected '0300987654', got {actual_mobile}"

        print("Verification Results:")
        print(f"  First Name     : {actual_first}")
        print(f"  Last Name      : {actual_last}")
        print(f"  Email          : {actual_email}")
        print(f"  Gender (Male)  : selected={actual_gender_selected}")
        print(f"  Mobile Number  : {actual_mobile}")
        print("All entered form values verified successfully.")

        screenshot_path = screenshots_dir / "exercise_3_registration_form.png"
        driver.save_screenshot(str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
