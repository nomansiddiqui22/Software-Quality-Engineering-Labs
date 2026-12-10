"""
SQE Lab 05 - Task 2: Timed Comparison of Implicit Wait vs. Explicit Wait
Student: Muhammad Noman Siddiqui (CSC-23F-091)
Course Instructor: Sir Hasan Soomro

Note: Implicit and explicit waits are tested in separate browser sessions
to avoid unpredictable combined wait timing.
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://demoqa.com/dynamic-properties"


def create_driver() -> webdriver.Chrome:
    options = Options()
    if os.environ.get("HEADLESS", "0") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1440,900")
    return webdriver.Chrome(options=options)


def test_implicit_wait() -> dict:
    driver = create_driver()
    try:
        driver.implicitly_wait(10)
        driver.get(URL)

        # Element 1: enableAfter (already in DOM, disabled for 5s)
        t0 = time.perf_counter()
        enable_btn = driver.find_element(By.ID, "enableAfter")
        t_enable = time.perf_counter() - t0
        enable_ready = enable_btn.is_enabled()

        # Element 2: visibleAfter (not in DOM until ~5s)
        t1 = time.perf_counter()
        visible_btn = driver.find_element(By.ID, "visibleAfter")
        t_visible = time.perf_counter() - t1
        visible_ready = visible_btn.is_displayed()

        return {
            "enable_time": t_enable,
            "enable_ready": enable_ready,
            "visible_time": t_visible,
            "visible_ready": visible_ready,
            "visible_text": visible_btn.text,
        }
    finally:
        driver.quit()


def test_explicit_wait() -> dict:
    driver = create_driver()
    try:
        wait = WebDriverWait(driver, 15)
        driver.get(URL)

        # Element 1: enableAfter (wait until actually clickable)
        t0 = time.perf_counter()
        enable_btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
        t_enable = time.perf_counter() - t0
        enable_ready = enable_btn.is_enabled()

        # Element 2: visibleAfter (wait until visible in DOM)
        t1 = time.perf_counter()
        visible_btn = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
        t_visible = time.perf_counter() - t1
        visible_ready = visible_btn.is_displayed()

        return {
            "enable_time": t_enable,
            "enable_ready": enable_ready,
            "visible_time": t_visible,
            "visible_ready": visible_ready,
            "visible_text": visible_btn.text,
        }
    finally:
        driver.quit()


def main() -> None:
    print(f"Benchmarking Implicit Wait vs. Explicit Wait on {URL}\n")

    imp = test_implicit_wait()
    print("=== Implicit Wait (10s global) ===")
    print(f"  locate #enableAfter  : {imp['enable_time']:.3f}s | enabled={imp['enable_ready']}")
    print(f"  locate #visibleAfter : {imp['visible_time']:.3f}s | displayed={imp['visible_ready']} | text='{imp['visible_text']}'\n")

    exp = test_explicit_wait()
    print("=== Explicit Wait (WebDriverWait 15s) ===")
    print(f"  clickable #enableAfter : {exp['enable_time']:.3f}s | enabled={exp['enable_ready']}")
    print(f"  visible #visibleAfter  : {exp['visible_time']:.3f}s | displayed={exp['visible_ready']} | text='{exp['visible_text']}'\n")

    print("=== Observed Comparison ===")
    print(
        f"- #enableAfter: Implicit wait returned in {imp['enable_time']:.3f}s while the button was "
        f"still disabled (enabled={imp['enable_ready']}) because it only checks DOM presence. "
        f"Explicit wait waited {exp['enable_time']:.3f}s until the button was actually enabled and clickable."
    )
    print(
        f"- #visibleAfter: Implicit wait polled the DOM for {imp['visible_time']:.3f}s until the "
        f"element was injected. Explicit wait returned in {exp['visible_time']:.3f}s (right after "
        f"#enableAfter became clickable) and confirmed visibility."
    )


if __name__ == "__main__":
    main()
