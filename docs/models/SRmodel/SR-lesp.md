# SR Model – Legal, Ethical, Social and Professional Considerations

## 1. Purpose

This document reviews the Bristol Regional Food Network (BRFN) Strategic Rationale (SR) model against relevant legal, ethical, social and professional considerations. It is intended to help identify actor goals, softgoals, tasks and resources that may need to be added, clarified or connected in the SR diagram.

The SR model should show **what each actor wants to achieve, what they do, what resources they use, and how these elements support or affect one another**. It is not just a list of concerns: the relationships between the elements are important.

This review uses the five actors and the two main functions currently described in `SR-model.md`:
- Customer multi-vendor ordering and checkout.
- Producer fulfilment and weekly settlement.

## 2. Existing SR model – current actor rationale

The current model contains five actors: Customer, BRFN Marketplace, Producer, Payment Service and BRFN Administrator. Each already has goals, softgoals, tasks and resources.

The main gaps are that some important quality concerns are not explicit (for example privacy, accessibility, fairness and reliability), and some food-specific information and incident-handling activities could be clearer. The suggestions below are additions to consider, not requirements that must all be placed in the final diagram.

## 3. Considerations and suggested SR elements

### 3.1 Legal considerations

#### L1 – Personal data protection

**Why it matters:** BRFN is expected to hold customer and producer account details, contact information, orders and transaction-related records. These may include personal data. The ICO explains that data protection principles include purpose limitation, data minimisation, accuracy, storage limitation, security and accountability. Privacy should be considered from the design stage and throughout the system lifecycle.

**Who is affected:** Customers, producers, BRFN administrators and the organisation operating the marketplace.

**Potential consequences if ignored:** Unnecessary collection or retention, unauthorised access, disclosure of personal information, loss of trust and possible non-compliance.

**Suggested SR elements:**

| Actor | Element type | Suggested element |
|---|---|---|
| BRFN Marketplace | Softgoal | Protect customer and producer personal information |
| BRFN Marketplace | Task | Limit collection and use of personal data to what is needed |
| BRFN Marketplace | Task | Control access to account, order and settlement records |
| BRFN Marketplace | Task | Apply retention and secure deletion arrangements |
| BRFN Marketplace | Resource | Account, order and transaction records with appropriate access controls |
| Customer / Producer | Softgoal | Have personal information handled securely and transparently |

**Possible relationships to draw:**
- “Control access to records” and “apply retention arrangements” should contribute positively to “Protect personal information”.
- “Limit collection and use” should contribute positively to the same softgoal.
- Account and order records are resources needed by legitimate marketplace tasks; avoid implying that every actor can access all records.

#### L2 – Food safety, allergen information and traceability

**Why it matters:** BRFN sells food online. The case study refers to allergens, best-before dates, organic certification, harvest date and farm origin. FSA guidance states that allergen information for food sold through distance selling must be available before the purchase is concluded and at delivery. Producers/food businesses remain responsible for accurate food information; a marketplace workflow cannot itself guarantee that the information is correct.

**Who is affected:** Customers, producers, marketplace and administrator.

**Potential consequences if ignored:** Customers may make unsafe choices, listings may contain inaccurate information, and food-quality incidents may be difficult to investigate.

**Suggested SR elements:**

| Actor | Element type | Suggested element |
|---|---|---|
| Producer | Goal | Provide accurate product and food information |
| Producer | Task | Maintain current ingredient, allergen, date, origin and certification information where applicable |
| Producer | Resource | Product details and supporting food information |
| BRFN Marketplace | Softgoal | Support safe and informed customer choices |
| BRFN Marketplace | Task | Check that required product information has been supplied before a listing is made available |
| BRFN Marketplace | Task | Display relevant food information before checkout and with order information |
| BRFN Marketplace | Task | Link product, producer and order records for traceability |
| BRFN Marketplace | Resource | Product, producer, order and incident records |
| BRFN Administrator | Goal | Investigate reported food-quality incidents |
| BRFN Administrator | Task | Review product and order records and record the investigation outcome |
| BRFN Administrator | Resource | Incident reports and linked traceability records |
| Customer | Softgoal | Make informed choices using clear and accurate food information |

