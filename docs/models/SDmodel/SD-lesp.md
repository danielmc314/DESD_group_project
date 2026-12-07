# SD Model – Legal, Ethical, Social and Professional Considerations

## 1. Purpose

This document reviews the Bristol Regional Food Network (BRFN) Strategic Dependency (SD) model against relevant legal, ethical, social and professional considerations. It is intended to help identify dependencies that may need to be added, clarified or discussed in the SD diagram.

The SD model should continue to show **which actor depends on which other actor, and what goal, task or resource is being depended on**. It should not become a list of every system requirement. Only add a dependency where one actor genuinely relies on another.

The review is based on the current `SD-model.md`, the BRFN case study and the two main functions currently described in the group plan:
- Customer multi-vendor ordering and checkout.
- Producer fulfilment and weekly settlement.

## 2. Existing SD model – current actors and dependencies

The current model identifies five actors:

| Actor | Current role in the BRFN model |
|---|---|
| Customer | Browses products, places orders and receives updates. |
| BRFN Marketplace | Manages orders, communicates with producers, and coordinates payments and settlements. |
| Producer | Maintains product and availability information, responds to orders and fulfils accepted orders. |
| Payment Service | Processes customer payments and producer payouts; intended to be simulated. |
| BRFN Administrator | Helps resolve non-fulfilment, disputes and settlement issues. |

The existing dependencies already cover product and availability information, order requests and fulfilment, customer payment processing, order notifications, operational problem resolution and access to records.

The main gaps are not necessarily missing actors. They are possible **additional dependums**: for example, reliable allergen information, privacy safeguards, fair and transparent customer information, and accessible marketplace services.

## 3. Identified considerations and possible SD dependencies

### 3.1 Legal considerations

#### L1 – Personal data protection

**Why it matters:** The marketplace is expected to hold customer and producer account details, contact information, order information and transaction-related records. These may include personal data. UK data protection principles include purpose limitation, data minimisation, accuracy, storage limitation, security and accountability. The ICO also explains that privacy should be considered from the design stage and throughout the system lifecycle.

**Who is affected:** Customers, producers, BRFN administrators and the organisation operating the marketplace.

**Potential consequences if ignored:** Unnecessary collection or retention, unauthorised access, disclosure of personal information, loss of trust and potential non-compliance.

**Possible response:** Collect only information needed for the marketplace functions; explain how it is used; restrict access by role; protect stored and transmitted information; keep records accurate; and define retention and deletion arrangements. The group should avoid putting real personal or financial data into the student prototype.

**Possible SD dependency to consider:**

| Depender | Dependee | Dependum | Type |
|---|---|---|---|
| Customer | BRFN Marketplace | Personal information is handled securely and only for appropriate marketplace purposes | Softgoal / quality expectation |
| Producer | BRFN Marketplace | Producer account and settlement-related information is handled securely | Softgoal / quality expectation |
| BRFN Administrator | BRFN Marketplace | Appropriate access to accurate records needed to investigate operational issues | Resource / access task |

The first two are quality expectations rather than guaranteed outcomes. Use the dependency notation available in your lecture materials. Do not add an additional “data protection authority” actor unless the project scope actually models interaction with one.

#### L2 – Food safety and accurate product information

**Why it matters:** BRFN sells food online. The case study refers to allergens, best-before dates, organic certification, harvest date and farm origin. Food Standards Agency guidance says allergen information for food sold through distance selling must be available before the purchase is concluded and at delivery. The relevant food business remains responsible for providing accurate information; the marketplace should not imply that a software check alone guarantees food safety.

**Who is affected:** Customers, producers and the BRFN marketplace/administrator.

**Potential consequences if ignored:** Customers may make unsafe choices, product information may be misleading or incomplete, and a food-quality incident may be difficult to investigate.

**Possible response:** Require producers to supply relevant product information; make allergen and other required information visible at the appropriate points; keep product and producer details linked to orders; provide a way to report an incident; and allow the administrator to investigate and record outcomes.

**Possible SD dependencies to consider:**

| Depender | Dependee | Dependum | Type |
|---|---|---|---|
| Customer | BRFN Marketplace | Clear and accurate food information, including available allergen and date information | Resource |
| BRFN Marketplace | Producer | Accurate and up-to-date ingredients/allergen, best-before, origin and certification information, where applicable | Resource |
| BRFN Administrator | BRFN Marketplace | Traceable links between products, producers, orders and incident records | Resource |
| BRFN Marketplace | BRFN Administrator | Investigation and handling of reported food-quality incidents | Task |

Only include fields that are relevant to the product type and case requirements. Do not suggest that every food item has identical labelling requirements.

### 3.2 Ethical considerations

#### E1 – Fair treatment and representation of producers

**Why it matters:** BRFN is intended to support around 40 local small and medium-sized producers. If search results or promotional placement consistently favour a small number of sellers, smaller or newer producers may receive less visibility. This is an ethical and marketplace-fairness concern; it is not automatically a specific legal breach in every design.

**Who is affected:** Producers and customers.

