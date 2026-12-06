

# Case 2 - Test Cases

## TC-ORD-001: Insufficient Stock

**Precondition:** Only 2 apples are available.

**Test Data:**
- Product: Apple
- Available stock: 2
- Requested quantity: 5

**Steps:**
1. Select apples.
2. Set quantity to 5.
3. Attempt to place the order.

**Expected Result:**
- The system informs the customer that stock is insufficient.
- The customer can amend the quantity.
- The order is not confirmed.

**Actual Result:** Not tested yet.

**Status:** Not Run

---

## TC-PAY-001: Payment Declined

**Precondition:** The customer has a valid order ready for payment.

**Test Data:**
- Payment result: Declined

**Steps:**
1. Create an order with available products.
2. Proceed to checkout.
3. Use the test payment service to simulate a declined payment.
4. Check the system response.

**Expected Result:**
- The customer is informed that payment was declined.
- The customer can retry payment.
- The order is not marked as successfully paid.

**Actual Result:** Not tested yet.

**Status:** Not Run

---

## TC-PAY-002: Calculate 5% Marketplace Commission

**Precondition:** An order has been successfully paid.

**Test Data:**
- Order total: £100
- Commission rate: 5%

**Steps:**
1. Create a paid order with a total of £100.
2. Calculate the marketplace commission.
3. Check the commission and producer amount.

**Expected Result:**
- Marketplace commission is £5.
- Producer amount is £95, assuming no other fees.

**Actual Result:** Not tested yet.

**Status:** Not Run

# Sprint 3 – BPMN Script Task Test Cases

## 1. Check Product Stock and Availability

**Purpose:** Verify that the system correctly checks whether a product exists, is active, and has enough stock for the requested quantity.

### TC-STOCK-001: Stock Sufficient

- **Input:**
  - Product ID: `PRODUCT001`
  - Requested quantity: `2`
  - Available stock: `10`
  - Active: `true`
- **Expected Result:** `stockAvailable = true`
- **Actual Result:** `stockAvailable = true`
- **Status:** PASS

### TC-STOCK-002: Insufficient Stock

- **Input:**
  - Product ID: `PRODUCT001`
  - Requested quantity: `15`
  - Available stock: `10`
  - Active: `true`
- **Expected Result:** `stockAvailable = false`
- **Actual Result:** `stockAvailable = false`
- **Status:** PASS

### TC-STOCK-003: Inactive Product

- **Input:**
  - Product ID: `PRODUCT001`
  - Requested quantity: `2`
  - Available stock: `10`
  - Active: `false`
- **Expected Result:** `stockAvailable = false`
- **Actual Result:** `stockAvailable = false`
- **Status:** PASS

### TC-STOCK-004: Product Not Found

- **Input:**
  - Product ID: `PRODUCT999`
  - Product does not exist in the inventory.
- **Expected Result:** `stockAvailable = false`
- **Actual Result:** `stockAvailable = false`
- **Status:** PASS

---

## 2. Check Expiry Dates

**Purpose:** Verify that the system checks whether the product's best-before date is on or after the requested fulfilment date.

### TC-DATE-001: Valid Best-Before Date

- **Input:**
  - Best-before date: `2026-12-20`
  - Requested fulfilment date: `2026-12-10`
- **Expected Result:** `dateValid = true`
- **Actual Result:** `dateValid = true`
- **Status:** PASS

### TC-DATE-002: Expired Product

- **Input:**
  - Best-before date: `2026-12-05`
  - Requested fulfilment date: `2026-12-10`
- **Expected Result:** `dateValid = false`
- **Actual Result:** `dateValid = false`
- **Status:** PASS

---

## 3. Generate List of Unavailable Items

**Purpose:** Verify that the system identifies products that have insufficient stock or invalid dates.

### TC-UNAVAILABLE-001: All Items Available

- **Input:**
  - `stockAvailable = true`
  - `dateValid = true`
- **Expected Result:** `unavailableItems = []`
- **Actual Result:** `unavailableItems = []`
- **Status:** PASS

### TC-UNAVAILABLE-002: Insufficient Stock Only

- **Input:**
  - `stockAvailable = false`
  - `dateValid = true`
- **Expected Result:** The unavailable items list should contain `PRODUCT001`.
- **Actual Result:** `PRODUCT001` was included in `unavailableItems`.
- **Status:** PASS

### TC-UNAVAILABLE-003: Invalid Date Only

- **Input:**
  - `stockAvailable = true`
  - `dateValid = false`
- **Expected Result:** The unavailable items list should contain `PRODUCT001`.
- **Actual Result:** `PRODUCT001` was included in `unavailableItems`.
- **Status:** PASS

### TC-UNAVAILABLE-004: Both Stock and Date Unavailable

- **Input:**
  - `stockAvailable = false`
  - `dateValid = false`
- **Expected Result:** The unavailable items list should contain `PRODUCT001`.
- **Actual Result:** `PRODUCT001` was included in `unavailableItems`.
- **Status:** PASS

---

## 4. Record Order Validation Results

**Purpose:** Verify that an order is valid only when there are no unavailable items.

### TC-ORDER-001: No Unavailable Items

- **Input:**
  - `unavailableItems = []`
- **Expected Result:** `orderValidity = true`
- **Actual Result:** `orderValidity = true`
- **Status:** PASS

### TC-ORDER-002: Insufficient Stock Only

- **Input:**
  - `unavailableItems` contains `PRODUCT001`.
  - `stockAvailable = false`
  - `dateAvailable = true`
- **Expected Result:** `orderValidity = false`
- **Actual Result:** Not confirmed in the recorded test results.
- **Status:** NOT CONFIRMED

### TC-ORDER-003: Invalid Date Only

- **Input:**
  - `unavailableItems` contains `PRODUCT001`.
  - `stockAvailable = true`
  - `dateAvailable = false`
- **Expected Result:** `orderValidity = false`
- **Actual Result:** `orderValidity = false`
- **Status:** PASS

### TC-ORDER-004: Both Stock and Date Unavailable

- **Input:**
  - `unavailableItems` contains `PRODUCT001`.
  - `stockAvailable = false`
  - `dateAvailable = false`
- **Expected Result:** `orderValidity = false`
- **Actual Result:** `orderValidity = false`
- **Status:** PASS

---

## 5. Test Summary

| Script Task | Test Cases | Confirmed PASS | Not Confirmed |
|---|---:|---:|---:|
| Check Product Stock and Availability | 4 | 4 | 0 |
| Check Expiry Dates | 2 | 2 | 0 |
| Generate List of Unavailable Items | 4 | 4 | 0 |
| Record Order Validation Results | 4 | 3 | 1 |
| **Total** | **14** | **13** | **1** |

**Overall Result:** 13 test cases have confirmed PASS results. One test case (TC-ORDER-002) still needs its actual result to be confirmed.

**Testing Scope:** These tests verify the individual BPMN Script Tasks using Camunda Modeler. They do not represent a complete end-to-end execution of the entire marketplace process.