**Possible relationships to draw:**
- Producer’s “maintain current food information” task helps achieve “provide accurate product and food information”.
- Marketplace’s “display relevant food information” task helps the customer’s “make informed choices” softgoal.
- “Link product, producer and order records” helps achieve the marketplace’s traceability/reliability goals and provides a resource for administrator investigation.
- Administrator investigation tasks support the goal of resolving reported food-quality incidents.

Do not claim the marketplace can independently verify every producer statement unless the project includes a verification process.

### 3.2 Ethical considerations

#### E1 – Fair treatment and representation of producers

**Why it matters:** BRFN aims to support local SMEs. Search rankings, featured listings or promotional placement could unintentionally favour a small number of producers and make it harder for smaller or newer producers to be found. This is an ethical fairness concern and should be treated as a design consideration rather than automatically described as a legal breach.

**Who is affected:** Producers and customers.

**Potential consequences if ignored:** Some producers may receive less visibility, the marketplace may become less representative, and customers may miss products that suit their needs.

**Suggested SR elements:**

| Actor | Element type | Suggested element |
|---|---|---|
| BRFN Marketplace | Softgoal | Provide fair and transparent producer representation |
| BRFN Marketplace | Task | Apply clear and explainable listing and search rules |
| BRFN Marketplace | Task | Make paid or promoted placement clear, if used |
| Producer | Softgoal | Have a fair opportunity for products to be discovered |
| Customer | Softgoal | Receive useful and understandable product search results |

**Possible relationships to draw:**
- “Apply clear and explainable listing and search rules” contributes positively to “Provide fair and transparent producer representation”.
- Fair representation can help producers achieve their goal of keeping listings visible and reaching customers.
- Clear search results can also support the customer’s ordering experience.

Only include a promoted-listing task if the project actually plans to support paid or featured placement.

#### E2 – Honest environmental and sustainability information

**Why it matters:** BRFN aims to promote local food, reduce food miles and support surplus discounts. Environmental claims should be accurate, clear and supported by evidence. The CMA Green Claims Code warns against claims that exaggerate environmental benefits or leave out information that could mislead customers.

**Who is affected:** Customers, producers and the marketplace.

**Potential consequences if ignored:** Customers may be misled by unsupported claims and BRFN's sustainability aims may lose credibility.

**Suggested SR elements:**

| Actor | Element type | Suggested element |
|---|---|---|
| BRFN Marketplace | Softgoal | Communicate sustainability information honestly |
| BRFN Marketplace | Task | Display verified producer location/origin information |
| BRFN Marketplace | Task | Present surplus discounts clearly, where offered |
| BRFN Marketplace | Resource | Product origin and surplus availability information |
| Producer | Task | Provide accurate product-origin information and evidence for any environmental claims |
| Producer | Resource | Product origin and supporting information |
| Customer | Softgoal | Make informed choices about product origin and sustainability information |

**Possible relationships to draw:**
- Producer’s task of providing accurate origin information supplies a resource to the marketplace.
- Marketplace’s task of displaying that information contributes positively to “Communicate sustainability information honestly”.
- Clear origin and surplus information can support the customer’s informed-choice softgoal.

Avoid adding a vague goal such as “be completely sustainable” unless the group can define what it means and how it would be achieved.

### 3.3 Social considerations

#### S1 – Accessibility and inclusion

**Why it matters:** Customers and producers may have different access needs and levels of digital confidence. WCAG 2.2 provides testable accessibility guidance organised around four principles: perceivable, operable, understandable and robust.

**Who is affected:** Customers and producers, including people with disabilities or people using assistive technologies.

**Potential consequences if ignored:** Some users may be unable to browse, understand food information, complete checkout, maintain listings or respond to orders.

**Suggested SR elements:**

