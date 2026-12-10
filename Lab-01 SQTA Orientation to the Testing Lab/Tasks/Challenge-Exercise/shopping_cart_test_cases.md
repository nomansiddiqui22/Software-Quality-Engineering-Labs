# Lab 01 — Challenge Exercise: Shopping Cart (`REQ-CART-01`)

**Requirement:** *"A logged-in customer shall be able to add an available product to the shopping cart, and the cart shall display the selected product correctly."*

## 8 Test Conditions
1. Add one product to the cart.
2. Add multiple products to the cart.
3. Remove a product from the cart.
4. Verify the cart count badge.
5. Verify product name and price inside the cart.
6. Change product sorting before selecting an item.
7. Navigate back to the Products page from the cart.
8. Refresh the page and observe the cart state.

## Cart Test Cases (`standard_user` / `secret_sauce`)

| TC ID | Objective | Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TC_CART_001` | Add one product | Click **Add to cart** under Sauce Labs Backpack | Cart badge shows `1` and button changes to **Remove** | Cart badge showed `1` and button changed to **Remove** | **PASS** |
| `TC_CART_002` | Add multiple products & verify name/price | Add Sauce Labs Backpack and Sauce Labs Bike Light, then open cart | Badge shows `2`; cart lists Backpack (`$29.99`) and Bike Light (`$9.99`) | Badge showed `2` and both items listed with exact names and prices | **PASS** |
| `TC_CART_003` | Remove a product | Click **Remove** on an added product | Item is removed from cart and badge count decreases | Item removed and badge count updated from `2` to `1` | **PASS** |
| `TC_CART_004` | Add product after changing sorting | Select **Price (low to high)**, add first product shown, open cart | Selected product appears in cart with matching name and price | Selected product appeared in cart with correct name and price | **PASS** |
| `TC_CART_005` | Navigate back to Products | Open cart and click **Continue Shopping** | Products page opens; badge count unchanged; added item still shows **Remove** | Products page opened with same badge count and **Remove** button intact | **PASS** |
| `TC_CART_006` | Refresh the page | Add a product and press `F5` | Cart item and badge persist after refresh | Badge and **Remove** button remained after refresh | **PASS** |

- **Cart Pass %:** `(6 ÷ 6) × 100 = 100%`

![One Item Added](../../Output/screenshots/challenge-cart-one-item.png)
![Two Items Added](../../Output/screenshots/challenge-cart-two-items.png)
![Cart Contents](../../Output/screenshots/challenge-cart-contents.png)
![Sorted Low to High](../../Output/screenshots/challenge-cart-sorted-low-to-high.png)
