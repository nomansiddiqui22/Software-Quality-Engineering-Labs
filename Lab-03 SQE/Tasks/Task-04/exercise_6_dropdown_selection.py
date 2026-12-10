"""
SQE Lab 03 - Exercise 6: Dropdown Selection
Student: Muhammad Noman Siddiqui (CSC-23F-091)
Course Instructor: Sir Hasan Soomro
"""

import os
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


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
        driver.get("https://demoqa.com/select-menu")
        print(f"Opened URL: {driver.current_url}")

        # Standard HTML <select> element: Old Style Select Menu
        dropdown_el = wait.until(EC.visibility_of_element_located((By.ID, "oldSelectMenu")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown_el)
        dropdown = Select(dropdown_el)

        print(f"Initial selected option        : {dropdown.first_selected_option.text}")

        # 1. Select by visible text
        dropdown.select_by_visible_text("Blue")
        selected_text = dropdown.first_selected_option.text
        print(f"Selected by visible text ('Blue'): {selected_text}")
        assert selected_text == "Blue"

        # 2. Select by index
        dropdown.select_by_index(3)
        selected_index = dropdown.first_selected_option.text
        print(f"Selected by index (3)            : {selected_index}")

        # 3. Select by value
        dropdown.select_by_value("4")
        selected_value = dropdown.first_selected_option.text
        print(f"Selected by value ('4')          : {selected_value}")
        assert dropdown.first_selected_option.get_attribute("value") == "4"

        print("All three dropdown selection methods verified successfully.")

        screenshot_path = screenshots_dir / "exercise_6_dropdown_selection.png"
        driver.save_screenshot(str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
