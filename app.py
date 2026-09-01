import streamlit as st

from tools.customer_tools import get_hubspot_data, CUSTOMERS
from tools.conversation_tools import get_slack_data
from tools.support_tools import open_zendesk_ticket
from tools.escalation_tools import escalate


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Customer Success Console",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "app_started": False,
    "selected_customer": None,
    "profile_loaded": False,
    "investigated": False,
    "decision_ready": False,
    "action_taken": False,
    "customer": None,
    "conversation": None,
    "risk": None,
    "business_impact": None,
    "recommendation": None,
    "issue": None,
    "ticket": None,
    "escalation": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

selected_customer = st.session_state.selected_customer

# =========================================================
# CSS
# =========================================================

st.markdown(
    """
    <style>

    .stApp {
        background-color: #f7f8fa;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1400px;
    }

    .app-title {
        font-size: 30px;
        font-weight: 700;
        color: #172033;
        margin-bottom: 3px;
    }

    .app-subtitle {
        font-size: 14px;
        color: #667085;
        margin-bottom: 25px;
    }

    .card {
        background: white;
        border: 1px solid #e4e7ec;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 15px;
    }

    .section-title {
        font-size: 19px;
        font-weight: 650;
        color: #172033;
        margin-top: 15px;
        margin-bottom: 12px;
    }

    .small-label {
        font-size: 12px;
        color: #667085;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .value {
        font-size: 22px;
        font-weight: 650;
        color: #172033;
    }

    .risk-high {
        background: #fff1f0;
        border: 1px solid #fecdca;
        color: #b42318;
        padding: 13px 18px;
        border-radius: 8px;
        font-weight: 700;
        text-align: center;
    }

    .risk-medium {
        background: #fffaeb;
        border: 1px solid #fedf89;
        color: #b54708;
        padding: 13px 18px;
        border-radius: 8px;
        font-weight: 700;
        text-align: center;
    }

    .risk-low {
        background: #ecfdf3;
        border: 1px solid #abefc6;
        color: #067647;
        padding: 13px 18px;
        border-radius: 8px;
        font-weight: 700;
        text-align: center;
    }

    .message {
        background: white;
        border: 1px solid #e4e7ec;
        border-radius: 8px;
        padding: 15px;
        margin-bottom: 10px;
    }

    .message-user {
        font-size: 13px;
        font-weight: 650;
        color: #344054;
    }

    .message-time {
        font-size: 11px;
        color: #98a2b3;
    }

    .workflow-step {
        text-align: center;
        padding: 12px 8px;
        border-bottom: 2px solid #e4e7ec;
        transition: all 0.2s ease;
    }

    .workflow-icon {
        width: 28px;
        height: 28px;
        margin: 0 auto 7px auto;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 13px;
        font-weight: 700;
    }

    .workflow-label {
        font-size: 13px;
        font-weight: 600;
    }

    .workflow-done {
        color: #067647;
        border-bottom: 2px solid #12b76a;
    }

    .workflow-done .workflow-icon {
        background: #ecfdf3;
        border: 1px solid #abefc6;
        color: #067647;
    }

    .workflow-active {
        color: #172033;
        border-bottom: 3px solid #344054;
    }

    .workflow-active .workflow-icon {
        background: #172033;
        color: white;
    }

    .workflow-disabled {
        color: #98a2b3;
        border-bottom: 2px solid #eaecf0;
    }

    .workflow-disabled .workflow-icon {
        background: #f2f4f7;
        border: 1px solid #d0d5dd;
        color: #98a2b3;
    }

    .escalation-success {
        background: #ecfdf3;
        border: 1px solid #abefc6;
        border-radius: 10px;
        padding: 18px 20px;
        margin: 15px 0;
    }

    .escalation-header {
        color: #067647;
        font-size: 18px;
        font-weight: 700;
    }

    .escalation-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 25px;
        height: 25px;
        margin-right: 8px;
        border-radius: 50%;
        background: #12b76a;
        color: white;
        font-size: 13px;
    }

    .escalation-status {
        margin-top: 8px;
        color: #344054;
        font-size: 14px;
    }

    section[data-testid="stSidebar"] {
        border-right: 1px solid #e4e7ec;
    }

    /* Landing screen */
    .landing-wrap {
        text-align: center;
        padding: 90px 20px 40px 20px;
    }

    .landing-badge {
        display: inline-block;
        background: #172033;
        color: white;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        padding: 6px 14px;
        border-radius: 100px;
        margin-bottom: 18px;
    }

    .landing-title {
        font-size: 42px;
        font-weight: 750;
        color: #172033;
        margin-bottom: 12px;
    }

    .landing-subtitle {
        font-size: 16px;
        color: #667085;
        max-width: 560px;
        margin: 0 auto 30px auto;
        line-height: 1.5;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# WELCOME LANDING SCREEN
# =========================================================

if not st.session_state.app_started:

    st.markdown(
        """
        <div class="landing-wrap">
            <div class="landing-badge">AI-Powered</div>
            <div class="landing-title">Welcome to Customer AI Analyzer</div>
            <div class="landing-subtitle">
                Investigate customer accounts, assess business risk, and take
                the right action — all in one streamlined workflow.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, mid, _ = st.columns([1, 0.6, 1])
    with mid:
        if st.button("Get Started →", type="primary", use_container_width=True):
            st.session_state.app_started = True
            st.rerun()

    st.stop()


# =========================================================
# HEADER
# =========================================================

st.markdown('<div class="app-title">Customer Success Console</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="app-subtitle">'
    "Customer intelligence, risk assessment and case management"
    "</div>",
    unsafe_allow_html=True,
)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown("### Customer Success")
    st.caption("Account Investigation")

    customer_ids = list(CUSTOMERS.keys())

    selected = st.selectbox(
        "Customer",
        customer_ids,
        format_func=lambda x: f"{x} — {CUSTOMERS[x]['company']}",
    )

    st.markdown("---")

    if st.button("Open Customer", use_container_width=True):
        st.session_state.selected_customer = selected
        st.session_state.profile_loaded = True
        st.session_state.investigated = False
        st.session_state.decision_ready = False
        st.session_state.action_taken = False
        st.session_state.customer = None
        st.session_state.conversation = None
        st.session_state.ticket = None
        st.session_state.escalation = None
        st.rerun()


# =========================================================
# PROGRESS WORKFLOW
# =========================================================

steps = ["Customer", "Profile", "Investigation", "Decision", "Action"]

if st.session_state.action_taken or st.session_state.ticket is not None or st.session_state.escalation is not None:
    current_stage = 5
elif st.session_state.decision_ready:
    current_stage = 4
elif st.session_state.investigated:
    current_stage = 3
elif st.session_state.profile_loaded:
    current_stage = 2
else:
    current_stage = 1

progress_cols = st.columns(5)

for i, (col, step) in enumerate(zip(progress_cols, steps), start=1):
    with col:
        if i < current_stage:
            icon, css_class = "✓", "workflow-done"
        elif i == current_stage:
            icon, css_class = str(i), "workflow-active"
        else:
            icon, css_class = str(i), "workflow-disabled"

        st.markdown(
            f"""
            <div class="workflow-step {css_class}">
                <div class="workflow-icon">{icon}</div>
                <div class="workflow-label">{step}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# =========================================================
# NO CUSTOMER SELECTED
# =========================================================

if not selected_customer:
    st.info("Select a customer from the left panel to begin an investigation.")
    st.stop()


# =========================================================
# LOAD PROFILE
# =========================================================

if st.session_state.profile_loaded:

    if st.session_state.customer is None:
        st.session_state.customer = get_hubspot_data(selected_customer)

    customer = st.session_state.customer

    # ---- Customer profile ----
    st.markdown(f"## {customer['company']}")
    st.caption(f"Customer ID: {customer['customer_id']}")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown('<div class="small-label">Plan</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="value">{customer["plan"]}</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="small-label">Contract Value</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="value">${customer["contract_value"]:,.0f}</div>', unsafe_allow_html=True)

    with c3:
        st.markdown('<div class="small-label">Health Score</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="value">{customer["health_score"]}/100</div>', unsafe_allow_html=True)

    with c4:
        st.markdown('<div class="small-label">Account Owner</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="value" style="font-size:16px">{customer["account_owner"]}</div>',
            unsafe_allow_html=True,
        )

    st.divider()

    # ---- Investigation trigger ----
    if not st.session_state.investigated:
        st.markdown("### Customer Investigation")
        st.write(
            "Review the customer account before asking the agent "
            "to analyze recent conversations and business risk."
        )

        if st.button("Run Customer Investigation", type="primary"):
            with st.spinner("Reviewing customer account and conversations..."):

                st.session_state.conversation = get_slack_data(selected_customer)
                conversation = st.session_state.conversation
                messages = conversation.get("messages", [])

                if messages:
                    issue = messages[0].get("text", "Unknown issue")
                else:
                    issue = "No active issue detected."

                contract_value = customer["contract_value"]
                health_score = customer["health_score"]

                # ---- Risk assessment ----
                if contract_value >= 40000 and health_score < 70:
                    risk = "HIGH"
                    business_impact = (
                        "High-value enterprise account with declining "
                        "health and an unresolved customer issue."
                    )
                    recommendation = (
                        "Open a high-priority support ticket and "
                        "escalate the case to Customer Success."
                    )
                elif health_score < 75:
                    risk = "MEDIUM"
                    business_impact = (
                        "Customer health requires monitoring and proactive follow-up."
                    )
                    recommendation = "Open a support ticket and monitor the account."
                else:
                    risk = "LOW"
                    business_impact = (
                        "Customer account appears healthy with no major risk signals."
                    )
                    recommendation = "Continue normal customer success monitoring."

                st.session_state.risk = risk
                st.session_state.business_impact = business_impact
                st.session_state.recommendation = recommendation
                st.session_state.issue = issue
                st.session_state.investigated = True

                st.rerun()


# =========================================================
# INVESTIGATION RESULTS
# =========================================================

if st.session_state.investigated:

    customer = st.session_state.customer
    conversation = st.session_state.conversation
    messages = conversation.get("messages", [])
    risk = st.session_state.risk

    st.markdown("## Investigation Results")

    left, right = st.columns([1.6, 1])

    with left:
        st.markdown('<div class="section-title">Customer Issue</div>', unsafe_allow_html=True)
        st.markdown(
            f"""<div class="card">{st.session_state.issue}</div>""",
            unsafe_allow_html=True,
        )

    with right:
        st.markdown('<div class="section-title">Risk Assessment</div>', unsafe_allow_html=True)
        if risk == "HIGH":
            st.markdown('<div class="risk-high">HIGH RISK</div>', unsafe_allow_html=True)
        elif risk == "MEDIUM":
            st.markdown('<div class="risk-medium">MEDIUM RISK</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="risk-low">LOW RISK</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Business Impact</div>', unsafe_allow_html=True)
    st.info(st.session_state.business_impact)

    st.markdown('<div class="section-title">Recent Customer Conversation</div>', unsafe_allow_html=True)

    for message in messages:
        st.markdown(
            f"""
            <div class="message">
                <div class="message-user">{message.get("user", "Unknown")}</div>
                <div style="margin-top: 6px;">{message.get("text", "")}</div>
                <div class="message-time" style="margin-top: 8px;">{message.get("timestamp", "")}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # ---- Decision ----
    if not st.session_state.decision_ready:
        st.markdown("## Agent Recommendation")
        st.write(
            "The investigation is complete. Review the recommendation "
            "before executing any customer-facing action."
        )

        st.markdown(
            f"""
            <div class="card">
                <div class="small-label">Recommended Action</div>
                <h3>{st.session_state.recommendation}</h3>
                <p>
                The recommendation is based on customer health,
                contract value and recent customer conversations.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button("Review & Confirm Recommendation", type="primary"):
            st.session_state.decision_ready = True
            st.rerun()


# =========================================================
# ACTION CENTER
# =========================================================

if st.session_state.decision_ready:

    customer = st.session_state.customer
    risk = st.session_state.risk

    st.markdown("## Action Center")
    st.write("Choose the operational action for this customer case.")

    # ---- HIGH RISK ----
    if risk == "HIGH":

        a1, a2 = st.columns(2)

        with a1:
            st.markdown(
                """
                <div class="card">
                    <h3>Support Ticket</h3>
                    <p>Create a high-priority Zendesk ticket for the customer issue.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            create_ticket = st.button("Create Zendesk Ticket", type="primary", use_container_width=True)

        with a2:
            st.markdown(
                """
                <div class="card">
                    <h3>Human Escalation</h3>
                    <p>Escalate the issue to a Customer Success representative for human review.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            escalate_case = st.button("Escalate to Customer Success", use_container_width=True)

        if create_ticket:
            st.session_state.ticket = open_zendesk_ticket(
                subject=f"Urgent customer issue - {customer['customer_id']}",
                description=f"{customer['company']} reported: {st.session_state.issue}",
                priority="high",
            )

        if st.session_state.ticket:
            ticket = st.session_state.ticket
            st.success("✓ Support Ticket Created")

            t1, t2, t3 = st.columns(3)
            with t1:
                st.caption("Ticket ID")
                st.write(ticket["ticket_id"])
            with t2:
                st.caption("Priority")
                st.write(ticket["priority"].upper())
            with t3:
                st.caption("Status")
                st.write(ticket["status"].upper())

        if escalate_case:
            st.session_state.escalation = escalate(
                reason="High-value customer with elevated business risk and an unresolved issue.",
                recommended_action="Customer Success representative should review the issue immediately.",
            )

        if st.session_state.escalation:
            st.warning("Human escalation submitted for Customer Success review.")

    # ---- MEDIUM / LOW RISK ----
    else:

        if st.button("Create Support Ticket", type="primary"):
            st.session_state.ticket = open_zendesk_ticket(
                subject=f"Customer follow-up - {customer['customer_id']}",
                description=st.session_state.issue,
                priority="medium",
            )

        if st.session_state.ticket:
            st.success(f"Ticket {st.session_state.ticket['ticket_id']} created successfully.")

        if risk == "LOW":
            if st.button("Mark for Normal Monitoring"):
                st.session_state.action_taken = True

            if st.session_state.action_taken:
                st.success("Customer marked for normal monitoring.")


# =========================================================
# FINAL CASE SUMMARY
# =========================================================

if st.session_state.ticket or st.session_state.escalation or st.session_state.action_taken:

    st.divider()
    st.markdown("## Case Summary")

    customer = st.session_state.customer

    summary1, summary2, summary3 = st.columns(3)

    with summary1:
        st.markdown(
            f"""
            **Customer**

            {customer["company"]}

            `{customer["customer_id"]}`
            """
        )

    with summary2:
        st.markdown(
            f"""
            **Risk**

            {st.session_state.risk}
            """
        )

    with summary3:
        if st.session_state.ticket:
            st.markdown(
                f"""
                **Support Case**

                `{st.session_state.ticket["ticket_id"]}`

                {st.session_state.ticket["status"].upper()}
                """
            )
        elif st.session_state.action_taken:
            st.markdown(
                """
                **Status**

                Normal Monitoring
                """
            )

    if st.session_state.escalation:
        st.success("✓ Human Escalation Submitted")
        st.info("Escalated to Customer Success for human review.")

        st.markdown("### Escalation Details")
        st.write("**Reason:**", st.session_state.escalation["reason"])
        st.write("**Recommended Action:**", st.session_state.escalation["recommended_action"])

    st.success("Customer investigation workflow completed.")