| Actor | Element type | Suggested element |
|---|---|---|
| BRFN Marketplace | Softgoal | Provide an accessible and understandable marketplace |
| BRFN Marketplace | Task | Use accessible navigation, labels, contrast and form feedback |
| BRFN Marketplace | Task | Test important customer and producer journeys for accessibility |
| Customer | Softgoal | Be able to browse and complete an order independently |
| Producer | Softgoal | Be able to manage listings and orders accessibly |

**Possible relationships to draw:**
- Accessible navigation and form feedback contribute positively to the marketplace’s accessibility softgoal.
- Accessibility testing helps the marketplace identify whether its tasks support the softgoal.
- The marketplace’s accessibility softgoal contributes to the customer and producer experience.

Treat WCAG as a design and testing reference. Do not claim that adding a few accessibility features automatically proves full WCAG conformance.

#### S2 – Trust, transparency and customer understanding

**Why it matters:** Multi-vendor orders can be confusing if customers cannot see which producer supplies each item, what each part costs, what delivery or collection arrangements apply, or what happens when a producer rejects an item. The CMA consumer-law guidance covers clear pricing, additional charges, fair commercial practices, fake reviews and refunds.

**Who is affected:** Customers, producers and BRFN administrators.

**Potential consequences if ignored:** Customers may misunderstand the total price or order status, disputes may increase, and producers may be held responsible for changes outside their control.

**Suggested SR elements:**

| Actor | Element type | Suggested element |
|---|---|---|
| BRFN Marketplace | Softgoal | Provide clear and transparent order information |
| BRFN Marketplace | Task | Show producer-level order breakdowns and applicable charges before confirmation |
| BRFN Marketplace | Task | Communicate producer acceptance, rejection, amendments and order status |
| BRFN Marketplace | Task | Explain cancellation and refund outcomes |
| BRFN Marketplace | Resource | Order breakdown, price/charge details and status history |
| Customer | Softgoal | Understand the order, total cost and progress |
| BRFN Administrator | Task | Review recorded order changes and resolve escalated disputes |

**Possible relationships to draw:**
- Showing the order breakdown and charges contributes positively to transparent order information.
- Sending clear updates contributes positively to customer understanding.
- Accurate status history supports administrator dispute handling.

The precise legal obligations depend on the seller and marketplace arrangements. Model clear and fair system behaviour without making unsupported claims about BRFN's legal status.

### 3.4 Professional considerations

#### P1 – Professional responsibility, system quality and honest limitations

**Why it matters:** The BCS Code of Conduct highlights public interest, privacy, security, wellbeing, inclusion, professional competence and integrity. In this project, that means the team should test important business rules, protect information, document decisions and be honest about what the prototype can and cannot do.

**Who is affected:** Customers, producers, administrators and the development/operations team.

**Potential consequences if ignored:** Incorrect order splitting, commission or settlement calculations; inaccurate records; security weaknesses; and users being misled about system capabilities.

**Suggested SR elements:**

| Actor | Element type | Suggested element |
|---|---|---|
| BRFN Marketplace | Softgoal | Provide reliable and secure marketplace operation |
| BRFN Marketplace | Task | Validate order, payment, commission and settlement processing |
| BRFN Marketplace | Task | Maintain traceable records of important order and settlement changes |
| BRFN Marketplace | Task | Restrict access to sensitive records |
| BRFN Marketplace | Resource | Test results, audit records and documented system decisions |
| BRFN Administrator | Goal | Maintain accurate and traceable operational records |
| BRFN Administrator | Task | Review exceptions and record how they were resolved |
| Payment Service | Softgoal | Return accurate and reliable transaction results |

**Possible relationships to draw:**
- Validating order and settlement processing contributes positively to reliable marketplace operation.
- Maintaining traceable records contributes positively to accurate administration and supports dispute investigation.
- Restricting access contributes positively to secure operation.
- Reliable payment results support accurate order and settlement processing.

