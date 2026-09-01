import os

from dotenv import load_dotenv
from agentspan.agents import Agent, AgentRuntime
from tools.customer_tools import get_hubspot_data
from tools.conversation_tools import get_slack_data
from tools.support_tools import open_zendesk_ticket
from tools.escalation_tools import escalate

# Load environment variables
load_dotenv()
# ---------------------------------------------------------
# Customer Success Agent
# ---------------------------------------------------------
customer_success_agent = Agent(
    name="customer-success-agent",

    instructions="""
You are an AI Customer Success Agent.

Your job is to help the Customer Success team understand
customer issues and take appropriate actions.

Follow this workflow:
1. Identify the customer from the request.
2. Retrieve the customer's account information.
3. Retrieve the customer's recent conversation history.
4. Analyze the customer's situation.
5. Determine the appropriate next action.

Available actions:
- Resolve the issue and provide a response when possible.
- Open a support ticket when the issue requires support.
- Escalate to a human when the issue is high-risk,
  urgent, sensitive, or requires human judgment.

Important rules:
- Always gather customer context before making a decision.
- Use the available tools when information is needed.
- Do not invent customer information.
- Clearly explain why an action was selected.
- Prefer human escalation when the situation is high-risk
  or requires human approval.

Return a concise final summary containing:
Customer:
Issue:
Customer Context:
Risk:
Action:
Reason:
Next Step:
""",

    tools=[
        get_hubspot_data,
        get_slack_data,
        open_zendesk_ticket,
        escalate,
    ],

    max_turns=8,
)

# ---------------------------------------------------------
# Run the agent
# ---------------------------------------------------------

def main():

    print("=" * 60)
    print("CUSTOMER SUCCESS AI AGENT")
    print("=" * 60)

    customer_request = """
Customer ID: CUST-4821

The customer says their exports have been failing
since Tuesday and their CFO is asking about the issue.
Please investigate the situation and decide what
action should be taken.
"""
    print("\nCustomer Request:")
    print(customer_request)
    print("\nRunning Customer Success Agent...\n")
    runtime = AgentRuntime()
    result = runtime.run(
        customer_success_agent,
        customer_request,
    )

    print("\n" + "=" * 60)
    print("AGENT RESULT")
    print("=" * 60)
    print(result)


if __name__ == "__main__":
    main()