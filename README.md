# Software-Quality-Engineering-Labs

Complete lab submissions for **Software Testing & Quality Assurance (STQA / SQE)** organized per official instructor guidelines.

| Field | Details |
| :--- | :--- |
| **Student Name** | Muhammad Noman Siddiqui |
| **Registration / Roll No.** | CSC-23F-091 |
| **Section** | CS7B (7th Semester BSCS — SMIU) |
| **Email** | nomantahasiddiqui@gmail.com |
| **Course Instructor** | Sir Hasan Soomro |
| **Lab Instructor** | Hassan Raza (`@Hassan-Raza0`) |

## Repository Structure

| Lab Folder | Focus Area | Tasks Included |
| :--- | :--- | :--- |
| [`Lab-01 SQTA Orientation to the Testing Lab/`](./Lab-01%20SQTA%20Orientation%20to%20the%20Testing%20Lab/) | STLC & Manual Test Case Design (SauceDemo) | `Task-01`–`Task-04`, `Challenge-Exercise` |
| [`Lab-02 SQTA Defect Life Cycle/`](./Lab-02%20SQTA%20Defect%20Life%20Cycle/) | Defect Life Cycle, Bug Reporting, Severity & Priority (SauceDemo) | `Task-01`–`Task-04`, `Challenge-Exercise` |
| [`Lab-03 SQE/`](./Lab-03%20SQE/) | Interacting with Form Elements (Selenium) | `Task-01`–`Task-04` (Exercises 3–6) |
| [`Lab-04 SQE/`](./Lab-04%20SQE/) | Handling Alerts & Pop-ups (Selenium) | `Task-01`–`Task-03` |
| [`Lab-05 SQE/`](./Lab-05%20SQE/) | Waiting Mechanisms — Implicit vs. Explicit (Selenium) | `Task-01`–`Task-02` |
| [`Lab-05 SQTA/`](./Lab-05%20SQTA/) | Exploratory Testing & SBTM (ParaBank) | `Task-01`–`Task-03`, `Challenge-Exercise` |
| [`Lab-06 SQE/`](./Lab-06%20SQE/) | Taking Screenshots & Failure Evidence (Selenium) | `Task-01`–`Task-03` |
| [`Lab-06 SQTA/`](./Lab-06%20SQTA/) | Regression Testing, Test Closure & UAT Sign-off | `Task-01`–`Task-03`, `Challenge-Exercise`, `Mini-Exercise-UAT` |
| [`Lab-07 SQE/`](./Lab-07%20SQE/) | Form Validation using Selenium | `Task-01`–`Task-03` (Tasks 19–21) |

## Setup & Running Selenium Scripts

```bash
pip install -r requirements.txt
python "Lab-03 SQE/Tasks/Task-01/exercise_3_registration_form.py"
```

*(Set `HEADLESS=1` to run headless; scripts automatically save browser screenshots to their lab's `Output/screenshots/` folder.)*
