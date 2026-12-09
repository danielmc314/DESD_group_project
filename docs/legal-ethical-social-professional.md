# Legal, Ethical, Social and Professional Considerations

This document covers the legal, ethical, social and professional (LESP) issues we found for BRFN.
For each one it says where it shows up in the i* models and in the BPMN and Camunda processes, and what is still to do.

The i* side is explained in `docs/models/SDmodel/SD-model.md` and `docs/models/SRmodel/SR-model.md`.
How all the models link together is in `docs/traceability.md`.

## Summary

| # | Consideration | Type | Status |
|---|---|---|---|
| 1 | Personal data and bank details | Legal, ethical | Problem found |
| 2 | Food information and allergens | Legal, ethical | Partly done |
| 3 | Clear prices and order information | Legal, ethical | Partly done |
| 4 | Accessibility and ease of use | Social, legal | Not checked yet |
| 5 | Fair payment of producers | Ethical, professional | Modelled only |
| 6 | Safe handling of payments | Legal, ethical | Simulated only |
| 7 | Refunds and cancellations | Ethical | Done |
| 8 | Food-quality incidents and traceability | Legal, professional | Not modelled |
| 9 | Professional conduct and use of AI | Professional | In the README |

## 1. Personal data and bank details

- **Why it matters:** BRFN holds personal information about customers and producers. UK data protection law says privacy should be built in from the start, only the data that is needed should be collected, and access should be restricted (ICO, n.d.).
- **i* models:** Customers and producers both depend on the marketplace for personal information handled securely. The marketplace task to restrict access to account, order and settlement records helps with this.
- **BPMN and Camunda:** Customers use the `fill in payment details` form and producers use the `Update bank details` form. Anyone with access to Operate can see the process variables.
- **Problem:** The `Update bank details` form asks for a CVV. A CVV is a card security code and it is not needed to pay a bank account. Card security codes should not be stored after a payment is authorised (PCI DSS). The CVV field needs removing.
- **Decision:** We only use test data. No real personal, bank or card details should be put into Camunda. In Task 2 personal data will go in the database with access limited by role.

## 2. Food information and allergens

- **Why it matters:** Producers are responsible for accurate food information, and allergen information for food sold online has to be available before purchase and at delivery (FSA, n.d.). Customers with allergies rely on it being right.
- **i* models:** The marketplace depends on the producer for accurate food information. The customer depends on the marketplace for clear food information. The marketplace shows this information, but it does not check every producer statement.
- **BPMN and Camunda:** The `check expiry dates` script task compares each product's best-before date with the requested fulfilment date. `TC-DATE-001` and `TC-DATE-002` in `tests/test-cases.md` test this. The test inventory only has best-before dates.
- **Still to do:** Allergen and origin details are not in the product data or the order summary yet. They need adding in Task 2 and showing before purchase.

## 3. Clear prices and order information

- **Why it matters:** Consumer law expects clear and accurate information, including prices and charges (CMA, n.d.). With a multi-vendor order the customer also needs to see what each producer is supplying.
- **i* models:** The customer depends on the marketplace for a clear order breakdown and charges. The marketplace task to show the producer-level breakdown helps its softgoal for clear and transparent order information.
- **BPMN and Camunda:** The `create multi-vendor order` sub-process groups the items by vendor and works out the totals for each vendor. The `send order summary` task goes to the customer after the order is validated, and the customer uses the `confirm or cancel order` form before paying.
- **To check:** The `create multi-vendor order` sub-process runs after the customer confirms. We need to check the breakdown and totals reach the customer before they pay.
- **Still to do:** The 5% commission is a plain task (`calculate commision`) and does not run yet. We need to decide if customers see any charges on top of the item totals.

## 4. Accessibility and ease of use

- **Why it matters:** The case study says many producers have limited technical skills and need simple tools. Accessibility is also a social responsibility, and WCAG 2.2 is the standard to check against (W3C, 2023).
- **i* models:** Customers and producers depend on the marketplace for an accessible and understandable marketplace. The marketplace task is to check the accessibility of key journeys.
- **BPMN and Camunda:** The user tasks use Camunda Forms with plain labels, radio buttons and buttons. Camunda Tasklist is only the prototype interface.
- **Still to do:** No accessibility check has been done yet. The Task 2 frontend should be checked against WCAG 2.2.

