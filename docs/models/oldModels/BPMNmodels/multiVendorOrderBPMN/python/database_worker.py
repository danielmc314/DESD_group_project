import asyncio
from camunda_orchestration_sdk import (
    CamundaAsyncClient,
    SyncJobContext,
    WorkerConfig
)

from database import get_connection


def load_inventory(jon: SyncJobContext) -> dict:

    print("Camunda requested inventory from mysql")

    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
        SELECT vendor_id, vendor_name
        FROM vendors
        """)

        vendors = cursor.fetchall()

        inventory = []

        for vendor in vendors:

            cursor.execute("""
            SELECT product_id, product_name, price, available_stock, best_before_date
            FROM products
            WHERE vendor_id = %s
            """, (vendor["vendor_id"],))

            products = cursor.fetchall()

            vendor_products = []

            for product in products:
                vendor_products.append({
                    "productId": product["product_id"],
                    "productName": product["product_name"],
                    "price": float(product["price"]),
                    "availableStock": product["available_stock"],
                    "bestBeforeDate": (
                        product["best_before_date"].isoformat()
                        if product["best_before_date"]
                        else None
                    )
                })

            inventory.append({
                "vendorId": vendor["vendor_id"],
                "vendorName": vendor["vendor_name"],
                "products": vendor_products
            })

        cursor.close()

        print("Inventory retrived from mysql")

        return {"inventory": inventory}

    finally:
        connection.close()


def record_order(job: SyncJobContext) -> dict:

    variables = job.variables.to_dict()

    customer_order = variables["customerOrder"]
    order_lines = variables["orderLines"]

    order_id = customer_order["orderId"]
    order_date = customer_order["orderDate"]

    fulfilment_date = customer_order["requestedFulfilmentDate"]

    customer_name = variables["customerName"]
    customer_email = variables["customerEmail"]

    order_total = variables["orderTotal"]
    fulfilment_method = variables["fulfilmentMethod"].upper()

    payment_reference = variables["paymentReference"]

    if variables["paymentOutcome"] != "SUCCESS":
        raise ValueError("Payment has not been successful")

    if fulfilment_method not in ("DELIVERY", "COLLECTION"):
        raise ValueError("Invalid fulfilment method")

    delivery_address = variables.get("deliveryAddress")

    if fulfilment_method == "DELIVERY" and not delivery_address:
        raise ValueError("Delivery address is required")

    connection = get_connection()
    cursor = None

    try:
        connection.start_transaction()
        cursor = connection.cursor(dictionary=True)

        # 1. Find or create customer

        cursor.execute("""
            INSERT INTO customers (
                customer_name,
                email
            )
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE
                customer_id = LAST_INSERT_ID(customer_id),
                customer_name = %s
        """, (
            customer_name,
            customer_email,
            customer_name
        ))

        customer_id = cursor.lastrowid

        # Check whether this order has already been recorded

        cursor.execute("""
            SELECT customer_id, payment_reference
            FROM orders
            WHERE order_id = %s
        """, (order_id,))

        existing_order = cursor.fetchone()

        if existing_order:
            if (
                existing_order["customer_id"] != customer_id
                or existing_order["payment_reference"]
                != payment_reference
            ):
                raise ValueError("Conflicting existing order")

            connection.rollback()

            return {
                "orderRecorded": True,
                "databaseCustomerId": customer_id
            }

        # 2. Record order

        cursor.execute("""
            INSERT INTO orders (
                order_id,
                customer_id,
                order_date,
                requested_fulfilment_date,
                order_total,
                order_status,
                payment_reference,
                fulfilment_method
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            order_id,
            customer_id,
            order_date,
            fulfilment_date,
            order_total,
            "PAID",
            payment_reference,
            fulfilment_method
        ))

        # 3. Record individual order items

        for item in order_lines:

            cursor.execute("""
                INSERT INTO order_items (
                    order_id,
                    product_id,
                    quantity,
                    unit_price
                )
                VALUES (%s, %s, %s, %s)
            """, (
                order_id,
                item["productId"],
                item["quantity"],
                item["unitPrice"]
            ))

        # 4. Record delivery address if required

        if fulfilment_method == "DELIVERY":

            cursor.execute("""
                INSERT INTO delivery_addresses (
                    order_id,
                    recipient_name,
                    address_line_1,
                    address_line_2,
                    city,
                    postcode
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                order_id,
                customer_name,
                delivery_address["addressLine1"],
                delivery_address.get("addressLine2"),
                delivery_address["city"],
                delivery_address["postcode"]
            ))

        connection.commit()

        print(f"Order {order_id} recorded successfully")

        return {
            "orderRecorded": True,
            "databaseCustomerId": customer_id
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def update_inventory(job: SyncJobContext) -> dict:

    variables = job.variables.to_dict()

    customer_order = variables["customerOrder"]

    order_id = customer_order["orderId"]

    connection = get_connection()
    cursor = None

    try:
        connection.start_transaction()

        cursor = connection.cursor(dictionary=True)

        # Check whether inventory has already been updated
        # camunda can retry failed jobs, so must ensure stock annot be removed twice by the same order

        cursor.execute("""
            SELECT inventory_updated, order_status
            FROM orders
            WHERE order_id = %s
            FOR UPDATE
        """, (order_id,))

        order = cursor.fetchone()

        if order is None:
            raise ValueError("Order does not exist")

        if order["inventory_updated"]:

            connection.rollback()

            return {"inventoryUpdated": True}

        if order["order_status"] != "PAID":
            raise ValueError("Order has not been paid")

        # Retrieve recorded order items

        cursor.execute("""
            SELECT product_id, SUM(quantity) AS quantity
            FROM order_items
            WHERE order_id = %s
            GROUP BY product_id
            ORDER BY product_id
        """, (order_id,))

        order_items = cursor.fetchall()

        if not order_items:
            raise ValueError("No order items found")

        # Update stock for each purchased product

        for item in order_items:

            product_id = item["product_id"]
            quantity = item["quantity"]

            cursor.execute("""
                UPDATE products
                SET available_stock = available_stock - %s
                WHERE product_id = %s
                AND available_stock >= %s
            """, (
                quantity,
                product_id,
                quantity
            ))

            if cursor.rowcount != 1:
                raise ValueError(
                    f"Insufficient stock for {product_id}"
                )

        # Record that inventory has been updated

        cursor.execute("""
            UPDATE orders
            SET inventory_updated = TRUE
            WHERE order_id = %s
        """, (order_id,))

        connection.commit()

        print(f"Inventory updated for order {order_id}")

        return {
            "inventoryUpdated": True
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def record_vendor_payments(job: SyncJobContext) -> dict:

    variables = job.variables.to_dict()

    customer_order = variables["customerOrder"]
    vendor_payments = variables["vendorPayments"]

    order_id = customer_order["orderId"]

    print(f"Recording vendor payments for {order_id}")

    if not vendor_payments:
        raise ValueError("No vendor payments found")

    connection = get_connection()
    cursor = None

    try:
        connection.start_transaction()

        cursor = connection.cursor(dictionary=True)

        # Check that the order exists and has been paid

        cursor.execute("""
            SELECT order_status, inventory_updated
            FROM orders
            WHERE order_id = %s
            FOR UPDATE
        """, (order_id,))

        order = cursor.fetchone()

        if order is None:
            raise ValueError("Order does not exist")

        if order["order_status"] != "PAID":
            raise ValueError("Order has not been paid")

        if not order["inventory_updated"]:
            raise ValueError("Inventory has not been updated")

        # Record payment owed to each vendor

        for vendor in vendor_payments:

            vendor_id = vendor["vendorId"]
            gross_amount = vendor["subtotal"]
            commission_amount = vendor["commission"]
            net_amount = vendor["payout"]

            print(f"Recording payment for vendor {vendor_id}")

            cursor.execute("""
                INSERT INTO vendor_payments (
                    vendor_id,
                    order_id,
                    gross_amount,
                    commission_amount,
                    net_amount,
                    settlement_status
                )
                VALUES (%s, %s, %s, %s, %s, %s)

                ON DUPLICATE KEY UPDATE
                    payment_id = payment_id

            """, (
                vendor_id,
                order_id,
                gross_amount,
                commission_amount,
                net_amount,
                "PENDING"
            ))

        connection.commit()

        print(
            f"Vendor payments recorded for order {order_id}"
        )

        return {
            "vendorPaymentsRecorded": True
        }

    except Exception as e:
        connection.rollback()
        print(f"Vendor payment worker error: {e}")
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()



async def main():

    async with CamundaAsyncClient(
        configuration={"CAMUNDA_LOAD_ENVFILE": "true"}
    ) as client:

        client.create_job_worker(
            config=WorkerConfig(
                job_type="load-inventory",
                job_timeout_milliseconds=30000
            ),
            callback=load_inventory
        )

        client.create_job_worker(
            config=WorkerConfig(
                job_type="record-order",
                job_timeout_milliseconds=30000
            ),
            callback=record_order,
            execution_strategy="thread"
            )

        client.create_job_worker(
            config=WorkerConfig(
                job_type="update-inventory",
                job_timeout_milliseconds=30000
            ),
            callback=update_inventory,
            execution_strategy="thread"
        )

        print("Database worker started")
        print("Waiting for Camunda jobs...")

        client.create_job_worker(
            config=WorkerConfig(
                job_type="record-vendor-payments",
            job_timeout_milliseconds=30000
        ),
        callback=record_vendor_payments,
        execution_strategy="thread"
    )

        await client.run_workers()


if __name__ == "__main__":
    asyncio.run(main())



            