**Potential consequences if ignored:** Smaller producers may struggle to reach customers, the marketplace may become less representative of local suppliers, and customers may not discover suitable products.

**Possible response:** Use clear and explainable listing or ranking rules; avoid undisclosed paid prominence; provide fair opportunities for producers to appear; and make any promotional placement clear to customers.

**Possible SD dependency to consider:**

| Depender | Dependee | Dependum | Type |
|---|---|---|---|
| Producer | BRFN Marketplace | Fair and transparent product listing and visibility arrangements | Softgoal / quality expectation |
| Customer | BRFN Marketplace | Product browsing and search results that are clear and not misleading | Softgoal / quality expectation |

#### E2 – Honest environmental and sustainability information

**Why it matters:** BRFN aims to promote local food, reduce food miles and support surplus discounts. Environmental claims should not exaggerate benefits or hide relevant information. The CMA Green Claims Code says claims should be accurate, clear, substantiated and not misleading.

**Who is affected:** Customers, producers and the marketplace.

**Potential consequences if ignored:** Customers may be misled by unsupported claims, and BRFN's sustainability message may lose credibility.

**Possible response:** Use factual information such as producer location or product origin where verified; explain what a claim refers to; avoid broad claims such as “fully sustainable” without evidence; and make surplus discounts clear.

**Possible SD dependency to consider:**

| Depender | Dependee | Dependum | Type |
|---|---|---|---|
| Customer | BRFN Marketplace | Clear and supportable information about product origin and environmental claims | Resource |
| BRFN Marketplace | Producer | Accurate product-origin and other evidence needed to support any producer environmental claims | Resource |

### 3.3 Social considerations

#### S1 – Accessibility and inclusion

**Why it matters:** The marketplace should be usable by people with different access needs, including people who use keyboards or assistive technologies, and people with visual, hearing, motor or cognitive access requirements. W3C's WCAG 2.2 provides testable accessibility guidance organised around content being perceivable, operable, understandable and robust.

**Who is affected:** Customers and producers using the marketplace, including people with disabilities or different levels of digital confidence.

**Potential consequences if ignored:** Some people may be unable to browse products, understand important food information, complete checkout or manage listings.

**Possible response:** Use readable text and clear labels; provide keyboard-operable controls; maintain sufficient contrast; give understandable validation and error messages; and test key journeys with accessibility checks. Treat WCAG as a recognised design and testing reference, not as proof of legal compliance by itself.

**Possible SD dependency to consider:**

| Depender | Dependee | Dependum | Type |
|---|---|---|---|
| Customer | BRFN Marketplace | An accessible and understandable way to browse products and complete an order | Softgoal / quality expectation |
| Producer | BRFN Marketplace | An accessible way to maintain listings and respond to orders | Softgoal / quality expectation |

#### S2 – Trust, transparency and protection from misleading activity

**Why it matters:** Customers need to understand prices, additional charges, order changes, refunds and the status of multi-vendor orders. The CMA's consumer-law guidance covers transparent pricing, additional charges, fair commercial practices, fake reviews and refunds. Trust is particularly important when one customer order is split across several producers.

**Who is affected:** Customers, producers and BRFN administrators.

**Potential consequences if ignored:** Customers may misunderstand what they are buying or paying; disputes may increase; and producers may be blamed for information or changes they did not control.

**Possible response:** Show item prices and applicable charges clearly before confirmation; explain which producer fulfils each part; communicate amendments, cancellations and refund decisions; and do not use fake reviews or misleading urgency.

**Possible SD dependency to consider:**

| Depender | Dependee | Dependum | Type |
|---|---|---|---|
| Customer | BRFN Marketplace | Clear pre-purchase pricing, order breakdown, changes and refund information | Resource |
| BRFN Administrator | BRFN Marketplace | Accurate records of order changes, customer communications and payment/refund outcomes | Resource |

The precise consumer-law obligations depend on the seller, marketplace role and transaction. The project should describe transparent system behaviour without making unsupported legal conclusions about BRFN's legal status.

### 3.4 Professional considerations

#### P1 – Responsible software development and operation

**Why it matters:** The people developing and operating a marketplace should act competently, protect users and third parties, test important functions, document decisions and be honest about limitations. The BCS Code of Conduct highlights public interest, privacy, security, wellbeing, inclusion, professional competence and integrity.

**Who is affected:** Customers, producers, administrators and the development/operations team.

**Potential consequences if ignored:** Defects may cause incorrect orders, payment or settlement records; security weaknesses may expose information; and users may be given an inaccurate impression of what the system can do.

**Possible response:** Test order splitting, payment outcomes, commission and settlement calculations; keep an audit trail for important changes; review access permissions; document known limitations; and use only simulated payments and test data in the coursework prototype.

**Possible SD dependency to consider:**

| Depender | Dependee | Dependum | Type |
|---|---|---|---|
| Customer | BRFN Marketplace | Reliable order processing and accurate order/payment status | Softgoal / quality expectation |
| Producer | BRFN Marketplace | Accurate fulfilment and settlement records | Resource |
| BRFN Administrator | BRFN Marketplace | Traceable records and system information needed to investigate failures | Resource |

