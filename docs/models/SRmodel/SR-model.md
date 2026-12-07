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

## Main actors and their rationale

l e s p:
Softgoal - Protect customer and producer personal information
Task - Restrict access to account order and settlement records
Task - Display relevant food information and link product, producer and orde records for traceability
Softgoal - Provide clear and transparent order information
Task - Show the producer level order breakdown applicable charges and order changes clearly.
Softgoal - Provide an accessible and understandable marketplace

### Customer

**Goals**
  - Buy products from local producers
  - Receive the correct items

**SoftGoal**
  - Have a clear ordering experience
  - Receive reliable order updates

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

**Tasks**
  - Validate customer baskets
  - Split orders between producers
  - Check the 48hour preparation lead time
  - Send order requests to producers
  - Process producer responses
  - Coordinate customer payments
  - Calculate the 5% commission
  - Coordinate weekly settlements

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

**Resources**
  - Product and stock information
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

 **SoftGoal**
  - Keep records accurate
  - Deal with issues effectively

**Tasks**
  - Investigate producer not responding
  - Handle disputes
  - Investigate fulfilment problems
  - Look into settlement issues

**Resources**
  - Order records
  - Producer details
  - Dispute information
  - Settlement records

## How relationships are used in the SR model

The SR model uses different relationships to show how each actor works towards their goals. Decomposition is used to break down a larger task or goal into smaller parts. For example, completing checkout involves creating a basket, checking product availability and confirming the order. Relationships to show how a task helps achieve a goal. For example, splitting orders between producers helps the marketplace coordinate multi-vendor orders. Contribution relationships show how a task or resource helps achieve a desired outcome. For example, sending clear order notifications helps improve communication between the marketplace and producers.

These relationships help show how each actor's tasks and resources support their goals and desires.

### Consistency with the other models

The SR model should match the other models created by the group. The Strategic Dependency model shows which actors depend on each other and what they need, while the Strategic Rationale model looks at each actor's goals, tasks and resources in more detail. The Strategic BPMN model gives an overview of the business processes and responsibilities, and the Operational BPMN models show the detailed steps, decisions and interactions involved in those processes. The Camunda workflows are then used to implement the agreed processes.

If a responsibility or process changes in one of the other models, we should check whether the SR model also needs updating. This will help keep the models consistent as the project develops.

## Strategic Rationale Model Diagram

This diagram demonstrates the goals/ softgoals/ tasks/ resources that each actor wants to achieve and need to do.

![Strategic Rationale Model](SRdiagram.png)
