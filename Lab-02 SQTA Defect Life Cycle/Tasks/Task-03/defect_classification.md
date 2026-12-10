# Lab 02 — Task 03: Defect Classification (Severity & Priority)

| ID | Observation / Condition | Severity | Priority | Justification |
| :--- | :--- | :--- | :--- | :--- |
| `DEF_01` | All products show the same image on Products page (`problem_user`) | Major | Medium | Visually breaks catalog accuracy for all products, though checkout is still reachable. |
| `DEF_02` | Sorting by Name / Price does not change product order (`problem_user`) | Major | Medium | Core catalog browsing feature is non-functional, though items remain visible. |
| `DEF_03` | Some products cannot be added to the cart (`problem_user`) | Critical | High | Directly blocks revenue-generating purchase flow for affected products. |
| `DEF_04` | Remove button does not work for added items (`problem_user`) | Major | High | Prevents users from correcting cart mistakes before paying. |
| `DEF_05` | Checkout: typing in Last Name overwrites First Name; Last Name stays empty (`problem_user`) | Critical | High | Completely blocks order completion at checkout. |
| `DEF_06` | Clicking a product opens a different product's detail page (`problem_user`) | Major | Medium | Displays misleading product details and prices, causing wrong purchases. |
| `DEF_07` | Products page loads ~5s slower after login (`performance_glitch_user`) | Minor | Medium | Functionality still succeeds, but noticeable latency degrades user experience. |
| `DEF_08` | Sauce Labs Fleece Jacket detail page shows `ITEM NOT FOUND` with price `$-1` (`problem_user`) | Major | Medium | Product detail page is broken and exposes invalid negative pricing data. |
