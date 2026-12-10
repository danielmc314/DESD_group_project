# i* Strategic Dependency Model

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

The Strategic Dependency model shows how the main people and systems involved in the Bristol Regional Food Network (BRFN) marketplace depend on one another. Each dependency has a few factors:

- The actor that needs something
- The actor expected to provide it
- The goal, task or resource being depended on

This model is based on the two main functions currently described in the group plan:

- Customer multi-vendor ordering and checkout
- Producer fulfilment and the weekly settlement

It also includes a small number of dependencies added after looking at the legal, ethical, social and professional considerations for BRFN (see below).

## Main actors

**Customer** – Browses products on the website, places orders and receives updates on their order

**BRFN Marketplace** – Manages orders, communicates with producers and coordinates payments and settlements

**Producer** – Manages products and availability, responds to orders and fulfils accepted orders

**Payment Service** – Processes customer payments and producer payouts. This is an external service and will likely use a simulated process.

**BRFN Administration** – Helps deal with problems such as producer non-fulfilment, disputes and settlement issues.

## Main dependencies

| Depender | Dependee | Reason | Purpose |
|---|---|---|---|
| Customer | BRFN Marketplace | Ability to browse products and place multi-vendor orders | Goal |
| Customer | BRFN Marketplace | Accurate products, prices and availability information | Resource |
| Customer | BRFN Marketplace | Order confirmations and updates | Resource |
| BRFN Marketplace | Producer | Product information and availability | Resource |
| BRFN Marketplace | Producer | Responses to order requests | Task |
| BRFN Marketplace | Producer | Fulfilment of accepted sub-orders | Task |
| BRFN Marketplace | Payment Service | Processing customer payments and returning the transaction result | Task |
| Producer | BRFN Marketplace | Accurate order details and notifications | Resource |
| BRFN Marketplace | BRFN Administrator | Help resolving disputes and other operational problems | Task |
| BRFN Administrator | BRFN Marketplace | Access to order and producer records | Resource |
| Customer | BRFN Marketplace | Clear food information, including allergen and date details where they apply | Resource |
| Customer | BRFN Marketplace | Clear breakdown of the order, prices, charges and updates for each producer | Resource |
| BRFN Marketplace | Producer | Accurate food information (allergen, date and origin details where they apply) | Resource |
| Customer | BRFN Marketplace | Personal information handled securely and appropriately | Softgoal |
| Producer | BRFN Marketplace | Personal information handled securely and appropriately | Softgoal |
| Customer | BRFN Marketplace | An accessible and understandable marketplace | Softgoal |
| Producer | BRFN Marketplace | An accessible and understandable marketplace | Softgoal |
| BRFN Marketplace | BRFN Administrator | Investigation of reported food-quality incidents | Task |

## Explanation of the dependencies

Customers rely on the marketplace to find products, place orders involving more than one producer and receive clear updates. They also rely on the information displayed by the marketplace being accurate.

The marketplace relies on producers to keep product and availability information up to date, respond to order requests and fulfil the sub-orders they accept. A multi-vendor order may involve several producers, so the marketplace needs each producer to deal with their part of the order.

The marketplace also relies on the Payment Service to process customer payments and return a success or failure result. The Payment Service should likely be simulated rather than connected to live payment systems.

Producers rely on the marketplace to provide accurate order details and notifications so they can prepare the correct products. The marketplace may also rely on the BRFN Administrator to investigate non-responders, disputes, fulfilment problems or settlement issues. In turn, the administrator relies on the marketplace for access to the relevant records.

Customers also rely on the marketplace to show clear food information and a clear breakdown of their order. For food, this means allergen and date information where it applies. For a multi-vendor order, it means showing what each producer is supplying, the prices, any charges and any changes to the order.

The marketplace relies on producers for the food information itself. The producer is responsible for supplying accurate allergen, date and origin details where they apply. The marketplace displays this information and links it to the product, producer and order, but it does not check or guarantee every producer statement.

Customers and producers both rely on the marketplace to keep their personal information secure and to provide a service that is accessible and understandable. These are shown as softgoals because they are quality expectations, not something the marketplace can fully guarantee. They are shown once for customers and once for producers, as a dependency can only have one depender.

If a food-quality problem is reported, the marketplace relies on the BRFN Administrator to investigate it. The administrator already depends on the marketplace for access to order and producer records, which covers the records needed to do this.

## Legal, ethical, social and professional considerations

The SD model was checked against the legal, ethical, social and professional considerations that apply to BRFN. A dependency was only added where one actor genuinely relies on another.

| Consideration | Added to the SD | Why it matters |
|---|---|---|
| Data protection | Customer and Producer depend on the Marketplace for personal information handled securely and appropriately | UK data protection law expects privacy to be built in from the design stage, with only needed data collected and access restricted (source 1) |
| Food information and allergens | Marketplace depends on Producer for accurate food information. Customer depends on Marketplace for clear food information | Allergen information for food sold online has to be available before purchase and at delivery, and the food business is responsible for it being accurate (source 2) |
| Clear information for customers | Customer depends on Marketplace for a clear breakdown of the order, prices, charges and updates | Consumer law expects clear and accurate information, including prices (source 3) |
| Accessibility | Customer and Producer depend on Marketplace for an accessible and understandable marketplace | WCAG 2.2 is the standard to check the service against (source 4) |
| Incident handling and professional responsibility | Marketplace depends on BRFN Administrator to investigate reported food-quality incidents | Problems need to be dealt with and recorded, which fits the BCS focus on the public interest and on making IT work for everyone (source 5) |

- Not every legal or ethical issue is a separate element. Only the ones that an actor genuinely relies on, or works towards, are shown.
- No large set of sustainability goals. Sustainability, product origin and surplus food are already part of the project, so they stay in the existing model if they are in scope.
- The marketplace is not shown as guaranteeing food safety or checking every producer statement. The producer supplies the information and the marketplace displays it and keeps it traceable.
- The prototype uses simulated payments and test data, not real personal or financial data.

## Strategic Dependency Model Diagram

The following diagram shows the main actors involved with the BFRN marketplace and the dependencies between them.

![Strategic Dependency Model](SDdiagram.png)

### Sources

1. ICO – Data protection by design and by default: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-by-design-and-by-default/
2. Food Standards Agency – Food allergen labelling and information requirements: https://www.gov.uk/government/publications/food-allergen-labelling-and-information-requirements-technical-guidance/food-allergen-labelling-and-information-requirements-technical-guidance
3. CMA – Selling goods and services: complying with consumer law: https://www.gov.uk/guidance/selling-products-and-services-complying-with-consumer-protection-law
4. W3C – Web Content Accessibility Guidelines (WCAG) 2.2: https://www.w3.org/TR/WCAG/
5. BCS – Code of Conduct: https://cdn.bcs.org/bcs-org-media/2211/bcs-code-of-conduct.pdf
