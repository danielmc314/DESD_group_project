# DESD Group Project – Bristol Regional Food Network Marketplace

## 1. Project Overview

This project is being developed as part of the Distributed and Enterprise Software Development (DESD) module group project for Computer Science.

The aim is to develop a marketplace for the Bristol Regional Food Network (aka BRFN), connecting local food producers with customers.
The BRFN system allows producers to manage their products and availability, whilst customers can browse products and place orders from multiple producers seamlessly.

Task 1 covers the modelling and process automation.
It goes from the i* models, to the strategic BPMN, to the operational BPMN, to the executable Camunda processes.
This work will be carried forward into the final product in Task 2.

## 2. Main Features

The main features planned for the system include:

- **Product management:** Producers can add, update and remove product listings.
- **Product browsing and search:** Customers can browse products by categories and search for specific items.
- **User accounts:** Registration and login system for customers and producers.
- **Multi-vendor ordering:** Customers can place orders containing products from different producers and BRFN will work as the middleman.
- **Order management:** Orders are split into separate sub-orders for each producer.
- **Payments and settlements:** The system calculates the 5% BRFN commission fee and supports weekly producer settlements using simulated payment services.
- **Food safety and traceability:** Product and order information supports food safety and traceability requirements for BRFN Administrators and customers.

## 3. Main Users

The system has five main actors:

| Actor | Description |
|---|---|
| BRFN Marketplace | Coordinates orders, payments, and services. |
| BRFN Administrator | Manages the marketplace and helps resolve operational problems and disputes. |
| Customer | Browses products and places orders on the site. |
| Producer | Manages product listings and inventory, and fulfils orders. |
| Payment Service | Processes simulated payments and payouts. |

## 4. Project Scope

The project focuses on two major functionalities, which are being built as executable Camunda processes.

**1. Customer multi-vendor ordering and checkout**
- The marketplace checks stock and best-before dates for the items in the basket.
- If an item is unavailable, the customer can amend the order.
- The order is grouped and totalled for each producer.
- The customer confirms the order and pays. A declined payment can be retried or cancelled.
- The confirmed order is sent to the relevant producers.

**2. Producer order fulfilment and weekly settlement**
- The producer receives the order, prepares it and marks it as delivered or collected.
- Shortages, cancellations and refunds are handled, and the customer and producer are notified.
- Producers are paid weekly, and can update their bank details if a payout fails.


## 5. Models

The models are linked in this order:

i* SD and SR models → strategic BPMN → operational BPMN → Camunda processes

The links between them are shown in `docs/traceability.md`.

| Model | What it shows | Location |
|---|---|---|
| i* Strategic Dependency (SD) | Who relies on who, and for what | `docs/models/SDmodel/` |
| i* Strategic Rationale (SR) | Why each actor does what it does | `docs/models/SRmodel/` |
| Strategic BPMN | The main business processes of BRFN | `docs/models/oldModels/` |
| Operational BPMN – multi-vendor ordering | Detailed process for functionality 1 | `docs/models/BPMNmodels/operationalModel.bpmn` |
| Operational BPMN – fulfilment | Detailed process for functionality 2 | `docs/models/BPMNmodels/FWS.bpmn` |
| Camunda Forms | The forms used by the user tasks | `docs/models/BPMNforms/` |

The SD and SR models were made in piStar. The `.txt` files can be opened in piStar, and the `.png` files are the exported diagrams. Each model folder also has a markdown file explaining the model.

Process variables and business rules are in `docs/process-variables-business-logic.md`.

## 6. Legal, Ethical, Social and Professional Considerations

These were looked at when updating the SD and SR models, and they are linked to the BPMN and Camunda processes.
The full explanation, with sources, is in `docs/legal-ethical-social-professional.md`.

| Consideration | Where it appears |
|---|---|
| Data protection | Personal information handled securely, and the task to restrict access to records |
| Food information and allergens | Accurate food information from producers, displayed by the marketplace |
| Clear information for customers | Clear order breakdown, prices and charges |
| Accessibility | An accessible and understandable marketplace |
| Incident handling | The administrator investigates reported food-quality incidents |

Payments use a simulated payment service only, so no real payment or card data is used.

## 7. Technologies Used

