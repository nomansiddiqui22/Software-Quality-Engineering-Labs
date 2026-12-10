"""
SQE Lab 04 - Task 1: Handle Simple Alert, Confirm Dialog, and Prompt Dialog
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

        # 1. Simple Alert
        alert_btn = wait.until(EC.element_to_be_clickable((By.ID, "alertButton")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", alert_btn)
        alert_btn.click()
        wait.until(EC.alert_is_present())
        simple_alert = driver.switch_to.alert
        print(f"[Simple Alert] Text: {simple_alert.text}")
        simple_alert.accept()
        print("[Simple Alert] Accepted (OK clicked).")

        # 2. Confirm Dialog
        confirm_btn = driver.find_element(By.ID, "confirmButton")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", confirm_btn)
        confirm_btn.click()
        wait.until(EC.alert_is_present())
        confirm_dialog = driver.switch_to.alert
        print(f"[Confirm Dialog] Text: {confirm_dialog.text}")
        confirm_dialog.accept()
        confirm_result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult"))).text
        print(f"[Confirm Dialog] Page Result: {confirm_result}")

        # 3. Prompt Dialog
        prompt_btn = driver.find_element(By.ID, "promtButton")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", prompt_btn)
        prompt_btn.click()
        wait.until(EC.alert_is_present())
        prompt_dialog = driver.switch_to.alert
        print(f"[Prompt Dialog] Text: {prompt_dialog.text}")
        prompt_dialog.send_keys("Muhammad Noman Siddiqui")
        prompt_dialog.accept()
        prompt_result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult"))).text
        print(f"[Prompt Dialog] Page Result: {prompt_result}")

        screenshot_path = screenshots_dir / "task_1_all_alerts.png"
        driver.save_screenshot(str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
