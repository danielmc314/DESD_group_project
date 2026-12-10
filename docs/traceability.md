# Traceability

This document shows how our models connect.
It follows each stakeholder dependency from the i* models, to the strategic process, to the operational BPMN and then the Camunda implementation.

i* SD and SR models → strategic BPMN → operational BPMN → Camunda implementation

- The strategic processes use the names from the business process analysis in `Plan.md`.
- The i* dependencies are from `docs/models/SDmodel/` and `docs/models/SRmodel/`.
- The legal, ethical, social and professional issues are in `docs/legal-ethical-social-professional.md`.

**Status:**
- **Done:** it is in the BPMN or Camunda and works as described.
- **Partly:** it is there but not finished.
- **Modelled:** it is drawn as a plain task, so it does not run.
- **Not yet:** it is not in the BPMN.

## 1. Customer multi-vendor ordering and checkout

BPMN: `docs/models/BPMNmodels/operationalModel.bpmn` (the customer pool and the marketplace pool).

| i* dependency or SR element | Strategic process | Operational BPMN | Camunda | Status |
|---|---|---|---|---|
| Multi-vendor order placed, Process multi-vendor order | Customer browsing and ordering | `start checkout`, `send order details to marketplace`, `receive customer order`, `create multi-vendor order` sub-process | Script tasks: `retrieve ordered product details`, `group order items by vendorId`, `calculate totals for each vendor`, `build final multi-vendor order` | Done |
| Product, price and availability information, Check stock and availability, Validate basket | Product and inventory management | `validate order` sub-process, `is order valid` gateway | Script tasks: `check product stock and availability`, `check expiry dates`, `generate list of unavailable items`, `record order validation results`. 14 test cases in `tests/test-cases.md`. Inventory is test data. | Done |
| Unavailable items handled, Ask customer to amend basket | Order coordination and fulfilment | `tell customer order invalid`, `amend order`, `send amended order to marketplace`, `receive amended order` | Form `customer_order_form`, script task `update order with amended order` | Partly. Only the amend path is there, not "continue with available items". |
| Order confirmation and updates, Clear supplier and delivery information | Order coordination and fulfilment | `send order summary`, `confirm or cancel order`, `send confirmation to customer` | Form `Form_0lcj5c9`, message send tasks | Done |
| Clear order breakdown and charges | Order coordination and fulfilment | Totals per vendor in `create multi-vendor order` | Script task `calculate totals for each vendor` | Partly. The sub-process runs after the customer confirms. |
| Process customer payment, Payment result | Payments and settlements | `request customer payment`, `fill in payment details`, `send payment details to payment service`, `wait for payment results`, `payment rusult` gateway | Form `payment_details_form`, messages to the payment service pool (simulated) | Done |
| Payment retry and cancel | Payments and settlements | `send declined to customer`, `retry or cancel orderform`, `retry?` gateway | Form `Form_1r2p7ox` | Partly. The limit of 3 retries is not enforced. |
| Accurate order details and notifications, Respond to order requests | Order coordination and fulfilment | `send order details to relevant vendors`, `receive vendor conformation` | Message send task and message catch event | Done |
| Adequate preparation lead time, Check 48-hour lead time | Order coordination and fulfilment | None | None | Not yet |
| Calculate 5% commission | Payments and settlements | `calculate commision` | Plain task. Rules are in `docs/process-variables-business-logic.md`. | Modelled |
| Update stock after payment | Product and inventory management | `update inventory` | Plain task | Modelled |

## 2. Producer fulfilment and weekly settlement

BPMN: `docs/models/BPMNmodels/FWS.bpmn` (fulfilment) and the weekly settlement process in `operationalModel.bpmn` (also in `VendorFulfilment.bpmn`).

| i* dependency or SR element | Strategic process | Operational BPMN | Camunda | Status |
|---|---|---|---|---|
| Accepted sub-orders fulfilled, Respond to order requests | Order coordination and fulfilment | `Order message recieved`, `Send order details to vendor`, `Check stock`, `Enough stock?`, `Prepare order` | Service tasks `send-details-to-vendor` and `check-stock`, form `prepareOrder`, run by `docs/scripts/fulfilmentScript.py` | Done |
| Delivery or collection | Order coordination and fulfilment | `Delivery or collection?`, `Mark order as delivered on app`, `Mark order as collected on app` | Forms `markDelivered`, `markCollected`, `updateOrderCol` | Partly. See the form IDs below. |
| Shortages, cancellations and refunds | Order coordination and fulfilment | `All items unavailable?`, `Issue full refund to customer`, partial refund, notify customer and vendor, `24 hour limit passed` boundary event | Service tasks (refund and notify) | Partly. See the job types below. |
| Weekly payout received, Producers paid weekly, Process producer payout | Payments and settlements | Timer every Monday 00:00, `Collect sub orders for each vendor`, `Calculate DMN commission`, `Issue payment` | Plain tasks | Modelled |
| Payment statement, Generate payment statement | Payments and settlements | `Generate invoice statement`, `Send invoice statement to vendor` | Plain tasks | Modelled |
| Payout fails, producer updates bank details | Payments and settlements | `Payment failed` boundary event, `Notify vendor to update bank details`, `Update bank details` | Form `updateBank` | Partly. The form asks for a CVV, which it should not. |
| Disputes and operational problems resolved | Payments and settlements | `Check dispute status for each order`, `Handle dispute with vendor`, `Side with the vendor?` | Plain tasks | Modelled |
| Investigate food-quality incidents, Access to order and producer records | Food quality and traceability | None | None | Not yet |

## 3. Legal, ethical, social and professional dependencies

| i* dependency | Where it is in the BPMN or Camunda | Status |
|---|---|---|
| Clear food information, Accurate food information | `check expiry dates` script task. Allergen details are not in the product data yet. | Partly |
| Personal information handled securely | Payment details and bank details forms. Only test data is used. | Partly |
| Accessible, understandable marketplace | Camunda Forms. No accessibility check yet. | Not yet |

## Known gaps

We found these when checking the models against each other.

- **Job types do not match.** `FWS.bpmn` uses `issue-frefund`, `mark-order-as-cancelled`, `notify-customer-cancelled` and `notify-vendor-cancelled`. `fulfilmentScript.py` handles `issue-full-refund` and `mark-order-cancelled` instead, and has no worker for the two notify types. Those service tasks would not complete.
- **Form IDs do not match.** In `FWS.bpmn` the user task `Check order type` uses form ID `orderType`, but the form file has the ID `Form_0978bcb`. The task `Update order status` uses `updateStatusDel`, but the form file has the ID `updateOrderDel`.
- **Unused workers.** The workers in `multiVendorOrderBPMN/python/` (`check-inventory`, `charge-payment`, `ship-items`) are not used by any task in the BPMN.
- **Payment retry.** The yes and no paths on one retry gateway have the same condition, and the limit of 3 is not enforced.
- **Several versions of the ordering model.** `operationalModel.bpmn`, `Marketplace.bpmn`, `multiVendorOrdering.bpmn`, `BPMNforms/Marketplace/multi-vendor-order.bpmn` and `Marketplace-Sprint3-Test.bpmn` are similar. We need to say which one is final.
- **Unnamed processes.** The fulfilment process and the settlement process have no names in the BPMN.
