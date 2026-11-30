# DESD Group Project – Bristol Regional Food Network Marketplace

## 1. Project Overview

This project is being developed as part of the Distributed and Enterprise Software Development (DESD) module group project for Computer Science.

The aim is to develop a marketplace for the Bristol Regional Food Network (referred as BRFN), connecting local food producers with customers. The BFRN system allows producers to manage their products and availability, whilst customers can browse products and place orders from multiple producers seamlessly.

## 2. Main Features

The main features planned for the system include:

- **Product management:** Producers can add, update and remove product listings.
- **Product browsing and search:** Customers can browse products by categories and search for specific items.
- **User accounts:** Registration and login system for customers and producers.
- **Multi-vendor ordering:** Customers can place orders containing products from different producers and BFRN will work as the middleman.
- **Order management:** Orders are split into separate sub-orders for each producer.
- **Payments and settlements:** The system calculates the 5% BRFN commission fee and supports weekly producer settlements using simulated payment services.
- **Food safety and traceability:** Product and order information supports food safety and traceability requirements for BFRN Admins and customers.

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

The project focuses on two main areas:

- Customer multi-vendor ordering and checkout.
- Producer product management, fulfilment requirements and weekly settlements.


## 5. Technologies Used

- Programming language: Python
- Frontend: TBD
- Backend: TBD
- Database: TBD
- Workflow modelling: BPMN and Camunda
- Version control: Git and GitHub
- Testing: TBD

## 6. Project Structure

A brief overview of the repository:

```text
DESD/
├── docs/
│   ├── models/
│   │   ├── BPMNmodels/
│   │   ├── SDmodel/
│   │   └── SRmodel/
│   ├── ContributionsTemplate.md
│   └── MeetingNotes.md
├── scripts/
├── src/
├── tests/
├── Plan.md
└── README.md
```

* Update this structure if folders or files change.

## 7. Installation and Setup


```bash
git clone [repository URL]
```
Softwares you can run files via browser or locally:
- Camunda
- piStar


## 8. Running the Application

[Add the correct commands once the development setup has been agreed and implemented.]

## 9. Testing

The project includes testing for important system functionalities, including:

- Multi-vendor order processing.
- Payment success and failure.
- Calculation of the 5% commission.
- Product availability and stock.
- Order preparation lead times.

See `tests/test-cases.md` for the current test cases.

## 10. Project Documentation

Further project documentation can be found in the following files:

- `Plan.md` – Project planning, scope, requirements and sprint information.
- `docs/models/` – Strategic and operational BPMN and i* models.
- `docs/ContributionsTemplate.md` – Group contribution records.
- `docs/meeting-notes.md` – Meeting notes and project decisions.
- `tests/test-cases.md` – Project test cases.

## 11. Development Team

| Member | Responsibilities TBD |
|---|---|
| Wayne | [Responsibilities] |
| Zay | [Responsibilities] |
| Dan | [Responsibilities] |
| John | [Responsibilities] |

## 12. Project Status

This project is being developed as part of the DESD group assessment. Features, documentation and implementation will be updated throughout the development sprints.