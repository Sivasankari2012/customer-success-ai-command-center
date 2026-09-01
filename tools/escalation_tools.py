from agentspan.agents import tool
@tool(approval_required=True)
def escalate(
    reason: str,
    recommended_action: str
) -> dict:
    """
    Escalate the issue to a human Customer Success representative.

    Human approval is required before the escalation
    is considered completed.
    """

    return {
        "status": "escalated",
        "reason": reason,
        "recommended_action": recommended_action,
    }