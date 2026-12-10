# Lab 06 SQTA — Task 02: Cumulative Test Summary Report (Labs 01–05)

| Field | Entry |
| :--- | :--- |
| **Project / Application** | SauceDemo (`saucedemo.com`) & ParaBank (`parabank.parasoft.com`) — STQA Semester Labs 01–05 |
| **Test Period** | 16 October 2026 to 10 December 2026 |
| **Features Tested** | SauceDemo Login (positive/negative/boundary), Shopping Cart, Sorting, Checkout Flow, `problem_user` & `performance_glitch_user` defect hunting; ParaBank Registration, Update Contact Info, Find Transactions, and Open New Account / Loan regression scope. |
| **Features NOT Tested (and why)** | Load/stress testing under concurrent traffic and payment-gateway integration (out of scope for manual functional/exploratory labs; demo apps use mock payment data). |
| **Total Test Cases Executed** | **20 scripted test cases** (Lab 01: 8 Login + 6 Cart; Lab 02: 6 Checkout scenarios) + **2 exploratory SBTM sessions** (Lab 05: 45-min Update Contact Info + 20-min Find Transactions) |
| **Passed / Failed / Blocked** | **Passed:** 18 \| **Failed:** 2 (Checkout alphanumeric postal code validation, ParaBank validation gaps) \| **Blocked:** 0 *(Lab 01 standalone Pass % = 100%, 14/14)* |
| **Defects Found / Fixed / Still Open** | **Found:** 16 total (Lab 02: 8 core + 3 checkout; Lab 05: 5 ParaBank) \| **Fixed & Closed (simulated):** 1 (`BUG_003`) \| **Still Open:** 15 (including 2 Critical under `problem_user` and 3 Major on ParaBank) |
| **Overall Quality Assessment** | Core happy-path workflows on SauceDemo (`standard_user`) are stable and pass 100%, but seeded `problem_user` flows contain critical purchase blockers and ParaBank lacks essential input/date/amount validation. |
| **Recommendation** | **Conditional Release / Hold** — Safe for `standard_user` demo flows, but **Hold** for production until Critical checkout/cart defects (`BUG_003`, `BUG_005`) and Major financial/validation defects (`BUG-PB-01`, `BUG-PB-04`) are resolved and retested. |
