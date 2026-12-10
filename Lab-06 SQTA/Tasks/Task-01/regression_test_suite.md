# Lab 06 SQTA — Task 01: Prioritized Regression Test Suite

Consolidated from Labs 01–05 across **SauceDemo** and **ParaBank**:

| TC ID | Feature / Module | Priority | Included / Excluded | Reasoning |
| :--- | :--- | :--- | :--- | :--- |
| `TC_LOGIN_001` | SauceDemo — Valid login (`standard_user`) | **High** | Included | Core entry point; every downstream product, cart, and checkout flow depends on authentication. |
| `TC_LOGIN_007` | SauceDemo — `locked_out_user` rejection | **Medium** | Included | Security/access-control guardrail; low change frequency but high impact if broken. |
| `TC_CART_002` | SauceDemo — Add multiple items & verify prices | **High** | Included | Business-critical e-commerce path involving cart state and price totals. |
| `TC_CHK_005` | SauceDemo — Checkout order total arithmetic (`$43.18`) | **High** | Included | Directly validates financial subtotal + tax calculation before order confirmation. |
| `TC_PB_OPEN_01` | ParaBank — Open New Account (valid & negative deposit check) | **High** | Included | Recently changed area with high financial-integrity risk (`BUG-EX-01` negative deposit). |
| `TC_PB_LOAN_01` | ParaBank — Request Loan (down-payment boundary rule) | **High** | Included | Core lending logic (`REQ-LOAN-01`) sharing account-balance checks with account/transfer modules. |
| `TC_PB_PROF_01` | ParaBank — Update Contact Info validation (`BUG-PB-01`) | **Medium** | Included | High defect-history area uncovered during Lab 05 exploratory testing (phone/zip/HTML validation). |
| `BUG_001` (`problem_user`) | SauceDemo — `problem_user` identical product images | **Low** | Excluded (Full Regression only) | Known cosmetic/seeded UI issue already logged; excluded from partial regression to save cycle time. |
