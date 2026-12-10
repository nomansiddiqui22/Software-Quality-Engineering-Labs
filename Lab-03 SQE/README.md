# Lab 03 — Interacting with Form Elements

- **Student:** Muhammad Noman Siddiqui (`CSC-23F-091`)
- **Course Instructor:** Sir Hasan Soomro
- **Target Pages:** `https://demoqa.com/automation-practice-form`, `https://demoqa.com/select-menu`

## Exercise 3 — Registration Form Basics (`exercise_3_registration_form.py`)

Fills First Name, Last Name, Email, Gender (Male), and Mobile Number on DemoQA and verifies every entered value before closing the browser.

![Exercise 3 Terminal Output](./Output/screenshots/exercise_3_terminal_output.png)
![Exercise 3 Browser Screenshot](./Output/screenshots/exercise_3_registration_form.png)

## Exercise 4 — Checkbox State Verification (`exercise_4_checkbox_verification.py`)

Records the initial `is_selected()` state of the Sports checkbox, clicks it to verify toggling, and clicks it again to verify it returns to its original state.

![Exercise 4 Terminal Output](./Output/screenshots/exercise_4_terminal_output.png)
![Exercise 4 Browser Screenshot](./Output/screenshots/exercise_4_checkbox_checked.png)

## Exercise 5 — Radio Button Selection (`exercise_5_radio_button_selection.py`)

Selects `Male`, verifies its state, then selects `Female` and verifies that only one radio button in the gender group remains selected.

![Exercise 5 Terminal Output](./Output/screenshots/exercise_5_terminal_output.png)
![Exercise 5 Browser Screenshot](./Output/screenshots/exercise_5_radio_button_selection.png)

## Exercise 6 — Dropdown Selection (`exercise_6_dropdown_selection.py`)

Uses Selenium's `Select` class on DemoQA's standard HTML `<select>` (`#oldSelectMenu`) to select by visible text, index, and value.

![Exercise 6 Terminal Output](./Output/screenshots/exercise_6_terminal_output.png)
![Exercise 6 Browser Screenshot](./Output/screenshots/exercise_6_dropdown_selection.png)
