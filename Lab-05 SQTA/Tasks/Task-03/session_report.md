# Lab 05 SQTA — Task 03: SBTM Session Report (`Update Contact Info`)

| Field | Entry |
| :--- | :--- |
| **Charter** | Explore ParaBank's Update Contact Info with Boundary/Data-Type Tours and Interrupt Testing to discover validation gaps, sanitization flaws, and persistence issues. |
| **Tester Name / Roll No.** | Muhammad Noman Siddiqui / `CSC-23F-091` |
| **Start Time / End Time** | `19:00` – `19:45` (45 minutes, uninterrupted) |
| **Areas Covered** | All 7 editable profile fields (First Name, Last Name, Address, City, State, Zip Code, Phone Number), blank submissions, special/HTML characters, non-numeric phone/zip, long strings, and refresh interruption. |
| **Bugs Found** | `BUG-PB-01` (Major / High), `BUG-PB-02` (Major / Medium), `BUG-PB-03` (Minor / Low) — detailed below. |
| **Questions Raised for the Team** | 1. Is Phone Number intentionally optional on profile updates even though it is collected during registration? 2. What are the exact allowed formats and max lengths for international Zip Codes and Phone Numbers? |
| **Coverage Gaps** | Did not test concurrent edits from two browser sessions or automated screen-reader accessibility. |

## Bugs Found During Session

| Bug ID | Title | Steps to Reproduce | Expected Result | Actual Result | Severity | Priority | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BUG-PB-01` | Update Contact Info accepts non-numeric/special characters in Phone Number and Zip Code | 1. Open `updateprofile.htm` 2. Enter `ABC!@#$$$` in Zip Code and `not-a-phone-!!!` in Phone Number 3. Click **Update Profile** | Validation error rejects invalid phone and postal formats | Form submits without format validation errors | Major | High | New |
| `BUG-PB-02` | Profile Name field accepts raw HTML/script-like tags (`<script>1</script>`) | 1. Open `updateprofile.htm` 2. Enter `Noman<script>1</script>` in First Name 3. Click **Update Profile** | Input rejected or sanitized with validation feedback | Submitted without input-character validation | Major | Medium | New |
| `BUG-PB-03` | Phone Number allows blank update with no required-field validation | 1. Open `updateprofile.htm` 2. Clear Phone Number while keeping other fields filled 3. Click **Update Profile** | Consistent validation rule or clear optional indicator | Phone Number cleared silently without warning | Minor | Low | New |
