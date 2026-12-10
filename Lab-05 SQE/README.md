# Lab 05 — Waiting Mechanisms (Basic)

- **Student:** Muhammad Noman Siddiqui (`CSC-23F-091`)
- **Course Instructor:** Sir Hasan Soomro
- **Target Page:** `https://demoqa.com/dynamic-properties`

## Task 1 — Explicit Waits on Dynamic Properties (`task_1_explicit_waits.py`)

Uses `WebDriverWait` with Expected Conditions (`element_to_be_clickable` and a custom class check) to interact with `#enableAfter`, `#colorChange`, and `#visibleAfter`.

![Task 1 Terminal Output](./Output/screenshots/task_1_terminal_output.png)
![Task 1 Browser Screenshot](./Output/screenshots/task_1_explicit_waits.png)

## Task 2 — Implicit Wait vs. Explicit Wait Comparison (`task_2_wait_comparison.py`)

Benchmarks implicit wait (10s global) and explicit wait (15s `WebDriverWait`) in separate browser sessions so their timings do not interfere.

![Task 2 Terminal Output](./Output/screenshots/task_2_terminal_output.png)

### Observed Behavior Comparison

| Aspect | Implicit Wait (`10s`) | Explicit Wait (`WebDriverWait 15s`) |
| :--- | :--- | :--- |
| **`#enableAfter` (already in DOM, disabled 5s)** | Returned in **0.025s** while still disabled (`enabled=False`) because implicit wait only checks DOM presence. | Waited **5.026s** until the button was both visible and enabled (`enabled=True`), safe to click. |
| **`#visibleAfter` (injected after 5s)** | Polled DOM for **4.990s** until the element appeared. | Confirmed visibility in **0.018s** (immediately after `#enableAfter` finished its 5s delay). |
| **Recommendation** | Useful only for simple DOM-presence delays; risks `ElementNotInteractableException` on disabled/hidden controls. | Preferred for dynamic UIs because it targets exact readiness conditions (`element_to_be_clickable`, `visibility_of_element_located`). |
