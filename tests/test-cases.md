

# Sprint 3 – BPMN Script Task Test Cases

## 1. Check Product Stock and Availability

**Purpose:** Verify that the system correctly checks whether a product exists, is active, and has enough stock for the requested quantity.

### TC-STOCK-001: Stock Sufficient

**Input:**
- Product ID: `PRODUCT001`
- Requested quantity: `2`
- Available stock: `10`
- Active: `true`

**Expected Result:** `stockAvailable = true`  
**Actual Result:** `stockAvailable = true`  
**Status:** PASS

### TC-STOCK-002: Insufficient Stock

**Input:**
- Product ID: `PRODUCT001`
- Requested quantity: `15`
- Available stock: `10`
- Active: `true`

**Expected Result:** `stockAvailable = false`  
**Actual Result:** `stockAvailable = false`  
**Status:** PASS

### TC-STOCK-003: Inactive Product

**Input:**
- Product ID: `PRODUCT001`
- Requested quantity: `2`
- Available stock: `10`
- Active: `false`

**Expected Result:** `stockAvailable = false`  
**Actual Result:** `stockAvailable = false`  
**Status:** PASS

### TC-STOCK-004: Product Not Found

**Input:**
- Product ID: `PRODUCT999`
- Product does not exist in the inventory.

**Expected Result:** `stockAvailable = false`  
**Actual Result:** `stockAvailable = false`  
**Status:** PASS

---

## 2. Check Expiry Dates

**Purpose:** Verify that the system checks whether the product's best-before date is on or after the requested fulfilment date.

### TC-DATE-001: Valid Best-Before Date

**Input:**
- Best-before date: `2026-12-20`
- Requested fulfilment date: `2026-12-10`

**Expected Result:** `dateValid = true`  
**Actual Result:** `dateValid = true`  
**Status:** PASS

### TC-DATE-002: Expired Product

**Input:**
- Best-before date: `2026-12-05`
- Requested fulfilment date: `2026-12-10`

**Expected Result:** `dateValid = false`  
**Actual Result:** `dateValid = false`  
**Status:** PASS

---

## 3. Generate List of Unavailable Items

**Purpose:** Verify that the system identifies products that have insufficient stock or invalid dates.

### TC-UNAVAILABLE-001: All Items Available

**Input:**
- `stockAvailable = true`
- `dateValid = true`

**Expected Result:** `unavailableItems = []`  
**Actual Result:** `unavailableItems = []`  
**Status:** PASS

### TC-UNAVAILABLE-002: Insufficient Stock Only

**Input:**
- `stockAvailable = false`
- `dateValid = true`

**Expected Result:** The unavailable items list should contain `PRODUCT001`.  
**Actual Result:** `PRODUCT001` was included in `unavailableItems`.  
**Status:** PASS

### TC-UNAVAILABLE-003: Invalid Date Only

**Input:**
- `stockAvailable = true`
- `dateValid = false`

**Expected Result:** The unavailable items list should contain `PRODUCT001`.  
**Actual Result:** `PRODUCT001` was included in `unavailableItems`.  
**Status:** PASS

### TC-UNAVAILABLE-004: Both Stock and Date Unavailable

**Input:**
- `stockAvailable = false`
- `dateValid = false`

**Expected Result:** The unavailable items list should contain `PRODUCT001`.  
**Actual Result:** `PRODUCT001` was included in `unavailableItems`.  
**Status:** PASS

---

## 4. Record Order Validation Results

**Purpose:** Verify that an order is valid only when there are no unavailable items.

### TC-ORDER-001: No Unavailable Items

**Input:**
- `unavailableItems = []`

**Expected Result:** `orderValidity = true`  
**Actual Result:** `orderValidity = true`  
**Status:** PASS

### TC-ORDER-002: Insufficient Stock Only

**Input:**
- `unavailableItems` contains `PRODUCT001`.
- `stockAvailable = false`
- `dateAvailable = true`

**Expected Result:** `orderValidity = false`  
**Actual Result:** `orderValidity = false`  
**Status:** PASS

### TC-ORDER-003: Invalid Date Only

**Input:**
- `unavailableItems` contains `PRODUCT001`.
- `stockAvailable = true`
- `dateAvailable = false`

**Expected Result:** `orderValidity = false`  
**Actual Result:** `orderValidity = false`  
**Status:** PASS

### TC-ORDER-004: Both Stock and Date Unavailable

**Input:**
- `unavailableItems` contains `PRODUCT001`.
- `stockAvailable = false`
- `dateAvailable = false`

**Expected Result:** `orderValidity = false`  
**Actual Result:** `orderValidity = false`  
**Status:** PASS

---

## 5. Test Summary

| Script Task | Test Cases | Confirmed PASS | Not Confirmed |
|---|---:|---:|---:|
| Check Product Stock and Availability | 4 | 4 | 0 |
| Check Expiry Dates | 2 | 2 | 0 |
| Generate List of Unavailable Items | 4 | 4 | 0 |
| Record Order Validation Results | 4 | 4 | 0 |
| **Total** | **14** | **14** | **0** |

**Overall Result:** All 14 test cases have confirmed PASS results.

**Testing Scope:** These tests verify the individual BPMN Script Tasks using Camunda Modeler. They do not represent a complete end-to-end execution of the entire marketplace process.n of the entire marketplace process.

