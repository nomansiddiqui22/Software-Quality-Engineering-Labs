"""
SQE Lab 06 - Task 1: Browser Screenshots of 3 Different Websites
Student: Muhammad Noman Siddiqui (CSC-23F-091)
Course Instructor: Sir Hasan Soomro
"""

import os
import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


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

    sites = [
        ("https://www.wikipedia.org", "site_1_wikipedia.png"),
        ("https://www.python.org", "site_2_python.png"),
        ("https://demoqa.com", "site_3_demoqa.png"),
    ]

    driver = create_driver()
    try:
        driver.maximize_window()
        for url, filename in sites:
            driver.get(url)
            time.sleep(2)
            out_path = screenshots_dir / filename
            saved = driver.save_screenshot(str(out_path))
            size_kb = out_path.stat().st_size / 1024 if out_path.exists() else 0
            print(f"Captured: {url} | Title: '{driver.title}' | File: {filename} ({size_kb:.1f} KB) | Saved={saved}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
