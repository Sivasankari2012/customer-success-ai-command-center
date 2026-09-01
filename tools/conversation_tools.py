from agentspan.agents import tool


CONVERSATIONS = {

    "CUST-4821": {
        "customer_id": "CUST-4821",
        "channel": "#sekro",
        "messages": [
            {
                "user": "bob@sekro.com",
                "text": "Hey, our exports have been failing since Tuesday.",
                "timestamp": "2026-08-28 09:12",
            },
            {
                "user": "jane@yourcompany.com",
                "text": "Looking into it now!",
                "timestamp": "2026-08-28 09:15",
            },
            {
                "user": "bob@sekro.com",
                "text": "Still broken — our CFO is asking questions.",
                "timestamp": "2026-08-28 10:03",
            },
        ],
    },

    "CUST-1937": {
        "customer_id": "CUST-1937",
        "channel": "#novatech",
        "messages": [
            {
                "user": "anna@novatech.com",
                "text": "Everything is working well. We just wanted to ask about the new reporting feature.",
                "timestamp": "2026-08-28 11:20",
            }
        ],
    },

    "CUST-2746": {
        "customer_id": "CUST-2746",
        "channel": "#bluepeak",
        "messages": [
            {
                "user": "david@bluepeak.com",
                "text": "We've been experiencing slow processing during peak hours.",
                "timestamp": "2026-08-28 08:45",
            },
            {
                "user": "sarah@yourcompany.com",
                "text": "Our engineering team is investigating the performance issue.",
                "timestamp": "2026-08-28 09:10",
            },
        ],
    },

    "CUST-3589": {
        "customer_id": "CUST-3589",
        "channel": "#finedge",
        "messages": [
            {
                "user": "raj@finedge.com",
                "text": "Could someone help us configure our monthly reports?",
                "timestamp": "2026-08-28 14:05",
            }
        ],
    },

    "CUST-4162": {
        "customer_id": "CUST-4162",
        "channel": "#cloudcore",
        "messages": [
            {
                "user": "lisa@cloudcore.com",
                "text": "Thanks for the quick support. Everything looks good now.",
                "timestamp": "2026-08-28 16:30",
            }
        ],
    },
}


@tool
def get_slack_data(customer_id: str) -> dict:
    """
    Get recent customer conversation history.
    Mock Slack conversation data.
    """

    return CONVERSATIONS.get(
        customer_id,
        {
            "customer_id": customer_id,
            "channel": "unknown",
            "messages": [],
        },
    )