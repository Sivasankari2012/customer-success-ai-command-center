from tools.customer_tools import get_hubspot_data
from tools.conversation_tools import get_slack_data
from tools.support_tools import open_zendesk_ticket
from tools.escalation_tools import escalate


def investigate_customer(customer_id: str):
    print("=" * 70)
    print("CUSTOMER SUCCESS AI AGENT - LOCAL DEMO")
    print("=" * 70)

    # ---------------------------------------------------------
    # 1. Customer / CRM lookup
    # ---------------------------------------------------------
    customer = get_hubspot_data(customer_id)

    print("\n[1] CUSTOMER DATA")
    print(customer)

    # ---------------------------------------------------------
    # 2. Conversation lookup
    # ---------------------------------------------------------
    conversation = get_slack_data(customer_id)

    print("\n[2] CONVERSATION DATA")
    print(conversation)

    # ---------------------------------------------------------
    # 3. Analyze customer situation
    # ---------------------------------------------------------
    messages = conversation.get("messages", [])

    issue = "Unknown issue"

    if messages:
        issue = messages[0].get("text", issue)

    health_score = customer.get("health_score", 0)
    contract_value = customer.get("contract_value", 0)

    # Business impact assessment
    if contract_value >= 40000 and health_score < 70:
        risk = "HIGH"
        business_impact = (
            "Potential impact to an enterprise customer with "
            "significant contract value and declining account health."
        )
    else:
        risk = "MEDIUM"
        business_impact = (
            "Customer issue requires investigation and support follow-up."
        )

    # ---------------------------------------------------------
    # 4. Decide action
    # ---------------------------------------------------------
    if risk == "HIGH":

        action = "Open Zendesk ticket and escalate to human Customer Success."

        ticket = open_zendesk_ticket(
            subject=f"Urgent export failure - {customer_id}",
            description=(
                f"Customer {customer_id} ({customer.get('company')}) "
                f"reports export failures. CFO is asking about the issue. "
                f"Contract value: ${contract_value}."
            ),
            priority="high",
        )

        escalation = escalate(
            reason=(
                "High-value enterprise customer experiencing an unresolved "
                "export failure with executive-level visibility."
            ),
            recommended_action=(
                "Review the Zendesk ticket immediately and assign a "
                "Customer Success representative."
            ),
        )

    else:
        action = "Open support ticket for investigation."
        ticket = open_zendesk_ticket(
            subject=f"Customer issue - {customer_id}",
            description=issue,
            priority="medium",
        )
        escalation = None

    # ---------------------------------------------------------
    # 5. Final result
    # ---------------------------------------------------------
    result = {
        "Customer": customer.get("company"),
        "Customer ID": customer_id,
        "Issue": issue,
        "Customer Context": {
            "Plan": customer.get("plan"),
            "Contract Value": contract_value,
            "Health Score": health_score,
        },
        "Business Impact": business_impact,
        "Risk": risk,
        "Action": action,
        "Zendesk Ticket": ticket,
        "Human Escalation": escalation,
        "Next Step": (
            "Customer Success representative should review the issue "
            "and coordinate resolution."
        ),
    }

    print("\n" + "=" * 70)
    print("FINAL CUSTOMER SUCCESS ASSESSMENT")
    print("=" * 70)

    for key, value in result.items():
        print(f"\n{key}:")
        print(value)

    return result


if __name__ == "__main__":
    investigate_customer("CUST-4821")