The BCS Code is a professional code, not a checklist of software features. The development team itself does not need to become an extra BRFN actor unless the project scope explicitly models the development organisation.

## 4. Review of the current SR model

Use this table to compare the suggestions with your current diagram. “Partial” means the actor or related task already exists, but the relevant quality or detail is not explicit.

| Consideration | Existing model coverage | Suggested review |
|---|---|---|
| L1 Personal data protection | Partial – account, order and settlement records exist, but privacy/security is not explicit | Consider marketplace privacy/security softgoal and access/retention tasks |
| L2 Food safety and traceability | Partial – product details and order records exist; allergen information and incident handling are not explicit | Consider producer food-information task, marketplace display/traceability tasks and admin investigation |
| E1 Fair producer representation | Missing / not explicit | Consider marketplace fairness softgoal and transparent listing/search task |
| E2 Environmental information | Partial – product details exist; verified origin and claim evidence are not explicit | Consider producer origin-information task and marketplace display task |
| S1 Accessibility | Missing / not explicit | Consider marketplace accessibility softgoal and accessibility testing task |
| S2 Order and pricing transparency | Partial – basket, checkout, responses and updates exist | Consider explicit producer-level breakdown, charges, changes and refund communication |
| P1 Professional responsibility and quality | Partial – order, payment and settlement tasks exist | Consider validation, security and audit/traceability tasks |

## 5. Suggested actor-by-actor changes to review

This section consolidates the possible changes so you can compare them against each actor in your existing SR diagram.

### Customer
- Consider a softgoal: “Make informed choices using clear and accurate food information”.
- Consider a softgoal: “Understand the order, total cost and progress”.
- Consider a softgoal: “Be able to browse and complete an order accessibly”.
- Existing tasks such as browsing, checking availability, creating a basket, checkout and reviewing updates can support these softgoals.

### BRFN Marketplace
- Consider softgoals for privacy, food safety/informed choice, fair producer representation, honest sustainability information, accessibility, transparent order information, and reliable/secure operation.
- Consider tasks for controlling access and retention, checking/displaying relevant product information, linking product/producer/order records, applying clear listing rules, displaying verified origin information, accessibility testing, communicating order changes/refunds, and validating order/settlement processing.
- Existing resources such as customer orders, producer details, availability, payment results and settlement records can support some of these tasks. Consider adding incident records, product-origin information, order breakdowns and audit/test records only if they are within scope.

### Producer
- Consider a goal: “Provide accurate product and food information”.
- Consider a task to maintain current allergen, ingredient, date, origin and certification information where applicable.
- Consider a task to provide evidence for environmental claims, if such claims are displayed.
- Existing product and stock information resources can be expanded if needed.

### Payment Service
- Existing goals and tasks already cover customer payments and producer payouts.
- Consider making the softgoal “Reliable transaction processing” more explicit and linking accurate transaction results to marketplace order and settlement accuracy.
- Keep the payment integration simulated, in line with the coursework brief.

### BRFN Administrator
- Consider a goal: “Investigate reported food-quality incidents”.
- Consider tasks to review product, producer and order records and record investigation outcomes.
- Existing dispute, fulfilment and settlement tasks can support the administrator's broader responsibility for operational problems.

## 6. How to connect the elements in the SR diagram

Use the relationship types and symbols taught in your module. Your current `SR-model.md` describes decomposition, means–end relationships and contribution relationships. Apply them consistently:

- **Decomposition:** break a larger task or goal into the parts needed to carry it out. For example, transparent checkout may involve showing producer-level items, applicable charges and the final total.
- **Means–end:** show which task or alternative helps achieve a goal. For example, “link product, producer and order records” can be a means of supporting traceability.
- **Contribution:** show how a task or resource affects a softgoal. For example, “test keyboard navigation and form feedback” contributes positively to “provide an accessible marketplace”.
- **Resource link:** show when a task needs a particular resource, using the notation shown in your lecture material.

