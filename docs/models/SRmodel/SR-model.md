# i* Strategic Rationale Model

## How the diagram works

There are 5 different symbols in the diagrams.
- Circle: is an Actor. It could be a person, system, role, but importantly it has it's own goals and relies on others.
- Round edge rectangle: is a Hard Goal. It is the outcome.
- Hexagon: is a Task. It specifies a activity.
- Rectangle: is a Resource. It could provide information or a thing.
- Wavy: is a Soft Goal. It is a desired quality of outcome.

And different connecting lines.
- Has a 'D': Represents a dependency. The round side points to the actor being relied on. Depender, Dependum, Dependee.
- Has a '|': Represents AND. Every child part must be fulfilled for the Task to happen.
- Has a filled arrow: Represents OR. The goal has multiple paths to be achieved.
- Has a hollow arrow with make/help/hurt: Represents a very positive, positive or negative effect on the soft goal/ quality.
- Has a dot: Represents a task needing a resource.

## Purpose

The Strategic Rationale model looks at each actor and shows what they want to achieve and what they need to do. It identifies their goals, tasks and resources, and shows how these elements contribute to one another.

This model is based on the two main functions currently described in the group plan:

- Customer multi-vendor ordering and checkout
- Producer fulfilment and the weekly settlement

It also includes a small number of goals, softgoals, tasks and resources added after looking at the legal, ethical, social and professional considerations for BRFN (see below).

## Main actors and their rationale

### Customer

**Goals**
  - Buy products from local producers
  - Receive the correct items

**SoftGoal**
  - Have a clear ordering experience
  - Receive reliable order updates
  - Understand the order, total cost and progress
  - Make informed choices using clear food information

**Tasks**
  - Browse products
  - Check product availability
  - Create a basket
  - Complete checkout
  - Review order updates

**Resources**
  - Product details
  - Prices and availability information
  - Order information

### BRFN Marketplace

**Goals**
  - Coordinate multi-vendor orders
  - Support producer fulfilment
  - Keep accurate payment and settlement records

**SoftGoal**
  - Reliable order processing
  - Accurate financial records
  - Clear communication between customers and producers
  - Protect customer and producer personal information
  - Provide clear and transparent order information
  - Provide an accessible and understandable marketplace
  - Support safe, informed choices and traceability

**Tasks**
  - Validate customer baskets
  - Split orders between producers
  - Check the 48hour preparation lead time
  - Send order requests to producers
  - Process producer responses
  - Coordinate customer payments
  - Calculate the 5% commission
  - Coordinate weekly settlements
  - Restrict access to account, order and settlement records
  - Display relevant food information and link product, producer and order records for traceability
  - Show the producer-level order breakdown, applicable charges and order changes clearly
  - Check accessibility of important customer and producer journeys

**Resources**
  - Customer orders
  - Producer details and product availability
  - Producer responses
  - Payment results
  - Fulfilment and settlement records

### Producer

**Goals**
  - Receive and fuflil orders
  - Get paid accurately
  - Keep product listings up to date
  - Provide accurate product information

**SoftGoal**
  - Receive clear order and fulfilment information
  - Receive reliable settlement details

**Tasks**
  - Update product information and availability
  - Respond to order requests
  - Accept, partially accept or reject sub-orders
  - Prepare accepted orders
  - Arrange delivery or collection
  - Review weekly statements
  - Maintain accurate product and food information, including allergen, date and origin details where they apply

**Resources**
  - Product and stock information
  - Current product and food information
  - Order details
  - Settlement information

### Payment Service

**Goals**
  - Process customer payments
  - Process producer payouts

**SoftGoal**
  - Reliable transaction processing
  - Accurate transaction results

**Tasks**
  - Receive payment requests
  - Process transactions
  - Return success or failure results
  - Process payout requests

**Resources**
  - Payment and payout requests
  - Transaction results
  - Payout details

### BRFN Administrator

**Goals**
  - Help keep the marketplace running
  - Resolve operational problems
  - Investigate reported food-quality incidents

 **SoftGoal**
  - Keep records accurate
  - Deal with issues effectively

**Tasks**
  - Investigate producer not responding
  - Handle disputes
  - Investigate fulfilment problems
  - Look into settlement issues
  - Review relevant product, producer and order records and record the outcome

**Resources**
  - Order records
  - Producer details
  - Dispute information
  - Settlement records

## How relationships are used in the SR model

