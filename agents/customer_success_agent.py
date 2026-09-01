from agentspan.agents import Agent, tool

from tools.customer_tools import get_hubspot_data
from tools.conversation_tools import get_slack_data
from tools.support_tools import open_zendesk_ticket
from tools.escalation_tools import escalate


customer_success_agent = Agent(
    name="customer-success-agent",
    instructions="""
You are a professional Customer Success AI Agent.

Your job is to investigate customer issues and decide the appropriate
next action.

Follow this process:

1. Identify the customer ID from the request.
2. Use get_hubspot_data to retrieve the customer's account information.
3. Use get_slack_data to review recent customer conversations.
4. Assess:
   - Customer health
   - Contract value
   - Business impact
   - Urgency
   - Whether the issue is ongoing
5. Decide the appropriate action.
6. If a support ticket is required, use open_zendesk_ticket.
7. If human intervention is required, use escalate.
8. Provide a concise final investigation containing:
   - Customer
   - Issue
   - Business Impact
   - Risk Level
   - Recommended Action
   - Reason

Do not invent customer information. Use the available tools whenever
customer-specific information is required.
""",
    tools=[
        get_hubspot_data,
        get_slack_data,
        open_zendesk_ticket,
        escalate,
    ],
    model="google_gemini/gemini-3.6-flash",
    max_turns=10,
)


if __name__ == "__main__":
    print("Customer Success Agent loaded successfully.")