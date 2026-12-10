# Lab 02 — Task 02: Exploratory Bug Hunting Observations

## 1. `problem_user` Observations
- **Identical Product Images:** Every product on the Products page displays the same image regardless of product name.
- **Broken Add to Cart / Remove Buttons:** Only 3 of the 6 **Add to cart** buttons work (`Backpack`, `Bike Light`, `Onesie`); the remaining products (`Bolt T-Shirt`, `Fleece Jacket`, `Test.allTheThings() T-Shirt`) cannot be added. Furthermore, clicking **Remove** on an added item fails to remove it or decrement the cart badge.
- **Wrong Product Detail Routing & `ITEM NOT FOUND` (`$-1`):** Clicking a product title redirects to a different product's detail page. Clicking **Sauce Labs Fleece Jacket** opens an `ITEM NOT FOUND` page displaying a negative price (`$-1`).
  ![Item Not Found Negative Price](../../Output/screenshots/task-02-problem-user-item-not-found.png)
- **Sorting Dropdown Non-Functional:** Selecting `Name (Z to A)`, `Price (low to high)`, or `Price (high to low)` has no effect—the sort order remains stuck on `Name (A to Z)`.
  ![Sorting Broken](../../Output/screenshots/task-02-problem-user-sorting-broken.png)
- **Checkout Last Name Field Bug:** On Checkout Step One, characters typed into **Last Name** overwrite the **First Name** field while **Last Name** stays blank, blocking checkout with `Error: Last Name is required`.
  ![Checkout Last Name Bug](../../Output/screenshots/task-02-problem-user-checkout-lastname-bug.png)

## 2. `performance_glitch_user` Load-Time Observation
- Measured live login-to-Products load time:
  - `standard_user`: **0.26 seconds**
  - `performance_glitch_user`: **5.28 seconds** (~5 seconds slower than baseline)
  ![Performance Glitch User](../../Output/screenshots/task-02-performance-glitch-user-loaded.png)