Do not connect every item to every other item. Each line should explain a real part of the actor's reasoning. Use the exact arrow and marker conventions from your lecture slides, particularly for AND/OR decomposition and make/help/hurt contributions.

## 7. Suggested approach when updating the SR diagram

1. Keep the five existing actors unless the group has agreed a genuine new actor is needed.
2. Review the suggestions in Sections 3 and 5 and choose the elements relevant to the agreed scope.
3. Add a small number of meaningful goals and softgoals rather than overcrowding each actor.
4. Add tasks that explain how the actor works towards those goals.
5. Add resources only where an actor genuinely needs information or records to carry out a task.
6. Draw relationships between the elements so the rationale is clear. Do not leave new elements disconnected.
7. Check that the SR model agrees with the SD dependencies, strategic BPMN, operational BPMN and Camunda workflows.
8. Record unresolved decisions for the group rather than presenting suggestions as agreed requirements.

### Possible additions to prioritise

If the SR diagram becomes too crowded, consider prioritising:
- Marketplace softgoal: protect personal information; tasks for access control and appropriate retention.
- Producer task: maintain accurate food and allergen information where applicable.
- Marketplace task: display relevant food information and link product/producer/order records for traceability.
- Marketplace softgoal: provide clear and transparent order information; tasks for showing order breakdowns, charges and changes.
- Marketplace softgoal: provide an accessible marketplace; task for testing important journeys.
- Administrator goal/task: investigate reported food-quality incidents and record outcomes.

These are suggestions for review, not instructions to add every item.

## 8. Sources

The following sources support the considerations above. They are official guidance or recognised standards; they do not replace checking the exact legal obligations that apply to a real marketplace.

1. Information Commissioner's Office (ICO), **Data protection by design and by default**. Explains that data protection should be considered from the design stage and throughout the lifecycle.  
   https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-by-design-and-by-default/

2. ICO, **Data protection principles, definitions and key terms**. Summarises purpose limitation, data minimisation, accuracy, storage limitation, security and accountability.  
   https://ico.org.uk/for-organisations/advice-for-small-organisations/getting-started-with-gdpr/data-protection-principles-definitions-and-key-terms/

3. Food Standards Agency (FSA), **Food allergen labelling and information requirements: technical guidance**. Includes guidance for food sold through distance selling.  
   https://www.gov.uk/government/publications/food-allergen-labelling-and-information-requirements-technical-guidance/food-allergen-labelling-and-information-requirements-technical-guidance

4. FSA, **Running a food business: Allergies**. Explains the need for accurate allergen information and procedures to manage allergens.  
   https://www.gov.uk/running-food-business/allergies

5. Competition and Markets Authority (CMA), **Selling goods and services: complying with consumer law**. Covers clear pricing, additional charges, fair commercial practices, fake reviews and refunds.  
   https://www.gov.uk/guidance/selling-products-and-services-complying-with-consumer-protection-law

6. CMA, **Green Claims Code: making environmental claims**. Explains that environmental claims should be clear, accurate and supported by evidence.  
   https://www.gov.uk/government/publications/green-claims-code-making-environmental-claims

7. World Wide Web Consortium (W3C), **Web Content Accessibility Guidelines (WCAG) 2.2**. Provides testable accessibility success criteria.  
   https://www.w3.org/TR/WCAG/

8. BCS, The Chartered Institute for IT, **BCS Code of Conduct**. Covers public interest, privacy, security, inclusion, professional competence and integrity.  
   https://cdn.bcs.org/bcs-org-media/2211/bcs-code-of-conduct.pdf

## 9. Notes and limitations

- This is an academic design review, not legal advice.
- Some food information obligations apply to food businesses or sellers. BRFN's precise legal role would need to be established before making claims about its legal liability.
- WCAG is a recognised accessibility standard and useful project benchmark. Whether a particular legal accessibility duty applies depends on the organisation and service.
- The coursework prototype should use simulated payments and test data, as required by the project brief.
- The final SR diagram should reflect decisions agreed by the group, not automatically include every suggestion in this document.
