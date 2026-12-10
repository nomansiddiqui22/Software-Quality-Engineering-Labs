# Lab 06 SQTA — Challenge Exercise: Scoping a Real Regression Cycle (`REQ-LOAN-01`)

**Scenario:** Developers changed ParaBank's Loan Approval logic (`REQ-LOAN-01`) to adjust the down-payment percentage rule.

## 1. Request Loan Test Cases That MUST Be Re-Run
- **Exact Boundary Down-Payment Cases:** Exact minimum qualifying down-payment percentage, just below threshold (must reject), and just above threshold (must approve), because boundary conditions are most prone to off-by-one defects when a percentage formula changes.
- **Insufficient Account Balance / Over-Limit Loan Request:** Ensures the updated down-payment rule still rejects loans when the funding account lacks sufficient balance to cover the down payment.
- **Invalid / Negative / Zero Loan & Down-Payment Inputs:** Confirms input validation wasn't weakened during the logic refactor.
- **Standard Valid Loan Approval (Happy Path):** Verifies end-to-end approval status and loan account creation.

## 2. Dependent Modules to Re-Test (Even Though Not Directly Changed)
- **Accounts Overview (`overview.htm`):** Displays updated balances and newly created loan accounts; must confirm the down-payment deduction and new loan balance reconcile accurately.
- **Transfer Funds (`transfer.htm`) & Open New Account (`openaccount.htm`):** Share underlying account-balance calculation and debit/credit logic with Request Loan.
- **Find Transactions (`findtrans.htm`):** Must accurately record and display the down-payment debit transaction created during loan approval.

## 3. Regression Classification & Justification
- **Classification:** **Partial (Selective) Regression Testing**
- **Justification (per Section 2.2):** The change is localized to `REQ-LOAN-01` and its balance-sharing dependent modules rather than a full platform rewrite or major release (where *Full Regression* would be required), yet it impacts more than a single bug fix (making *Unit/Confirmation Regression* insufficient). Partial Regression balances execution cost against financial risk by targeting Request Loan plus its directly coupled balance/transaction modules.
