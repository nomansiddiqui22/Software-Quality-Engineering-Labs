"""
SQE Lab 03 - Exercise 4: Checkbox State Verification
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
        driver.get("https://demoqa.com/automation-practice-form")
        print(f"Opened URL: {driver.current_url}")

        # Locate the Sports hobby checkbox and its clickable label
        checkbox_input = wait.until(EC.presence_of_element_located((By.ID, "hobbies-checkbox-1")))
        checkbox_label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", checkbox_label)

        # 1. Record initial state without assuming it
        initial_state = checkbox_input.is_selected()
        print(f"Initial state (Sports checkbox): {initial_state}")

        # 2. Click once and verify toggled state
        checkbox_label.click()
        after_first_click = checkbox_input.is_selected()
        print(f"State after 1st click          : {after_first_click}")
        assert after_first_click != initial_state, "Checkbox state did not change after 1st click"

        screenshot_path = screenshots_dir / "exercise_4_checkbox_checked.png"
        driver.save_screenshot(str(screenshot_path))

        # 3. Click again and verify return to original state
        checkbox_label.click()
        after_second_click = checkbox_input.is_selected()
        print(f"State after 2nd click          : {after_second_click}")
        assert after_second_click == initial_state, "Checkbox did not return to its initial state"

        print("Checkbox toggle verification passed (returned to original state).")
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