This is mainly a quality and accountability concern. It does not require adding the student developers as a business actor in the BRFN SD diagram unless the model's scope explicitly includes the development organisation.

## 4. Review of the current SD model

Use this table to decide what to change after comparing the suggestions with the actual diagram.

| Consideration | Existing model coverage | Suggested review |
|---|---|---|
| L1 Personal data protection | Partial – customer/producer records are not explicitly described as protected | Consider whether a privacy/security quality dependency is needed between users and the marketplace |
| L2 Food safety and product information | Partial – product information and administrator records exist, but allergen and incident information are not explicit | Consider producer-to-marketplace information and marketplace-to-customer information dependencies; consider incident investigation |
| E1 Fair producer representation | Missing / not explicit | Consider whether producers depend on the marketplace for fair and transparent visibility |
| E2 Environmental information | Partial – product information exists, but origin and evidence for claims are not explicit | Consider producer-to-marketplace origin information and marketplace-to-customer verified information |
| S1 Accessibility | Missing / not explicit | Consider customer and producer dependencies on an accessible marketplace |
| S2 Pricing and order transparency | Partial – prices, confirmations and updates are included | Consider whether clear charges, order splits, changes and refund information need to be explicit |
| P1 Reliability and professional responsibility | Partial – order and settlement records exist | Consider whether accurate records and reliable processing are sufficiently represented |

## 5. Suggested approach when updating the SD diagram

1. Keep the five existing actors unless the group has agreed a genuine new actor is needed.
2. Review the possible dependencies in Section 3 and select only those that are relevant to the agreed project scope.
3. For each proposed dependency, identify the **depender**, **dependee** and **dependum**. Make sure the dependency direction is correct.
4. Keep resources as information or records, tasks as something an actor is expected to do, and goals/softgoals as outcomes or quality expectations.
5. Avoid drawing a separate dependency for every detailed system feature. The operational BPMN and requirements can contain that level of detail.
6. Check that new dependencies agree with the SR model, strategic BPMN, operational BPMN and Camunda process.
7. Record any decisions that the group has not yet agreed rather than silently treating suggestions as requirements.

### Possible additions to prioritise

If the diagram is becoming crowded, the most useful additions to consider first are:
- Producer → Marketplace: accurate food/product information, including allergen and traceability details where applicable.
- Customer → Marketplace: clear and accurate product, pricing and order information.
- Marketplace → Administrator: investigation of food-quality incidents and disputes, if this is part of the agreed admin role.
- Customer/Producer → Marketplace: accessible marketplace service as a quality expectation.

These are suggestions for review, not instructions to add every line.

## 6. Sources

The following sources support the considerations above. They are official guidance or recognised standards; they do not replace checking the exact legal obligations that apply to a real marketplace.

1. Information Commissioner's Office (ICO), **Data protection by design and by default**. Explains that data protection should be considered from the design stage and throughout the lifecycle.  
   https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-by-design-and-by-default/

2. ICO, **Data protection principles, definitions and key terms**. Summarises principles including purpose limitation, data minimisation, accuracy, storage limitation, security and accountability.  
   https://ico.org.uk/for-organisations/advice-for-small-organisations/getting-started-with-gdpr/data-protection-principles-definitions-and-key-terms/

3. Food Standards Agency (FSA), **Food allergen labelling and information requirements: technical guidance**. Includes guidance on allergen information for food sold through distance selling.  
   https://www.gov.uk/government/publications/food-allergen-labelling-and-information-requirements-technical-guidance/food-allergen-labelling-and-information-requirements-technical-guidance

4. FSA, **Running a food business: Allergies**. Explains the requirement to provide accurate allergen information and manage allergen risks.  
   https://www.gov.uk/running-food-business/allergies

5. Competition and Markets Authority (CMA), **Selling goods and services: complying with consumer law**. Covers pricing transparency, additional charges, fair practices, fake reviews and refunds.  
   https://www.gov.uk/guidance/selling-products-and-services-complying-with-consumer-protection-law

6. CMA, **Green Claims Code: making environmental claims**. Explains how environmental claims should be clear, accurate and supported by evidence.  
   https://www.gov.uk/government/publications/green-claims-code-making-environmental-claims

7. World Wide Web Consortium (W3C), **Web Content Accessibility Guidelines (WCAG) 2.2**. Provides testable accessibility success criteria.  
   https://www.w3.org/TR/WCAG/

8. BCS, The Chartered Institute for IT, **BCS Code of Conduct**. Covers public interest, privacy, security, inclusion, competence and integrity.  
   https://cdn.bcs.org/bcs-org-media/2211/bcs-code-of-conduct.pdf

## 7. Notes and limitations

- This is an academic design review, not legal advice.
- Some requirements apply directly to food businesses or sellers; BRFN's precise legal role would need to be established before making claims about its legal liability.
- WCAG is a recognised accessibility standard and useful project benchmark. Whether a particular legal accessibility duty applies depends on the organisation and service.
- The coursework prototype should use simulated payments and test data, as required by the project brief.
- The final SD diagram should reflect decisions agreed by the group, not automatically include every suggestion in this document.
