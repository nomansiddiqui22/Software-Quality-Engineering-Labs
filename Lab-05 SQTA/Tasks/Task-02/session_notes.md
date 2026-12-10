# Lab 05 SQTA — Task 02: 45-Minute Time-Boxed Session Notes

- **Time-Box:** 45 Minutes (`19:00 – 19:45`)
- **Heuristics Applied:** Boundary & Data-Type Tours, CRUD, Interrupt Testing
- **Test Account:** Freshly registered ParaBank user (`mnoman_25736`)

| Time | Heuristic | Action Taken | Observation / Result |
| :--- | :--- | :--- | :--- |
| `0:02` | CRUD (Read) | Opened **Update Contact Info** (`updateprofile.htm`). | Pre-populated profile fields loaded (`Muhammad Noman`, `Siddiqui`, `Gulshan-e-Iqbal`, `Karachi`, `Sindh`, `75300`, `03009876543`). |
| `0:08` | Boundary | Cleared First Name, Last Name, Zip Code, and Phone Number; clicked **Update Profile**. | Showed errors for First Name, Last Name, and Zip Code (`First name is required.`, `Last name is required.`, `Zip Code is required.`), but **no error for empty Phone Number**! |
| `0:16` | Data-Type | Entered `Noman<script>1</script>` in First Name, `ABC!@#$$$` in Zip Code, and `not-a-phone-!!!` in Phone Number; submitted. | Form submitted with **no validation error** on Zip Code, Phone Number, or HTML/script characters in First Name (`BUG-PB-01`, `BUG-PB-02`). |
| `0:25` | Boundary | Tested extremely long strings (150+ characters) in Address and City fields. | Accepted without a visible max-length limit or truncation warning. |
| `0:33` | Interrupt | Edited City to `Lahore`, then pressed Browser Refresh (`F5`) before clicking **Update Profile**. | Unsaved edits were discarded cleanly without warning; original saved values reloaded. |
| `0:40` | CRUD (Update) | Restored valid details and clicked **Update Profile**, then navigated to Accounts Overview and returned. | Updated values persisted properly across navigation. |

![Update Contact Info Loaded](../../Output/screenshots/task-02-update-contact-info-loaded.png)
![Blank Fields Validation](../../Output/screenshots/task-02-update-contact-blank-fields.png)
![Invalid Data Accepted](../../Output/screenshots/task-02-update-contact-invalid-data-accepted.png)
