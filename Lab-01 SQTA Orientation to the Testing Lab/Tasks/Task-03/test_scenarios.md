# Lab 01 — Task 03: Test Scenarios (Login Module)

| ID | Scenario / Condition | Category | Expected Behavior |
| :--- | :--- | :--- | :--- |
| `TS_LOGIN_01` | Valid credentials (`standard_user` / `secret_sauce`) | Positive | User is redirected to the Products page |
| `TS_LOGIN_02` | Invalid username, valid password | Negative | Login rejected with error banner |
| `TS_LOGIN_03` | Valid username, invalid password | Negative | Login rejected with error banner |
| `TS_LOGIN_04` | Both username and password blank | Boundary | Error: `Epic sadface: Username is required` |
| `TS_LOGIN_05` | Username blank, valid password | Boundary | Error: `Epic sadface: Username is required` |
| `TS_LOGIN_06` | Password blank, valid username | Boundary | Error: `Epic sadface: Password is required` |
| `TS_LOGIN_07` | `locked_out_user` access attempt | Negative | Access rejected; locked-out error shown |
| `TS_LOGIN_08` | Password masking / basic usability | Usability / Security | Password characters shown as dots/bullets, never plain text |