## 5. Fair payment of producers

- **Why it matters:** The case study asks for weekly payments with clear audit trails that work for tax reporting. Producers rely on this income, so mistakes affect them directly.
- **i* models:** Producers depend on the marketplace for a weekly payout and a payment statement. The marketplace goal of accurate financial records is helped by resolving operational problems.
- **BPMN and Camunda:** The settlement process starts every Monday at 00:00. It collects each vendor's sub-orders, checks for disputes, works out the commission, makes and sends a statement and issues the payment. If a payment fails, the producer is asked to update their bank details.
- **Still to do:** Most of the settlement steps are plain tasks, so they do not run yet. The 5% commission rules are in `docs/process-variables-business-logic.md`.

## 6. Safe handling of payments

- **Why it matters:** The system must not confirm an order that has not been paid for, and customers should not get stuck in repeated failed payments.
- **i* models:** The marketplace depends on the payment service to process customer payments and producer payouts.
- **BPMN and Camunda:** Payments are simulated only. The order is only confirmed after a successful payment result. If a payment is declined the customer can retry or cancel.
- **Problem:** The business rules allow up to 3 retries, but this limit is not in the BPMN. The yes and no paths on one retry gateway both use the condition `paymentRetry = false`. This needs fixing.

## 7. Refunds and cancellations

- **Why it matters:** Customers should not pay for items they do not get, and the customer and producer should both be told when an order changes.
- **BPMN and Camunda:** The fulfilment process refunds the amount for unfulfilled items, gives a full refund if all items are unavailable, and notifies the customer and the vendor. A 24 hour boundary event on the step that sends the order to the vendor cancels the order if it is not dealt with in time.

## 8. Food-quality incidents and traceability

- **Why it matters:** If a food-quality problem is reported, BRFN needs to find the affected orders, producers and customers so they can be contacted.
- **i* models:** The marketplace depends on the administrator to investigate reported food-quality incidents. The administrator depends on the marketplace for access to order and producer records.
- **BPMN and Camunda:** There is no incident process yet. The settlement process has a dispute path, but that is for payments, not food quality.
- **Decision needed:** Either add a simple incident path to the BPMN, or explain in the demonstration that it is covered in the i* models and planned for Task 2 (backlog items TRC-04 and TRC-05 in `Plan.md`).

## 9. Professional conduct and use of AI

- **Why it matters:** The BCS Code of Conduct expects members to act in the public interest and be honest about their work (BCS, n.d.). The brief also says we must acknowledge sources, record any use of generative AI and give an accurate contribution matrix.
- **What we do:** Use of generative AI is recorded in section 13 of the README. Individual contributions are in `docs/contributions/`. The GitHub history is the evidence of who did what.

## Still to do

- Remove the CVV field from the `Update bank details` form.
- Fix the payment retry gateway and enforce the limit of 3 retries.
- Add allergen details to the product data.
- Decide if we add a food-quality incident path to the BPMN.
- Check the Task 2 frontend against WCAG 2.2.

## References

BCS (n.d.) *BCS Code of Conduct*. Available at: https://cdn.bcs.org/bcs-org-media/2211/bcs-code-of-conduct.pdf (Accessed: [date]).

CMA (n.d.) *Selling goods and services: complying with consumer law*. Available at: https://www.gov.uk/guidance/selling-products-and-services-complying-with-consumer-protection-law (Accessed: [date]).

FSA (n.d.) *Food allergen labelling and information requirements: technical guidance*. Available at: https://www.gov.uk/government/publications/food-allergen-labelling-and-information-requirements-technical-guidance/food-allergen-labelling-and-information-requirements-technical-guidance (Accessed: [date]).

ICO (n.d.) *Data protection by design and by default*. Available at: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-by-design-and-by-default/ (Accessed: [date]).

W3C (2023) *Web Content Accessibility Guidelines (WCAG) 2.2*. Available at: https://www.w3.org/TR/WCAG22/ (Accessed: [date]).
