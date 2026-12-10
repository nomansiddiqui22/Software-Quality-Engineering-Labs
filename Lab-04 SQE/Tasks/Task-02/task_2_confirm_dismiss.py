"""
SQE Lab 04 - Task 2: Dismiss Confirm Dialog and Capture Page Result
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
        driver.get("https://demoqa.com/alerts")
        print(f"Opened URL: {driver.current_url}")

        confirm_btn = wait.until(EC.element_to_be_clickable((By.ID, "confirmButton")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", confirm_btn)
        confirm_btn.click()

        wait.until(EC.alert_is_present())
        confirm = driver.switch_to.alert
        print(f"Confirm dialog text: {confirm.text}")
        confirm.dismiss()
        print("Confirm dialog dismissed (Cancel clicked).")

        result_text = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult"))).text
        print(f"Captured page result: {result_text}")
        assert "Cancel" in result_text, f"Expected 'Cancel' in result text, got: {result_text}"

        screenshot_path = screenshots_dir / "task_2_confirm_dismiss.png"
        driver.save_screenshot(str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
