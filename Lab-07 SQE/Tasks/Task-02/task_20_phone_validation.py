"""
SQE Lab 07 - Task 20: Phone Number Field Rejects Alphabetical Characters
Student: Muhammad Noman Siddiqui (CSC-23F-091)
Course Instructor: Sir Hasan Soomro
"""

import os
import time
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
        driver.get("https://demoqa.com/automation-practice-form")
        print(f"Opened URL: {driver.current_url}")

        phone_field = wait.until(EC.visibility_of_element_located((By.ID, "userNumber")))
        submit_btn = driver.find_element(By.ID, "submit")

        invalid_inputs = ["abcdefghij", "0300abcdef", "phone12345"]
        print("\n=== Testing Invalid (Alphabetical) Phone Number Inputs ===")
        for sample in invalid_inputs:
            phone_field.clear()
            phone_field.send_keys(sample)
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
            submit_btn.click()
            time.sleep(0.5)

            is_valid = driver.execute_script("return arguments[0].checkValidity();", phone_field)
            pattern_mismatch = driver.execute_script("return arguments[0].validity.patternMismatch;", phone_field)
            validation_msg = phone_field.get_attribute("validationMessage")
            border_color = phone_field.value_of_css_property("border-color")

            print(
                f"  Input='{sample:<10}' | valid={is_valid} | patternMismatch={pattern_mismatch} | "
                f"border-color={border_color} | message='{validation_msg}'"
            )
            assert is_valid is False, f"Phone field unexpectedly accepted alphabetical input '{sample}'"
            assert pattern_mismatch is True, f"Expected patternMismatch=True for '{sample}'"

        # Capture screenshot while invalid alphabetical input is highlighted
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", phone_field)
        time.sleep(0.3)
        screenshot_path = screenshots_dir / "task_20_phone_validation.png"
        driver.save_screenshot(str(screenshot_path))

        # Control check with a valid 10-digit numeric phone number
        valid_phone = "0300987654"
        phone_field.clear()
        phone_field.send_keys(valid_phone)
        time.sleep(0.3)
        valid_state = driver.execute_script("return arguments[0].checkValidity();", phone_field)
        valid_border = phone_field.value_of_css_property("border-color")
        print("\n=== Control Check (Valid 10-Digit Numeric Input) ===")
        print(f"  Input='{valid_phone}' | valid={valid_state} | border-color={valid_border}")
        assert valid_state is True, "Expected valid 10-digit numeric phone number to pass validation"

        print("\nVerified: Phone number field rejects alphabetical characters and accepts 10 digits.")
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
