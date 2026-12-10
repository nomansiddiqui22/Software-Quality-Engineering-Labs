"""
SQE Lab 03 - Exercise 5: Radio Button Selection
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

        radios = {
            "Male": (
                wait.until(EC.presence_of_element_located((By.ID, "gender-radio-1"))),
                driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"),
            ),
            "Female": (
                driver.find_element(By.ID, "gender-radio-2"),
                driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']"),
            ),
            "Other": (
                driver.find_element(By.ID, "gender-radio-3"),
                driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-3']"),
            ),
        }

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", radios["Male"][1])

        # Select first option: Male
        radios["Male"][1].click()
        states_after_male = {name: inp.is_selected() for name, (inp, _) in radios.items()}
        print(f"After selecting Male  : {states_after_male}")
        assert states_after_male == {"Male": True, "Female": False, "Other": False}

        # Select second option: Female
        radios["Female"][1].click()
        states_after_female = {name: inp.is_selected() for name, (inp, _) in radios.items()}
        print(f"After selecting Female: {states_after_female}")
        assert states_after_female == {"Male": False, "Female": True, "Other": False}

        selected_count = sum(states_after_female.values())
        assert selected_count == 1, f"Expected exactly 1 radio selected, found {selected_count}"
        print("Verified: only one radio button in the gender group remains selected at a time.")

        screenshot_path = screenshots_dir / "exercise_5_radio_button_selection.png"
        driver.save_screenshot(str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
