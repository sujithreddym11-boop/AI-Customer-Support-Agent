import json
import uuid
from pathlib import Path
from datetime import datetime


# Step 1: Locate project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

ORDERS_FILE = PROJECT_DIR / "data" / "orders.json"
TICKETS_FILE = PROJECT_DIR / "data" / "tickets.json"


# Step 2: Load order database
def load_orders():

    with open(ORDERS_FILE, "r", encoding="utf-8") as file:
        orders = json.load(file)

    return orders


# Tool 1: Track customer order
def track_order(order_id):

    orders = load_orders()

    order_id = order_id.strip().upper()

    if order_id not in orders:
        return {
            "success": False,
            "message": "Order ID not found."
        }

    order = orders[order_id]

    return {
        "success": True,
        "order_id": order_id,
        "product": order["product"],
        "order_status": order["order_status"],
        "estimated_delivery": order["estimated_delivery"]
    }


# Tool 2: Check refund status
def check_refund_status(order_id):

    orders = load_orders()

    order_id = order_id.strip().upper()

    if order_id not in orders:
        return {
            "success": False,
            "message": "Order ID not found."
        }

    order = orders[order_id]

    return {
        "success": True,
        "order_id": order_id,
        "product": order["product"],
        "refund_status": order["refund_status"]
    }


# Tool 3: Create support ticket
def create_support_ticket(issue):

    issue = issue.strip()

    if not issue:
        return {
            "success": False,
            "message": "Issue description is required."
        }

    ticket_id = "TKT-" + uuid.uuid4().hex[:12].upper()

    ticket = {
        "ticket_id": ticket_id,
        "issue": issue,
        "status": "Open",
        "created_at": datetime.now().isoformat()
    }

    if TICKETS_FILE.exists():

        with open(TICKETS_FILE, "r", encoding="utf-8") as file:
            tickets = json.load(file)

    else:
        tickets = []

    tickets.append(ticket)

    with open(TICKETS_FILE, "w", encoding="utf-8") as file:
        json.dump(tickets, file, indent=4)

    return {
        "success": True,
        "ticket_id": ticket_id,
        "status": "Open",
        "message": "Support ticket created successfully."
    }


# Step 3: Test all tools
if __name__ == "__main__":

    print("\nORDER TRACKING TEST:")
    print(track_order("ORD1001"))

    print("\nREFUND STATUS TEST:")
    print(check_refund_status("ORD1002"))

    print("\nINVALID ORDER TEST:")
    print(track_order("ORD9999"))

    print("\nSUPPORT TICKET TEST:")
    print(create_support_ticket(
        "Customer received a damaged laptop."
    ))