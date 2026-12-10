# Lab 05 SQTA — Task 01: Exploratory Test Charter (`Update Contact Info`)

- **Student:** Muhammad Noman Siddiqui (`CSC-23F-091`, Section `CS7B`)
- **Lab Instructor:** Hassan Raza
- **AUT:** `https://parabank.parasoft.com/parabank/updateprofile.htm`

| Charter Field | Entry |
| :--- | :--- |
| **Explore** | ParaBank's **Update Contact Info** (`updateprofile.htm`) profile management screen |
| **With** | Boundary & Data-Type Tours (blank fields, special/HTML characters, non-numeric phone/zip, long strings) and Interrupt Testing (page refresh / back navigation mid-update) |
| **To Discover** | Missing client-side and server-side validation rules, data sanitization gaps, and inconsistent persistence behavior |

![ParaBank Account Registered](../../Output/screenshots/task-01-parabank-account-registered.png)
