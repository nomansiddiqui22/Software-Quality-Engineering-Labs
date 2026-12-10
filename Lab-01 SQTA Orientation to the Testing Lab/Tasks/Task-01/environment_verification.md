# Lab 01 — Task 01: Environment Verification

- **Student:** Muhammad Noman Siddiqui (`CSC-23F-091`, Section `CS7B`)
- **Course:** SEN 305 — Software Testing and Quality Assurance
- **Lab Instructor:** Hassan Raza
- **Application Under Test (AUT):** `https://www.saucedemo.com/`
- **Date:** 16 October 2026

## Verification Steps & Findings
1. Opened `https://www.saucedemo.com/` in Google Chrome.
2. Confirmed the **Swag Labs** login page loaded cleanly with Username input, Password input, and Login button visible.
3. Identified the demo accounts listed on the login page:
   - `standard_user` (normal successful flow)
   - `locked_out_user` (negative / access-control scenario)
   - `problem_user` (intentional UI-behavior testing)
   - `performance_glitch_user` (response-time observation)
   - `error_user`, `visual_user`
   - Shared password for all users: `secret_sauce`
4. Captured live environment verification evidence.

![SauceDemo Login Page Loaded](../../Output/screenshots/task-01-saucedemo-login-loaded.png)
