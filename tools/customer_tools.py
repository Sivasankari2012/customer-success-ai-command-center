from agentspan.agents import tool


CUSTOMERS = {
    "CUST-4821": {
        "customer_id": "CUST-4821",
        "company": "Sekro",
        "contract_value": 48000,
        "lifecycle_stage": "customer",
        "health_score": 62,
        "account_owner": "jane@yourcompany.com",
        "plan": "Enterprise",
    },
    "CUST-1937": {
        "customer_id": "CUST-1937",
        "company": "NovaTech",
        "contract_value": 32000,
        "lifecycle_stage": "customer",
        "health_score": 84,
        "account_owner": "michael@yourcompany.com",
        "plan": "Business",
    },
    "CUST-2746": {
        "customer_id": "CUST-2746",
        "company": "BluePeak",
        "contract_value": 75000,
        "lifecycle_stage": "customer",
        "health_score": 48,
        "account_owner": "sarah@yourcompany.com",
        "plan": "Enterprise",
    },
    "CUST-3589": {
        "customer_id": "CUST-3589",
        "company": "FinEdge",
        "contract_value": 18000,
        "lifecycle_stage": "customer",
        "health_score": 71,
        "account_owner": "alex@yourcompany.com",
        "plan": "Business",
    },
    "CUST-4162": {
        "customer_id": "CUST-4162",
        "company": "CloudCore",
        "contract_value": 56000,
        "lifecycle_stage": "customer",
        "health_score": 91,
        "account_owner": "emma@yourcompany.com",
        "plan": "Enterprise",
    },
}


@tool
def get_hubspot_data(customer_id: str) -> dict:
    """
    Get customer account information.

    Mock CRM data representing information
    that could come from HubSpot.
    """

    return CUSTOMERS.get(
        customer_id,
        {
            "customer_id": customer_id,
            "company": "Unknown",
            "contract_value": 0,
            "lifecycle_stage": "unknown",
            "health_score": 0,
            "account_owner": "unknown",
            "plan": "unknown",
        },
    )