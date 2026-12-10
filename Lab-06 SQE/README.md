# Lab 06 — Taking Screenshots

- **Student:** Muhammad Noman Siddiqui (`CSC-23F-091`)
- **Course Instructor:** Sir Hasan Soomro

## Task 1 — Browser Screenshots of 3 Websites (`task_1_three_websites_screenshots.py`)

Navigates to Wikipedia, Python.org, and DemoQA and saves a browser screenshot for each.

![Task 1 Terminal Output](./Output/screenshots/task_1_terminal_output.png)
![Wikipedia Screenshot](./Output/screenshots/site_1_wikipedia.png)
![Python.org Screenshot](./Output/screenshots/site_2_python.png)
![DemoQA Screenshot](./Output/screenshots/site_3_demoqa.png)

## Task 2 — Header Section Element Screenshot (`task_2_header_element_screenshot.py`)

Locates the `<header>` element on `https://www.python.org` and saves an element-only screenshot via `header.screenshot(...)`.

![Task 2 Terminal Output](./Output/screenshots/task_2_terminal_output.png)
![Header Element Screenshot](./Output/screenshots/header_element.png)

## Task 3 — Automatic Timestamped Screenshot on Test Failure (`task_3_failure_screenshot_unittest.py`)

Uses `unittest.TestCase` with a passing control test and an intentional assertion failure that automatically captures a timestamped PNG screenshot before re-raising `AssertionError`.

![Task 3 Terminal Output](./Output/screenshots/task_3_terminal_output.png)
![Timestamped Failure Screenshot](./Output/screenshots/failure_test_intentional_title_mismatch_saves_screenshot_20261210_134729.png)
