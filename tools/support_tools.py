from agentspan.agents import tool
@tool
def open_zendesk_ticket(
    subject: str,
    description: str,
    priority: str = "high"
) -> dict:
    """
    Create a mock Zendesk support ticket.
    The ticket represents an action that the AI agent
    can take after analyzing the customer situation.
    """
    return {
        "ticket_id": "ZD-99182",
        "subject": subject,
        "description": description,
        "priority": priority,
        "status": "open",
    }