"""
SQE Lab 06 - Task 3: Automatic Timestamped Screenshot on Every Test Failure
Student: Muhammad Noman Siddiqui (CSC-23F-091)
Course Instructor: Sir Hasan Soomro
"""

import os
import unittest
from datetime import datetime
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class TimestampedFailureScreenshotTest(unittest.TestCase):
    """Demonstrates automatic timestamped screenshot capture whenever a test fails."""

    def setUp(self) -> None:
        self.screenshots_dir = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
        self.screenshots_dir.mkdir(parents=True, exist_ok=True)

        options = Options()
        if os.environ.get("HEADLESS", "0") == "1":
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1440,900")
        self.driver = webdriver.Chrome(options=options)

    def _capture_failure_screenshot(self, test_name: str) -> Path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"failure_{test_name}_{timestamp}.png"
        filepath = self.screenshots_dir / filename
        self.driver.save_screenshot(str(filepath))
        print(f"\n[FAILURE EVIDENCE] Saved timestamped screenshot: {filename}")
        return filepath

    def test_wikipedia_title_passes(self) -> None:
        """Control test that passes without triggering a failure screenshot."""
        self.driver.get("https://www.wikipedia.org")
        self.assertIn("Wikipedia", self.driver.title)
        print(f"\n[PASS] Verified title: '{self.driver.title}'")

    def test_intentional_title_mismatch_saves_screenshot(self) -> None:
        """Intentionally fails assertion to verify automatic timestamped screenshot capture."""
        self.driver.get("https://www.wikipedia.org")
        try:
            self.assertIn("Expected Non-Existent Title", self.driver.title)
        except AssertionError:
            self._capture_failure_screenshot(self._testMethodName)
            raise

    def tearDown(self) -> None:
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
