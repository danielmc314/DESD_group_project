## Group Contributions Log

This document records each group member's individual contributions and progress throughout the DESD sprints. Useful for the current project leader.

Each member is responsible for updating their own section whenever they complete work, make progress or take on new tasks.

### Contribution Updates

Member 1 – (Dan)

---

Date:09/12/2026

Task at hand: develop and implement executable operational BPMN model for multi-vendor customer ordering process ( customer, marketplace, and payment service pool,
integrating Camunda 8 with Python workers, my sql database and third party payment processing using Stripe 

Progress:
- refined operational BPMN model across customer marketplace, payment service and vendor pools.
- implemented dynamic customer order creation using mySQL database to supply product inventory
- developed customer forms for product selection, order amendment, order conformation, checkout through Stripe link and payment results
- implemented stock availability, fulfilmentt date validation, multi-vendor order initilisation using FEEL expressions
- integreated Stripe sandbox testing  for checkout and payment verification
- developed python workers for retrieve inventorys, record orders, update inventory and create vendor payment records
- conducted end to end process testing to resolve issues with variable mismatches, and database integration


Files or Documents Updated:
- Camunda forms
- start_customer.py
- database.py
- database_worker.py
- stripe_worker.py
- stripe_checkout.py
- requirements.txt
- mysql database schema

Issues raised, if any:
- resolved issues with message corelation between pools
- corrected fulfillment date validation
  

Other member comments:

---
