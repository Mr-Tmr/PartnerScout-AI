
import streamlit as st
import pandas as pd


# ============================================================================
# PARTNERSCOUT AI — PHASE 2/3 OPERATING STATE
# ============================================================================

PARTNERSCOUT_AGENT_SKILLS = [
    {
        "name": "Partner Discovery",
        "skill": "partner_discovery",
        "purpose": "Find potential partnership entities and new discovery signals."
    },
    {
        "name": "Opportunity Research",
        "skill": "opportunity_research",
        "purpose": "Determine whether a potential partner has a realistic partnership route."
    },
    {
        "name": "Opportunity Detection",
        "skill": "opportunity_detection",
        "purpose": "Identify the specific partnership paths available for each entity."
    },
    {
        "name": "Partner Prioritization",
        "skill": "partner_prioritization",
        "purpose": "Rank opportunities according to likely value and actionability."
    },
    {
        "name": "Outreach Preparation",
        "skill": "outreach_preparation",
        "purpose": "Prepare partnership outreach for human review."
    },
    {
        "name": "System Monitoring",
        "skill": "system_monitoring",
        "purpose": "Monitor the acquisition workflow and report what requires attention."
    }
]

PARTNERSCOUT_OPERATING_STATE = {
    "cycle": 1,
    "status": "COMPLETED",
    "entities": 933,
    "opportunities": 2295,
    "human_review": 16,
    "p1": 6,
    "approved": 1,
    "outreach_ready": 1,
    "pending_reviews": 15,
    "research_required": 10
}

PARTNERSCOUT_SOURCE_COVERAGE = {
    "active_sources": [
        "Google News RSS",
        "DEV Community",
        "Hacker News",
        "GitHub public sources",
        "Existing partner/entity universe"
    ],
    "not_connected": [
        "Affiliate Networks",
        "Creator Marketplaces",
        "Partner Marketplaces",
        "CRM / Existing Partner Data",
        "First-Party Partner Submissions"
    ],
    "mode": "PUBLIC_WEB_DISCOVERY"
}

PARTNERSCOUT_SYSTEM_REPORT = {
    "system_gaps": [
        "Current discovery is limited to publicly accessible sources.",
        "Affiliate network connectors are not connected.",
        "Creator marketplace connectors are not connected.",
        "Partner marketplace connectors are not connected.",
        "CRM / existing partner data is not connected.",
        "First-party partner submission workflows are not connected."
    ],
    "next_actions": [
        "Discover new partner signals.",
        "Compare discoveries against the existing partner universe.",
        "Identify new and changed partnership opportunities.",
        "Refresh research where evidence is stale or incomplete.",
        "Recalculate opportunity priorities.",
        "Generate new outreach drafts where appropriate.",
        "Report system gaps, failures and missing connectors."
    ]
}