- Programming language: Python
- Frontend: TBD
- Backend: TBD
- Database: In progress
- Workflow modelling and automation: BPMN and Camunda 8 (Camunda Modeler, Camunda Forms)
- i* modelling: piStar
- Version control: Git and GitHub
- Testing: Test cases for the BPMN script tasks (see section 11)

## 8. Project Structure

A brief overview of the repository:

```text
DESD/
├── docs/
│   ├── contributions/
│   ├── models/
│   │   ├── BPMNforms/
│   │   ├── BPMNmodels/
│   │   ├── SDmodel/
│   │   ├── SRmodel/
│   │   └── oldModels/
│   ├── scripts/
│   ├── legal-ethical-social-professional.md
│   ├── meeting-notes.md
│   ├── process-variables-business-logic.md
│   └── traceability.md
├── src/
├── tests/
├── Plan.md
├── SPRINT3.md
└── README.md
```

* Update this structure if folders or files change.

## 9. Installation and Setup

You will need:
- Python 3.10 or later
- Camunda Modeler
- A Camunda 8 cluster, either running locally or on Camunda SaaS
- A browser for piStar: https://www.cin.ufpe.br/~jhcp/pistar/

```bash
git clone [repository URL]
```

Install the Python packages:

```bash
pip install pyzeebe python-dotenv
pip install camunda-orchestration-sdk
```

Create a `.env` file for your Camunda connection details. This file is ignored by git, so credentials are not committed. A local cluster uses `ZEEBE_ADDRESS` (default `localhost:26500`). A SaaS cluster uses the cluster ID and client details from Camunda.

## 10. Running the Application

1. Open the `.bpmn` files in Camunda Modeler and deploy them to the cluster. Deploy the forms from `docs/models/BPMNforms/` with them.
2. Start the multi-vendor ordering process with `docs/models/BPMNmodels/multiVendorOrderBPMN/python/start_customer.py`. It sends a sample customer order.
3. Start the fulfilment workers with `python docs/scripts/fulfilmentScript.py`.
4. Send a sample confirmed order to the fulfilment process with `python docs/scripts/startOrder.py`.
5. Complete the user tasks in Camunda Tasklist and follow the instances in Operate.

The fulfilment script has settings for mock data. `MOCK_STOCK`, `MOCK_REFUND_FAIL` and `MOCK_ITEM_PRICE` can be set in `.env` to test the shortage and refund paths.

## 11. Testing

The project includes testing for important system functionalities, including:

- Product stock and availability.
- Best-before date checks.
- The list of unavailable items.
- Order validation results.

14 test cases have been run on the BPMN script tasks, and all have passed. These test the script tasks one at a time. They are not a full end-to-end run.

See `tests/test-cases.md` for the current test cases.

## 12. Project Documentation

Further project documentation can be found in the following files:

- `Plan.md` – Project planning, scope, requirements and sprint information.
- `SPRINT3.md` – Sprint 3 task tracker.
- `docs/models/` – i* models, strategic BPMN, operational BPMN and Camunda Forms.
- `docs/process-variables-business-logic.md` – Process variables, gateways and business rules.
- `docs/traceability.md` – How the i* models, BPMN models and Camunda processes link together.
- `docs/legal-ethical-social-professional.md` – Legal, ethical, social and professional considerations.
- `docs/contributions/` – Group contribution records and the contributions matrix.
- `docs/meeting-notes.md` – Meeting notes and project decisions.
- `tests/test-cases.md` – Project test cases.

## 13. Use of Generative AI

Generative AI was used in parts of this project. This is recorded here as the assessment brief asks for AI use to be outlined.

| Area | Tool | How it was used |
|---|---|---|
| README | ChatGPT/ Claude | Drafted what should be included in the README |
| Formatting for Markdown files | ChatGPT/ Claude | Converting tables/ lists/ things from word documents into the markdown files scattered around this project's documentation |

## 14. Development Team

| Member | Main work in Sprint 3 |
|---|---|
| Wayne Tong | Second functionality in Camunda, alternative paths and exception handling |
| Zay Yar Kyaw | BPMN testing and test cases |
| Daniel Mcnamara | Project manager for Sprint 3, multi-vendor ordering operational BPMN, repository checks |
| John Robinson | i* SD and SR models, README and documentation |


## 15. Project Status

This project is being developed as part of the DESD group assessment. Both major functionalities have been modelled in BPMN and are being finished and tested in Camunda. The database is currently being created, and the frontend and backend will be developed in Task 2.