The SR model uses different relationships to show how each actor works towards their goals. Decomposition is used to break down a larger task or goal into smaller parts. For example, completing checkout involves creating a basket, checking product availability and confirming the order. Relationships to show how a task helps achieve a goal. For example, splitting orders between producers helps the marketplace coordinate multi-vendor orders. Contribution relationships show how a task or resource helps achieve a desired outcome. For example, sending clear order notifications helps improve communication between the marketplace and producers.

These relationships help show how each actor's tasks and resources support their goals and desires.

The legal, ethical, social and professional considerations added these relationships:
- Producer: maintaining accurate food information helps achieve providing accurate product information.
- Marketplace: displaying food information and linking records helps support safe, informed choices and traceability.
- Marketplace: showing the order breakdown and charges helps provide clear and transparent order information. The customer softgoal of understanding the order depends on the marketplace for this.
- Marketplace: restricting access to records helps protect personal information.
- Marketplace: checking the accessibility of key journeys helps provide an accessible and understandable marketplace.
- Administrator: reviewing the records and recording the outcome helps achieve investigating food-quality incidents.

Links in the SR model cannot cross from one actor to another, so where a customer or producer relies on the marketplace the relationship is drawn as a dependency. These match the dependencies in the SD model. The customer softgoals depend on the marketplace tasks for clear food information and the order breakdown. The marketplace task that displays food information depends on the producer for accurate food information. The marketplace goal of resolving operational problems depends on the administrator to investigate food-quality incidents. Customers and producers depend on the marketplace for secure personal information and an accessible, understandable marketplace.

### Consistency with the other models

The SR model should match the other models created by the group. The Strategic Dependency model shows which actors depend on each other and what they need, while the Strategic Rationale model looks at each actor's goals, tasks and resources in more detail. The Strategic BPMN model gives an overview of the business processes and responsibilities, and the Operational BPMN models show the detailed steps, decisions and interactions involved in those processes. The Camunda workflows are then used to implement the agreed processes.

If a responsibility or process changes in one of the other models, we should check whether the SR model also needs updating. This will help keep the models consistent as the project develops.

## Legal, ethical, social and professional considerations

The SR model was checked against the legal, ethical, social and professional considerations that apply to BRFN. The aim was to show why each actor does the tasks, not to add a long list of separate requirements.

| Consideration | Where it appears in the SR | Why it matters |
|---|---|---|
| Data protection | Marketplace softgoal to protect personal information, supported by the task to restrict access to records | UK data protection law expects privacy to be built in from the design stage, with only needed data collected and access restricted (source 1) |
| Food information and allergens | Producer task to maintain accurate food information. Marketplace task to display it and link records. Customer softgoal to make informed choices | The food business is responsible for accurate allergen information, which has to be available before purchase and at delivery for food sold online (source 2) |
| Clear information for customers | Marketplace task to show the order breakdown, charges and changes. Customer softgoal to understand the order | Consumer law expects clear and accurate information, including prices (source 3) |
| Accessibility | Marketplace task to check accessibility of key journeys, supporting its accessibility softgoal | WCAG 2.2 is the standard to check against (source 4) |
| Incident handling and professional responsibility | Administrator goal to investigate food-quality incidents, with a task to review records and record the outcome | Problems need to be dealt with and recorded, which fits the BCS focus on the public interest (source 5) |

- Not every legal or ethical issue is a separate element. Only the ones that an actor genuinely relies on, or works towards, are shown.
- No large set of sustainability goals. Sustainability, product origin and surplus food are already part of the project, so they stay in the existing model if they are in scope.
- The marketplace is not shown as guaranteeing food safety or checking every producer statement. The producer supplies the information and the marketplace displays it and keeps it traceable.
- The prototype uses simulated payments and test data, not real personal or financial data.

## Strategic Rationale Model Diagram

This diagram demonstrates the goals/ softgoals/ tasks/ resources that each actor wants to achieve and need to do.

![Strategic Rationale Model](SRdiagram.png)

### Sources

1. ICO – Data protection by design and by default: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-by-design-and-by-default/
2. Food Standards Agency – Food allergen labelling and information requirements: https://www.gov.uk/government/publications/food-allergen-labelling-and-information-requirements-technical-guidance/food-allergen-labelling-and-information-requirements-technical-guidance
3. CMA – Selling goods and services: complying with consumer law: https://www.gov.uk/guidance/selling-products-and-services-complying-with-consumer-protection-law
4. W3C – Web Content Accessibility Guidelines (WCAG) 2.2: https://www.w3.org/TR/WCAG/
5. BCS – Code of Conduct: https://cdn.bcs.org/bcs-org-media/2211/bcs-code-of-conduct.pdf