st.set_page_config(
    page_title="PartnerScout AI",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.stApp {
    background:#f7f8fa;
}

.block-container {
    padding:1.8rem 2.5rem 3rem 2.5rem;
    max-width:1500px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background:#111827;
}

[data-testid="stSidebar"] * {
    color:#d1d5db;
}

.brand {
    padding:8px 5px 28px 5px;
}

.brand-title {
    color:white;
    font-size:25px;
    font-weight:800;
    letter-spacing:-1px;
}

.brand-sub {
    color:#9ca3af;
    font-size:12px;
    margin-top:4px;
}

/* HEADER */

.title {
    font-size:31px;
    font-weight:800;
    color:#111827;
    letter-spacing:-1px;
}

.subtitle {
    color:#6b7280;
    font-size:14px;
    margin-top:5px;
    margin-bottom:25px;
}

/* METRICS */

.metric {
    background:white;
    border:1px solid #e5e7eb;
    border-radius:14px;
    padding:20px;
    min-height:110px;
}

.metric-label {
    color:#6b7280;
    font-size:11px;
    font-weight:700;
    text-transform:uppercase;
    letter-spacing:.6px;
}

.metric-value {
    color:#111827;
    font-size:30px;
    font-weight:800;
    margin-top:7px;
}

.metric-note {
    color:#9ca3af;
    font-size:12px;
    margin-top:3px;
}

/* SECTIONS */

.section {
    font-size:18px;
    font-weight:750;
    color:#111827;
    margin:30px 0 13px 0;
}

/* PIPELINE */

.pipeline {
    display:flex;
    align-items:stretch;
    gap:9px;
}

.pipeline-box {
    flex:1;
    background:white;
    border:1px solid #e5e7eb;
    border-radius:12px;
    padding:16px 10px;
    text-align:center;
}

.pipeline-num {
    font-size:24px;
    font-weight:800;
    color:#111827;
}

.pipeline-label {
    font-size:10px;
    color:#6b7280;
    font-weight:700;
    margin-top:4px;
}

.arrow {
    display:flex;
    align-items:center;
    color:#9ca3af;
}

/* CARDS */

.card {
    background:white;
    border:1px solid #e5e7eb;
    border-radius:13px;
    padding:17px;
    margin-bottom:9px;
}

.domain {
    font-size:14px;
    font-weight:750;
    color:#111827;
}

.opp {
    color:#6b7280;
    font-size:12px;
    margin-top:3px;
}

.score {
    font-size:19px;
    font-weight:800;
    color:#111827;
}

/* BADGES */

.p1 {
    display:inline-block;
    background:#fef2f2;
    color:#b91c1c;
    border:1px solid #fecaca;
    border-radius:999px;
    padding:3px 9px;
    font-size:10px;
    font-weight:800;
}

.p2 {
    display:inline-block;
    background:#fff7ed;
    color:#c2410c;
    border:1px solid #fed7aa;
    border-radius:999px;
    padding:3px 9px;
    font-size:10px;
    font-weight:800;
}

.ready {
    display:inline-block;
    background:#ecfdf5;
    color:#047857;
    border:1px solid #a7f3d0;
    border-radius:999px;
    padding:3px 9px;
    font-size:10px;
    font-weight:800;
}

.active {
    display:inline-block;
    background:#eff6ff;
    color:#1d4ed8;
    border:1px solid #bfdbfe;
    border-radius:999px;
    padding:3px 9px;
    font-size:10px;
    font-weight:800;
}

/* INFO */

.info {
    background:white;
    border:1px solid #e5e7eb;
    border-radius:14px;
    padding:20px;
}

.agent {
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:12px 0;
    border-bottom:1px solid #f0f0f0;
}

.agent:last-child {
    border-bottom:none;
}

.agent-name {
    font-size:13px;
    font-weight:650;
    color:#374151;
}

.muted {
    color:#9ca3af;
    font-size:12px;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# DATA
# ============================================================

priority = [
    ("arstechnica.com","Sponsored Content",111,"P1","APPROVED"),
    ("business-standard.com","Sponsored Content",111,"P1","PENDING"),
    ("saasnewsletters.com","Sponsored Content",111,"P1","PENDING"),
    ("aidirectory.com","Comparison / Listing",110,"P1","PENDING"),
    ("aiunderstanding.org","Comparison / Listing",110,"P1","PENDING"),
    ("globalai.community","Community Partnership",102,"P1","PENDING"),
    ("botpenguin.com","Affiliate",79,"P2","PENDING"),
    ("saasaffiliate.com","Affiliate",79,"P2","PENDING"),
    ("superframeworks.com","Affiliate",79,"P2","PENDING"),
    ("ucompares.com","Affiliate",79,"P2","PENDING"),
    ("uppromote.com","Affiliate",79,"P2","PENDING"),
    ("DEV Community","Sponsored Content",78,"P2","PENDING"),
    ("DEV Community","Integration",76,"P2","PENDING"),
    ("affilipilot.io","Affiliate",71,"P2","PENDING"),
    ("getlasso.co","Affiliate",71,"P2","PENDING"),
    ("getresponse.com","Affiliate",71,"P2","PENDING"),
]

opportunity_mix = [
    ("Referral",689),
    ("Sponsored Content",492),
    ("Community Partnership",383),
    ("Affiliate",186),
    ("Product Review",135),
    ("Reseller",76),
    ("Comparison / Listing",59),
    ("Integration",55),
    ("Creator Deal",46),
    ("Education Partnership",44),
]

# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-title">◈ PartnerScout</div>
        <div class="brand-sub">AI Partnership Acquisition OS</div>
    </div>
    """, unsafe_allow_html=True)

    nav_groups = [
        ("MAIN", [
            "Overview",
            "Discovery",
            "Opportunities",
            "Pipeline"
        ]),
        ("ACQUISITION", [
            "Prospects",
            "Pitches",
            "Human Review",
            "Outreach"
        ]),
        ("SYSTEM", [
            "Agent Health",
            "Settings"
        ])
    ]

    if "selected_page" not in st.session_state:
        st.session_state.selected_page = "Overview"

    st.markdown("""
    <style>

    [data-testid="stSidebar"] .nav-section {
        color: #6b7280;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1px;
        margin: 18px 0 5px 4px;
    }

    [data-testid="stSidebar"] .nav-section:first-child {
        margin-top: 0;
    }

    [data-testid="stSidebar"] div.stButton {
        margin: 0 !important;
        padding: 0 !important;
    }

    [data-testid="stSidebar"] div.stButton > button {
        width: 100%;
        min-height: 38px !important;
        height: 38px !important;
        border: 0 !important;
        border-radius: 6px !important;
        background: transparent !important;
        color: #cbd5e1 !important;
        text-align: left !important;
        padding: 7px 11px !important;
        margin: 1px 0 !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        box-shadow: none !important;
    }

    [data-testid="stSidebar"] div.stButton > button:hover {
        background: #1f2937 !important;
        color: #ffffff !important;
    }

    [data-testid="stSidebar"] div.stButton > button:focus {
        background: #1f2937 !important;
        color: #ffffff !important;
        border: 0 !important;
        box-shadow: none !important;
    }

    [data-testid="stSidebar"] div.stButton > button p {
        color: inherit !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        margin: 0 !important;
    }

    </style>
    """, unsafe_allow_html=True)

    for section, items in nav_groups:

        st.markdown(
            f'<div class="nav-section">{section}</div>',
            unsafe_allow_html=True
        )

        for item in items:

            if st.button(
                item,
                key=f"menu_{item}",
                use_container_width=True
            ):
                st.session_state.selected_page = item
                st.rerun()

    page = st.session_state.selected_page

    st.markdown("---")
    st.caption("PartnerScout AI v1")

# ============================================================
# OVERVIEW
# ============================================================

if page == "Overview":

    st.markdown('<div class="title">Partnership Acquisition</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="subtitle">AI-agent operating system for discovering, qualifying and preparing partnership opportunities.</div>',
        unsafe_allow_html=True
    )

    a,b,c,d = st.columns(4)

    with a:
        st.markdown("""
        <div class="metric">
        <div class="metric-label">Entities</div>
        <div class="metric-value">933</div>
        <div class="metric-note">discovered & resolved</div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="metric">
        <div class="metric-label">Opportunities</div>
        <div class="metric-value">2,295</div>
        <div class="metric-note">partnership paths identified</div>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="metric">
        <div class="metric-label">P1 Opportunities</div>
        <div class="metric-value">6</div>
        <div class="metric-note">highest-priority targets</div>
        </div>
        """, unsafe_allow_html=True)

    with d:
        st.markdown("""
        <div class="metric">
        <div class="metric-label">Outreach Ready</div>
        <div class="metric-value">1</div>
        <div class="metric-note">human approved</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section">Acquisition Pipeline</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="pipeline">

    <div class="pipeline-box">
    <div class="pipeline-num">933</div>
    <div class="pipeline-label">DISCOVERY</div>
    </div>

    <div class="arrow">→</div>

    <div class="pipeline-box">
    <div class="pipeline-num">2,295</div>
    <div class="pipeline-label">OPPORTUNITIES</div>
    </div>

    <div class="arrow">→</div>

    <div class="pipeline-box">
    <div class="pipeline-num">16</div>
    <div class="pipeline-label">PRIORITIZED</div>
    </div>

    <div class="arrow">→</div>

    <div class="pipeline-box">
    <div class="pipeline-num">15</div>
    <div class="pipeline-label">HUMAN REVIEW</div>
    </div>

    <div class="arrow">→</div>

    <div class="pipeline-box">
    <div class="pipeline-num">1</div>
    <div class="pipeline-label">APPROVED</div>
    </div>

    </div>
    """, unsafe_allow_html=True)

    left,right = st.columns([1.15,.85])

    with left:

        st.markdown('<div class="section">Top Partnership Queue</div>', unsafe_allow_html=True)

        for domain,opp,score,prio,status in priority[:6]:

            badge = "p1" if prio == "P1" else "p2"

            st.markdown(f"""
            <div class="card">
                <div style="display:flex;justify-content:space-between;">
                    <div>
                        <div class="domain">{domain}</div>
                        <div class="opp">{opp}</div>
                    </div>
                    <div style="text-align:right;">
                        <span class="{badge}">{prio}</span>
                        <div class="score">{score}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with right:

        st.markdown('<div class="section">Priority Mix</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class="info">

        <div style="display:flex;justify-content:space-between;padding:12px 0;">
        <span><b>P1</b> — highest priority</span>
        <b>6</b>
        </div>

        <div style="border-top:1px solid #eee;"></div>

        <div style="display:flex;justify-content:space-between;padding:12px 0;">
        <span><b>P2</b> — strong opportunity</span>
        <b>10</b>
        </div>

        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section">Agent Health</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class="info">

        <div class="agent">
        <span class="agent-name">Discovery Agent</span>
        <span class="ready">READY</span>
        </div>

        <div class="agent">
        <span class="agent-name">Opportunity Agent</span>
        <span class="ready">READY</span>
        </div>

        <div class="agent">
        <span class="agent-name">Research Agent</span>
        <span class="ready">READY</span>
        </div>

        <div class="agent">
        <span class="agent-name">Prioritization Agent</span>
        <span class="ready">READY</span>
        </div>

        <div class="agent">
        <span class="agent-name">Pitch Agent</span>
        <span class="ready">READY</span>
        </div>

        <div class="agent">
        <span class="agent-name">Human Approval</span>
        <span class="active">ACTIVE</span>
        </div>

        </div>
        """, unsafe_allow_html=True)

# ============================================================
# DISCOVERY
# ============================================================

elif page == "Discovery":

    st.markdown('<div class="title">Discovery</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Broad partner discovery and entity resolution.</div>', unsafe_allow_html=True)

    a,b,c = st.columns(3)

    for col,value,label,note in [
        (a,"933","Resolved Entities","canonical entities"),
        (b,"906","Partner Universe","qualified universe"),
        (c,"4+","Sources","public discovery channels")
    ]:
        with col:
            st.markdown(f"""
            <div class="metric">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section">Discovery Sources</div>', unsafe_allow_html=True)

    st.dataframe(
        pd.DataFrame({
            "Source":["Google News RSS","DEV.to","Hacker News","GitHub Public Lists"],
            "Discovered":[681,1200,486,4576]
        }),
        use_container_width=True,
        hide_index=True
    )

# ============================================================
# OPPORTUNITIES
# ============================================================

elif page == "Opportunities":

    st.markdown('<div class="title">Opportunities</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Multiple partnership paths can exist for the same entity.</div>', unsafe_allow_html=True)

    st.markdown('<div class="section">Opportunity Mix</div>', unsafe_allow_html=True)

    st.dataframe(
        pd.DataFrame(opportunity_mix,columns=["Partnership Opportunity","Count"]),
        use_container_width=True,
        hide_index=True
    )

# ============================================================
# PIPELINE
# ============================================================

elif page == "Pipeline":

    st.markdown('<div class="title">Pipeline</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Prioritized partnership opportunities moving toward human action.</div>', unsafe_allow_html=True)

    st.dataframe(
        pd.DataFrame(
            priority,
            columns=["Entity","Opportunity","Score","Priority","Status"]
        ),
        use_container_width=True,
        hide_index=True
    )

# ============================================================
# PROSPECTS
# ============================================================

elif page == "Prospects":

    st.markdown('<div class="title">Prospects</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Entities surfaced by the discovery and qualification system.</div>', unsafe_allow_html=True)

    st.dataframe(
        pd.DataFrame([
            ["arstechnica.com","Publisher","P1"],
            ["business-standard.com","Publisher","P1"],
            ["saasnewsletters.com","Newsletter","P1"],
            ["aidirectory.com","Directory / Comparison","P1"],
            ["aiunderstanding.org","Education / Directory","P1"],
            ["globalai.community","Community","P1"]
        ],columns=["Entity","Type","Priority"]),
        use_container_width=True,
        hide_index=True
    )

# ============================================================
# PITCHES
# ============================================================

elif page == "Pitches":

    st.markdown('<div class="title">Pitches</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">AI-generated partnership outreach prepared for human review.</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info">
    <b>Pitch workflow</b><br>
    <span class="muted">Research → prioritize → draft → human approval → outreach</span>
    </div>
    """, unsafe_allow_html=True)

    for domain,opp,score,prio,status in priority[:6]:

        st.markdown(f"""
        <div class="card">
        <div class="domain">{domain}</div>
        <div class="opp">{opp} · Score {score}</div>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# HUMAN REVIEW
# ============================================================

elif page == "Human Review":

    st.markdown('<div class="title">Human Review</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">The human decides which AI-generated opportunities are worth pursuing.</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info">
    <b>Human-in-the-loop gate</b><br>
    <span class="muted">
    AI prepares the opportunity. The human decides whether it should move to outreach.
    </span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section">Review Queue</div>', unsafe_allow_html=True)

    for i,(domain,opp,score,prio,status) in enumerate(priority):

        badge = "p1" if prio == "P1" else "p2"

        with st.container(border=True):

            c1,c2,c3 = st.columns([2.4,1.2,1])

            with c1:
                st.markdown(f"**{domain}**")
                st.caption(opp)

            with c2:
                st.markdown(
                    f'<span class="{badge}">{prio}</span>',
                    unsafe_allow_html=True
                )
                st.caption(f"Score {score}")

            with c3:

                if status == "APPROVED" or st.session_state.get(f"approved_{i}",False):

                    st.markdown(
                        '<span class="ready">APPROVED</span>',
                        unsafe_allow_html=True
                    )

                else:

                    if st.button("Approve",key=f"approve_{i}"):

                        st.session_state[f"approved_{i}"] = True
                        st.rerun()

# ============================================================
# OUTREACH
# ============================================================

elif page == "Outreach":

    st.markdown('<div class="title">Outreach</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Human-approved opportunities prepared for outreach.</div>', unsafe_allow_html=True)

    st.markdown('<div class="section">READY FOR OUTREACH</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">

    <div class="domain">arstechnica.com</div>

    <div class="opp">Sponsored Content · P1 · Score 111</div>

    <br>

    <span class="ready">APPROVED</span>
    <span class="ready">READY FOR OUTREACH</span>

    <br><br>

    <b>Subject:</b> Potential sponsored content partnership

    <br><br>

    <span class="muted">

    Hi arstechnica.com team,<br><br>

    I'm reaching out from our team to explore a potential content partnership.
    We're looking for relevant audiences where practical, technical content could provide genuine value.
    data tools, and we're looking for relevant audiences where practical,
    technical content could provide genuine value.<br><br>

    I'd like to explore whether arstechnica.com offers sponsored content,
    advertising, sponsorships, or other paid partnership formats that could be a fit.<br><br>

    If so, could you point me to the appropriate partnership or advertising
    contact and the formats you currently offer?<br><br>

    Best,<br>
    PartnerScout Growth Team

    </span>

    </div>
    """, unsafe_allow_html=True)

# ============================================================
# AGENT HEALTH
# ============================================================

elif page == "Agent Health":

    st.markdown('<div class="title">Agent Health</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Operational status of the PartnerScout agent workflow.</div>', unsafe_allow_html=True)

    st.markdown('<div class="info">', unsafe_allow_html=True)

    for name,status in [
        ("Discovery Agent","READY"),
        ("Opportunity Agent","READY"),
        ("Research Agent","READY"),
        ("Prioritization Agent","READY"),
        ("Pitch Agent","READY"),
        ("Human Approval","ACTIVE")
    ]:

        badge = "active" if status == "ACTIVE" else "ready"

        st.markdown(f"""
        <div class="agent">
        <span class="agent-name">{name}</span>
        <span class="{badge}">{status}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ============================================================
# SETTINGS
# ============================================================


    # ============================================================
    # PHASE 2/3 OPERATING MODEL
    # ============================================================

    st.markdown('<div class="section">Agent Skills</div>', unsafe_allow_html=True)

    skills_html = '<div class="info">'

    for skill in PARTNERSCOUT_AGENT_SKILLS:
        skills_html += f"""
        <div class="agent">
            <span class="agent-name">{skill["name"]}</span>
            <span class="ready">{skill["skill"]}</span>
        </div>
        <div style="padding:0 0 12px 0;color:#9ca3af;font-size:12px;">
            {skill["purpose"]}
        </div>
        """

    skills_html += "</div>"

    st.markdown(skills_html, unsafe_allow_html=True)


    st.markdown('<div class="section">Operating Cycle</div>', unsafe_allow_html=True)

    cycle = PARTNERSCOUT_OPERATING_STATE

    cycle_cols = st.columns(6)

    cycle_metrics = [
        ("Cycle", f'#{cycle["cycle"]}'),
        ("Status", cycle["status"]),
        ("Entities", f'{cycle["entities"]:,}'),
        ("Opportunities", f'{cycle["opportunities"]:,}'),
        ("Human Review", cycle["human_review"]),
        ("Outreach Ready", cycle["outreach_ready"])
    ]

    for col, (label, value) in zip(cycle_cols, cycle_metrics):
        with col:
            st.metric(label, value)


    st.markdown('<div class="section">Operator Attention</div>', unsafe_allow_html=True)

    attention_cols = st.columns(3)

    attention_metrics = [
        ("Pending Reviews", cycle["pending_reviews"]),
        ("Research Required", cycle["research_required"]),
        ("Approved", cycle["approved"])
    ]

    for col, (label, value) in zip(attention_cols, attention_metrics):
        with col:
            st.metric(label, value)


    st.markdown('<div class="section">Source Coverage</div>', unsafe_allow_html=True)

    coverage = PARTNERSCOUT_SOURCE_COVERAGE

    coverage_cols = st.columns(2)

    with coverage_cols[0]:
        st.markdown("**Active Sources**")
        for source in coverage["active_sources"]:
            st.write(f"-> {source}")

    with coverage_cols[1]:
        st.markdown("**Not Connected**")
        for source in coverage["not_connected"]:
            st.write(f"-> {source}")

    st.caption(f'Discovery mode: {coverage["mode"]}')


    st.markdown('<div class="section">System / Agent Report</div>', unsafe_allow_html=True)

    report = PARTNERSCOUT_SYSTEM_REPORT

    report_cols = st.columns(2)

    with report_cols[0]:
        st.markdown("**System Gaps**")
        for gap in report["system_gaps"]:
            st.warning(gap)

    with report_cols[1]:
        st.markdown("**Next Cycle**")
        for action in report["next_actions"]:
            st.write(f"-> {action}")

elif page == "Settings":

    st.markdown('<div class="title">Settings</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">PartnerScout configuration and deployment information.</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info">

    <b>PartnerScout AI v1</b>

    <p class="muted">
    AI-agent operating prototype for partnership acquisition.
    </p>

    <br>

    <b>Workflow</b>

    <p class="muted">
    Discover → Resolve → Find Opportunities → Research →
    Prioritize → Pitch → Human Approval → Outreach
    </p>

    <br>

    <b>Architecture</b>

    <p class="muted">
    AI-assisted research and preparation with a human decision gate.
    </p>

    </div>
    """, unsafe_allow_html=True)

