# Lab-07 SQE — Form Validation using Selenium

- **Student:** Muhammad Noman Siddiqui (`CSC-23F-091`)
- **Course Instructor:** Sir Hasan Soomro | **Lab Instructor:** Hassan Raza
- **Targets:** `https://demoqa.com/automation-practice-form` & local `registration_form.html`

## Task-01 (Lab Task 19) — Empty Required Fields Validation (`Tasks/Task-01/task_19_empty_required_fields.py`)
Submits the DemoQA form with all required fields empty, confirming blocked submission, red error borders (`rgb(220, 53, 69)`), and HTML5 `validationMessage` values.

![Task 19 Terminal Output](./Output/screenshots/task_19_terminal_output.png)
![Task 19 Browser Screenshot](./Output/screenshots/task_19_empty_required_fields.png)

## Task-02 (Lab Task 20) — Phone Number Alphabetical Rejection (`Tasks/Task-02/task_20_phone_validation.py`)
Verifies `#userNumber` rejects alphabetical inputs (`patternMismatch=True`, `rgb(220, 53, 69)`) and accepts a valid 10-digit numeric phone number (`rgb(25, 135, 84)`).

![Task 20 Terminal Output](./Output/screenshots/task_20_terminal_output.png)
![Task 20 Browser Screenshot](./Output/screenshots/task_20_phone_validation.png)

## Task-03 (Lab Task 21) — Password Confirmation Validation (`Tasks/Task-03/task_21_password_confirmation.py`)
Tests mismatched passwords against the local registration form (`Tasks/Task-03/registration_form.html`), verifying the mismatch error message (`Passwords do not match. Please re-enter the same password.`), red border highlight (`rgb(220, 53, 69)`), and blocked submission, followed by a matching-password positive control (`rgb(25, 135, 84)`).

![Task 21 Terminal Output](./Output/screenshots/task_21_terminal_output.png)
![Task 21 Browser Screenshot](./Output/screenshots/task_21_password_mismatch.png)
