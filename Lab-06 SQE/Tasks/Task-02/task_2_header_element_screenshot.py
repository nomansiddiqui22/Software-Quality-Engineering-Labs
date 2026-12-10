"""
SQE Lab 06 - Task 2: Capture Screenshot of a Website's Header Section Only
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
        url = "https://www.python.org"
        driver.get(url)
        print(f"Opened URL: {driver.current_url} | Title: '{driver.title}'")

        # Locate the header section element
        header = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "header")))
        out_path = screenshots_dir / "header_element.png"
        saved = header.screenshot(str(out_path))
        size_kb = out_path.stat().st_size / 1024 if out_path.exists() else 0
        rect = header.rect
        print(
            f"Header element screenshot saved: {out_path.name} ({size_kb:.1f} KB) | "
            f"Dimensions: {int(rect['width'])}x{int(rect['height'])} | Saved={saved}"
        )
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
