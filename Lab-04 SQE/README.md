# Lab 04 — Handling Alerts & Pop-ups

- **Student:** Muhammad Noman Siddiqui (`CSC-23F-091`)
- **Course Instructor:** Sir Hasan Soomro
- **Target Page:** `https://demoqa.com/alerts`

## Task 1 — Handle All Three Alert Types (`task_1_all_alerts.py`)

Triggers and handles the simple alert, confirmation dialog, and prompt dialog using `driver.switch_to.alert` after waiting for `EC.alert_is_present()`.

![Task 1 Terminal Output](./Output/screenshots/task_1_terminal_output.png)
![Task 1 Browser Screenshot](./Output/screenshots/task_1_all_alerts.png)

## Task 2 — Dismiss Confirm Dialog & Capture Result (`task_2_confirm_dismiss.py`)

Dismisses the confirmation dialog with `alert.dismiss()` and verifies the resulting page message (`You selected Cancel`).

![Task 2 Terminal Output](./Output/screenshots/task_2_terminal_output.png)
![Task 2 Browser Screenshot](./Output/screenshots/task_2_confirm_dismiss.png)

## Task 3 — Prompt Dialog with Student Name (`task_3_prompt_name.py`)

Enters `Muhammad Noman Siddiqui` into the prompt dialog, accepts it, and asserts that the name appears in `#promptResult`.

![Task 3 Terminal Output](./Output/screenshots/task_3_terminal_output.png)
![Task 3 Browser Screenshot](./Output/screenshots/task_3_prompt_name.png)
