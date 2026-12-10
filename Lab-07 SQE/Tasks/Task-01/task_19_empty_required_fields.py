"""
SQE Lab 07 - Task 19: Required Fields Validation (Empty Submission) on DemoQA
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

        # Submit form without filling any required fields (use JS click to bypass DemoQA's footer overlay)
        submit_btn = wait.until(EC.presence_of_element_located((By.ID, "submit")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        time.sleep(0.5)
        driver.execute_script("arguments[0].click();", submit_btn)
        time.sleep(1)

        # Scroll back up so required fields are visible in the screenshot
        first_name = driver.find_element(By.ID, "firstName")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", first_name)
        time.sleep(0.5)

        required_fields = [
            ("First Name", "firstName"),
            ("Last Name", "lastName"),
            ("Gender (Male radio)", "gender-radio-1"),
            ("Mobile Number", "userNumber"),
        ]

        print("\n=== Required Fields Validation Results (Empty Submission) ===")
        for label, elem_id in required_fields:
            elem = driver.find_element(By.ID, elem_id)
            border_color = elem.value_of_css_property("border-color")
            validation_msg = elem.get_attribute("validationMessage")
            is_valid = driver.execute_script("return arguments[0].checkValidity();", elem)
            print(f"  {label:<20} | valid={is_valid} | border-color={border_color} | message='{validation_msg}'")
            assert is_valid is False, f"Expected {label} to fail validation when empty"
            assert validation_msg, f"Expected non-empty browser validationMessage for {label}"

        # Confirm the submission modal did NOT open
        modals = driver.find_elements(By.ID, "example-modal-sizes-title-lg")
        assert len(modals) == 0, "Form unexpectedly submitted with empty required fields!"
        print("\nVerified: Form submission was blocked (no confirmation modal appeared).")

        screenshot_path = screenshots_dir / "task_19_empty_required_fields.png"
        driver.save_screenshot(str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
