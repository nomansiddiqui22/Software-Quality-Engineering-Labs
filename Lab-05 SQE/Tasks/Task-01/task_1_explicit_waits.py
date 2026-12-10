"""
SQE Lab 05 - Task 1: Explicit Waits on Dynamic Properties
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
        start = time.perf_counter()
        driver.get("https://demoqa.com/dynamic-properties")
        print(f"Opened URL: {driver.current_url}")

        # 1. Wait for 'Will enable 5 seconds' button to become clickable
        enable_btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
        enable_elapsed = time.perf_counter() - start
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", enable_btn)
        enable_btn.click()
        print(f"[enableAfter] Clicked after {enable_elapsed:.2f}s | Text: '{enable_btn.text}' | Enabled: {enable_btn.is_enabled()}")

        # 2. Wait for 'Color Change' button to update its styling (text-danger class)
        wait.until(lambda d: "text-danger" in d.find_element(By.ID, "colorChange").get_attribute("class"))
        color_btn = driver.find_element(By.ID, "colorChange")
        color_elapsed = time.perf_counter() - start
        color_value = color_btn.value_of_css_property("color")
        color_btn.click()
        print(f"[colorChange] Updated & clicked after {color_elapsed:.2f}s | Text: '{color_btn.text}' | Color: {color_value}")

        # 3. Wait for 'Visible After 5 Seconds' button to appear and become clickable
        visible_btn = wait.until(EC.element_to_be_clickable((By.ID, "visibleAfter")))
        visible_elapsed = time.perf_counter() - start
        visible_btn.click()
        print(f"[visibleAfter] Visible & clicked after {visible_elapsed:.2f}s | Text: '{visible_btn.text}' | Displayed: {visible_btn.is_displayed()}")

        screenshot_path = screenshots_dir / "task_1_explicit_waits.png"
        driver.save_screenshot(str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
