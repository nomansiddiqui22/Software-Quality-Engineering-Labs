# Lab 01 — Task 02: Exploratory Walkthrough

Observations recorded while exploring `https://www.saucedemo.com/` prior to formalizing scenarios and test cases:

1. **`standard_user` / `secret_sauce` (Normal Flow):** Redirects immediately to `/inventory.html`, displaying the **Products** heading, 6 product cards with prices and **Add to cart** buttons, sorting dropdown, and cart icon.
   ![Standard User Products](../../Output/screenshots/task-02-standard-user-products.png)
2. **`locked_out_user` / `secret_sauce` (Blocked Account):** Login rejected with exact red error banner: `Epic sadface: Sorry, this user has been locked out.`
   ![Locked Out User Error](../../Output/screenshots/task-02-locked-out-user-error.png)
3. **Invalid Username/Password (`noman` / `wrongpass`):** Login rejected with exact red error banner: `Epic sadface: Username and password do not match any user in this service`
   ![Invalid Credentials Error](../../Output/screenshots/task-02-invalid-credentials-error.png)
4. **Blank Fields:** Submitting empty username and password displays `Epic sadface: Username is required`.
   ![Blank Fields Error](../../Output/screenshots/task-02-blank-fields-error.png)
5. **Password Masking:** Characters typed into the Password field are visually masked as dots/bullets (`••••••••••••`), never shown as plain text.
   ![Password Masked](../../Output/screenshots/task-02-password-masked.png)
6. **Window Resizing / Responsiveness:** Resizing the browser to a narrow viewport (`430x820`) keeps the Username, Password, and Login button centered, legible, and usable without overlapping controls.
   ![Resized Window](../../Output/screenshots/task-02-resized-window.png)
