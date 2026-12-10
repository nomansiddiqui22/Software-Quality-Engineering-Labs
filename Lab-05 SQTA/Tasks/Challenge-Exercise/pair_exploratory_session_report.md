# Lab 05 SQTA — Challenge Exercise: Pair Exploratory Testing (`Find Transactions`)

| Field | Entry |
| :--- | :--- |
| **Charter** | Explore ParaBank's **Find Transactions** (`findtrans.htm`) with Boundary & Data-Type Tours to discover input validation and search-handling defects across ID, Date, Date Range, and Amount searches. |
| **Pair Partners** | **Partner A:** Muhammad Noman Siddiqui (`CSC-23F-091`) — Driver (0–10 min), Navigator (10–20 min)<br>**Partner B:** Classmate Pair Partner — Navigator (0–10 min), Driver (10–20 min) |
| **Time-Box** | 20 Minutes (Role swap at 10-minute mark) |
| **Areas Covered** | Find by Transaction ID, Find by Date, Find by Date Range, Find by Amount on `findtrans.htm`. |

## Session Findings & Role Attribution
- **[0:04 — Found by Muhammad Noman Siddiqui (Driver)]:** Entering alphabetical input (`abc`) in **Find by Amount** properly triggered `Invalid amount` validation.
  ![Invalid Amount Validation](../../Output/screenshots/challenge-find-transactions-invalid-amount.png)
- **[0:12 — Found by Partner B (Driver) / Observed by Muhammad Noman Siddiqui (Navigator)]:** Entering an impossible calendar date (`99-99-9999`) in **Find by Date** did **not** display any client-side or server-side invalid-date error (`BUG-PB-04`).
  ![Invalid Date Not Rejected](../../Output/screenshots/challenge-find-transactions-invalid-date.png)
- **[0:17 — Found by Muhammad Noman Siddiqui (Navigator)]:** Submitting **Find by Date Range** with a `From` date later than the `To` date produces no chronological range-validation message (`BUG-PB-05`).

## Bugs Found (Pair Session)
| Bug ID | Found By | Description | Severity | Priority | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `BUG-PB-04` | Pair (Partner B driving, Muhammad Noman Siddiqui navigating) | **Find by Date** accepts impossible calendar dates (`99-99-9999`) without displaying a date-format or bounds validation error. | Major | Medium | New |
| `BUG-PB-05` | Muhammad Noman Siddiqui (Navigator) | **Find by Date Range** does not warn the user when the start date is later than the end date. | Minor | Low | New |

![Find Transactions Loaded](../../Output/screenshots/challenge-find-transactions-loaded.png)
