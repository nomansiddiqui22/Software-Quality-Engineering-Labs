# Lab 01 — Task 04: Formal Test Cases & Execution Results

| TC ID | Scenario / Objective | Precondition | Steps | Test Data | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `TC_LOGIN_001` | Valid login | Login page open | 1. Enter username 2. Enter password 3. Click Login | `standard_user` / `secret_sauce` | Products page is displayed | Products page is shown/displayed | **PASS** |
| `TC_LOGIN_002` | Invalid username | Login page open | 1. Enter username 2. Enter password 3. Click Login | `wrong_user` / `secret_sauce` | Login rejected; banner: `Epic sadface: Username and password do not match any user in this service` | `Epic sadface: Username and password do not match any user in this service` | **PASS** |
| `TC_LOGIN_003` | Invalid password | Login page open | 1. Enter username 2. Enter password 3. Click Login | `standard_user` / `wrong_pass` | Login rejected; banner: `Epic sadface: Username and password do not match any user in this service` | `Epic sadface: Username and password do not match any user in this service` | **PASS** |
| `TC_LOGIN_004` | Both fields blank | Login page open | 1. Leave username empty 2. Leave password empty 3. Click Login | `(blank)` / `(blank)` | Login rejected; banner: `Epic sadface: Username is required` | `Epic sadface: Username is required` | **PASS** |
| `TC_LOGIN_005` | Username blank, valid password | Login page open | 1. Leave username empty 2. Enter password 3. Click Login | `(blank)` / `secret_sauce` | Login rejected; banner: `Epic sadface: Username is required` | `Epic sadface: Username is required` | **PASS** |
| `TC_LOGIN_006` | Password blank, valid username | Login page open | 1. Enter username 2. Leave password empty 3. Click Login | `standard_user` / `(blank)` | Login rejected; banner: `Epic sadface: Password is required` | `Epic sadface: Password is required` | **PASS** |
| `TC_LOGIN_007` | `locked_out_user` rejected | Login page open | 1. Enter username 2. Enter password 3. Click Login | `locked_out_user` / `secret_sauce` | Login rejected; banner: `Epic sadface: Sorry, this user has been locked out.` | `Epic sadface: Sorry, this user has been locked out.` | **PASS** |
| `TC_LOGIN_008` | Password masking | Login page open | 1. Enter username 2. Type password in password field 3. Observe field | `standard_user` / `secret_sauce` | Typed password is displayed as dots/bullets, never plain text | Bullets shown | **PASS** |

## Execution Summary
- **Total Executed:** 8 | **Passed:** 8 | **Failed:** 0 | **Blocked:** 0
- **Pass %:** `(8 ÷ 8) × 100 = 100%`
- **Unexpected Behavior:** None observed; all actual results matched expected results.
