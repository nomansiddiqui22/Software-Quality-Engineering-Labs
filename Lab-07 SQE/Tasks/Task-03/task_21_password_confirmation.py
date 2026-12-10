"""
SQE Lab 07 - Task 21: Password Confirmation Field Validation (Mismatched Passwords)
Student: Muhammad Noman Siddiqui (CSC-23F-091)
Course Instructor: Sir Hasan Soomro
Lab Instructor: Hassan Raza
"""

import os
import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


def create_driver() -> webdriver.Chrome:
    options = Options()
    if os.environ.get("HEADLESS", "0") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,820")
    return webdriver.Chrome(options=options)


def main() -> None:
    screenshots_dir = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    html_file = (Path(__file__).resolve().parent / "registration_form.html").as_uri()

    driver = create_driver()
    try:
        driver.get(html_file)
        print(f"Opened local registration form: registration_form.html")

        pwd = driver.find_element(By.ID, "password")
        confirm_pwd = driver.find_element(By.ID, "confirmPassword")
        submit_btn = driver.find_element(By.ID, "submitBtn")
        error_div = driver.find_element(By.ID, "passwordError")
        status_div = driver.find_element(By.ID, "formStatus")

        # 1. Negative test: enter mismatched passwords
        pwd.clear()
        pwd.send_keys("SecurePass@2026")
        confirm_pwd.clear()
        confirm_pwd.send_keys("WrongPass@2026")
        submit_btn.click()
        time.sleep(0.3)

        error_text = error_div.text
        border_color = confirm_pwd.value_of_css_property("border-color")
        print("\n=== Test 1: Mismatched Passwords ===")
        print(f"  Error message : '{error_text}'")
        print(f"  Border color  : {border_color}")
        print(f"  Form status   : '{status_div.text}'")
        assert "do not match" in error_text.lower(), f"Expected mismatch error, got: '{error_text}'"
        assert status_div.text == "", "Form unexpectedly submitted with mismatched passwords!"

        screenshot_path = screenshots_dir / "task_21_password_mismatch.png"
        driver.save_screenshot(str(screenshot_path))

        # 2. Positive control test: enter matching passwords
        confirm_pwd.clear()
        confirm_pwd.send_keys("SecurePass@2026")
        submit_btn.click()
        time.sleep(0.3)

        print("\n=== Test 2: Matching Passwords (Control) ===")
        print(f"  Error message : '{error_div.text}'")
        print(f"  Border color  : {confirm_pwd.value_of_css_property('border-color')}")
        print(f"  Form status   : '{status_div.text}'")
        assert error_div.text == "", "Expected no error message when passwords match"
        assert "successful" in status_div.text.lower(), "Expected success confirmation when passwords match"

        print("\nVerified: Mismatched passwords trigger error and block submission; matching passwords succeed.")
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
