# Lab 02 — Task 04: Formal Defect Reports & Life Cycle Simulation

## Formal Defect Log (`BUG_001` – `BUG_008`)

| Bug ID | Title / Scenario | Preconditions | Steps to Reproduce | Expected Result | Actual Result | Severity | Priority | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BUG_001` | Product images mismatch product names | Logged in as `problem_user` | 1. Login as `problem_user`/`secret_sauce` 2. Open Products page 3. Compare thumbnail vs. name | Each product displays its own unique product image | All 6 products show the identical placeholder/dog image | Major | Medium | Open |
| `BUG_002` | Sorting has no effect on Products page | Logged in as `problem_user` | 1. Login as `problem_user` 2. Open Products page 3. Select `Name (Z to A)` and `Price (low to high)` | Products reorder according to the selected sort option | Product order does not change; stays `Name (A to Z)` | Major | Medium | New |
| `BUG_003` | Some products cannot be added to the cart | Logged in as `problem_user` | 1. Login as `problem_user` 2. Open Products page 3. Click **Add to cart** on Sauce Labs Bolt T-Shirt | Item is added, cart badge increments, button changes to **Remove** | Button and badge do not update; item is not added | Critical | High | Closed *(simulated)* |
| `BUG_004` | Remove button does not remove added items | Logged in as `problem_user`; Backpack in cart | 1. Login as `problem_user` 2. Add Sauce Labs Backpack 3. Click **Remove** on the same product | Item is removed, badge decrements, button returns to **Add to cart** | Button stays **Remove** and cart badge count does not decrease | Major | High | New |
| `BUG_005` | Last Name input overwrites First Name at checkout | Logged in as `problem_user`; item in cart | 1. Open Cart and click **Checkout** 2. Type into **Last Name** 3. Click **Continue** | Last Name stores typed value and checkout advances | Typed text overwrites First Name; Last Name stays empty (`Error: Last Name is required`) | Critical | High | New |
| `BUG_006` | Clicking a product opens a different product's detail page | Logged in as `problem_user` | 1. Open Products page 2. Click **Sauce Labs Bolt T-Shirt** | Detail page for Sauce Labs Bolt T-Shirt opens | A different product's detail page is displayed | Major | Medium | New |
| `BUG_007` | Products page loads slowly (~5s delay) after login | Account `performance_glitch_user` | 1. Login as `performance_glitch_user`/`secret_sauce` 2. Measure load time (`5.28s`) 3. Compare with `standard_user` (`0.26s`) | Products page loads within ~1 second like `standard_user` | Page takes ~5.28 seconds to appear after login | Minor | Medium | Open |
| `BUG_008` | Fleece Jacket detail page shows `ITEM NOT FOUND` with `$-1` | Logged in as `problem_user` | 1. Open Products page 2. Click **Sauce Labs Fleece Jacket** | Fleece Jacket detail page with name and `$49.99` price opens | Displays `ITEM NOT FOUND` and negative price `$-1` | Major | Medium | New |

## Defect Logging & Life Cycle Simulation
### Peer Triage Decisions
- **`BUG_001` → Open:** Reproducible immediately on the Products screen with screenshot evidence attached.
- **`BUG_003` → Open:** Steps are exact and the failure directly blocks the purchase flow.
- **`BUG_007` → Open:** Valid performance defect with measured ~5.28s load delay vs. 0.26s baseline, medium business urgency.

### Full Life Cycle Simulation (`BUG_003`)
- **Fixed (Developer Comment):** Corrected the click handler binding so every product card's **Add to cart** button adds its product and increments the cart badge.
- **Retest Result:** Re-executed the original reproduction steps; all **Add to cart** buttons now add their items and update the badge accurately.
- **Final Status:** **Closed**.

### Defect Metrics
- **Total Defects Logged:** `8`
- **Major or Critical Defects:** `7` (`2 Critical + 5 Major`)
- **Major / Critical Percentage:** `(7 ÷ 8) × 100 = 87.5%`
