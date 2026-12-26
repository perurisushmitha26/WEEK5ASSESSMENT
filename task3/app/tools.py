
from google.genai import types


# TOOL 1: GET ORDER STATUS
def get_order_status(order_id: str):

    orders = {
        "ORD1001": {
            "order_id": "ORD1001",
            "status": "Shipped",
            "delivery": "Tomorrow"
        },
        "ORD1002": {
            "order_id": "ORD1002",
            "status": "Processing",
            "delivery": "In 3 days"
        },
        "ORD1003": {
            "order_id": "ORD1003",
            "status": "Delivered",
            "delivery": "Completed"
        }
    }

    if order_id not in orders:
        raise ValueError(f"Order {order_id} not found")

    return orders[order_id]


# TOOL 2: GET CUSTOMER
def get_customer(customer_id: str):

    customers = {
        "CUST101": {
            "customer_id": "CUST101",
            "name": "Rahul",
            "city": "Hyderabad"
        },
        "CUST102": {
            "customer_id": "CUST102",
            "name": "Priya",
            "city": "Chennai"
        }
    }

    if customer_id not in customers:
        raise ValueError(f"Customer {customer_id} not found")

    return customers[customer_id]


# TOOL 3: CALCULATE DISCOUNT
def calculate_discount(amount: float, discount_percent: float):

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")

    discount = amount * discount_percent / 100

    return {
        "original_amount": amount,
        "discount_percent": discount_percent,
        "discount_amount": round(discount, 2),
        "final_price": round(amount - discount, 2)
    }


# TOOL REGISTRY
TOOL_REGISTRY = {
    "get_order_status": get_order_status,
    "get_customer": get_customer,
    "calculate_discount": calculate_discount
}


# GEMINI TOOL SCHEMA
gemini_tool = types.Tool(
    function_declarations=[

        types.FunctionDeclaration(
            name="get_order_status",
            description="Get order status using order ID.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "order_id": {"type": "string"}
                },
                "required": ["order_id"]
            }
        ),

        types.FunctionDeclaration(
            name="get_customer",
            description="Get customer details using customer ID.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "customer_id": {"type": "string"}
                },
                "required": ["customer_id"]
            }
        ),

        types.FunctionDeclaration(
            name="calculate_discount",
            description="Calculate discount and final price.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "amount": {"type": "number"},
                    "discount_percent": {"type": "number"}
                },
                "required": [
                    "amount",
                    "discount_percent"
                ]
            }
        )

    ]
)

