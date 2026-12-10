# Lab 02 — Challenge Exercise: Checkout Flow (`REQ-CHECKOUT-01`)

Tested as `standard_user` / `secret_sauce` across the full checkout flow (`Cart → Checkout Info → Overview → Finish`).

## Test Conditions Executed
1. **Empty First Name (Last Name `Siddiqui`, Postal Code `75090`):** Blocked with `Error: First Name is required`.
   ![Empty First Name](../../Output/screenshots/challenge-checkout-empty-firstname.png)
2. **Empty Last Name (First Name `Muhammad Noman`, Postal Code `75090`):** Blocked with `Error: Last Name is required`.
   ![Empty Last Name](../../Output/screenshots/challenge-checkout-empty-lastname.png)
3. **Empty Postal Code (First Name `Muhammad Noman`, Last Name `Siddiqui`):** Blocked with `Error: Postal Code is required`.
   ![Empty Postal Code](../../Output/screenshots/challenge-checkout-empty-postalcode.png)
4. **Alphanumeric / Invalid Postal Code (`098abc123`):** Accepted without format validation and proceeded to Checkout Overview (**Defect `BUG_CHK_01`**).
5. **Order Summary Total Verification:** Sauce Labs Backpack (`$29.99`) + Sauce Labs Bike Light (`$9.99`) = `$39.98` + Tax (`$3.20`) = **`$43.18`** — confirmed exact arithmetic match!
   ![Checkout Overview Total & Alphanumeric Postal](../../Output/screenshots/challenge-checkout-overview-alphanumeric-postal-and-total.png)
6. **Browser Back Button Persistence:** Navigating back from checkout to Products preserves cart badge (`2`) and item states consistently.
   ![Back Button Persistence](../../Output/screenshots/challenge-checkout-back-button-persistence.png)

## Challenge Exercise Defects Logged
| Bug ID | Title | Severity | Priority | Observation |
| :--- | :--- | :--- | :--- | :--- |
| `BUG_CHK_01` | Postal Code field accepts non-numeric / special characters (`098abc123`) | Minor | Medium | Checkout advances to Overview without validating postal code format. |
| `BUG_CHK_02` | First Name and Last Name accept arbitrary symbols / excessive lengths | Minor | Low | No character-type or max-length constraint enforced on shipping name fields. |
| `BUG_CHK_03` | Checkout allows completing an order with an empty cart when navigated directly | Major | Medium | Direct navigation to `/checkout-step-one.html` with 0 items still permits order completion (`$0.00`). |
