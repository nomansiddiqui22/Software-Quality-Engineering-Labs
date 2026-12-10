"""
SQE Lab 04 - Task 3: Prompt Dialog Name Input and Verification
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

    student_name = "Muhammad Noman Siddiqui"
    driver = create_driver()
    wait = WebDriverWait(driver, 15)

    try:
        driver.get("https://demoqa.com/alerts")
        print(f"Opened URL: {driver.current_url}")

        prompt_btn = wait.until(EC.element_to_be_clickable((By.ID, "promtButton")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", prompt_btn)
        prompt_btn.click()

        wait.until(EC.alert_is_present())
        prompt = driver.switch_to.alert
        print(f"Prompt dialog text: {prompt.text}")

        prompt.send_keys(student_name)
        prompt.accept()
        print(f"Entered name '{student_name}' and accepted prompt.")

        response_text = wait.until(EC.visibility_of_element_located((By.ID, "promptResult"))).text
        print(f"Prompt response on page: {response_text}")
        assert student_name in response_text, (
            f"Expected '{student_name}' in prompt response, got: {response_text}"
        )
        print(f"Verification passed: '{student_name}' appears in the page response.")

        screenshot_path = screenshots_dir / "task_3_prompt_name.png"
        driver.save_screenshot(str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path.name}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
