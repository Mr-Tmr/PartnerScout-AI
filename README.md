# PartnerScout AI

**AI-assisted partnership acquisition operating prototype**

PartnerScout AI is a working prototype that explores how AI-assisted workflows can support partnership acquisition by turning public-web research into prioritised partnership opportunities, partner briefs and outreach-ready pitches.

The system is designed around a **human-in-the-loop operating model**: AI-assisted processes handle research, qualification, prioritisation and preparation, while important commercial decisions remain with the human operator.

## Live Demo

https://partnerscout-ai.streamlit.app/

## What It Does

PartnerScout AI takes a partnership acquisition workflow from initial discovery through human review:

```text
DISCOVER
   ->
ENTITY RESOLUTION
   ->
OPPORTUNITY GENERATION
   ->
RESEARCH
   ->
QUALIFICATION
   ->
PRIORITISATION
   ->
PARTNER BRIEF
   ->
PITCH GENERATION
   ->
HUMAN APPROVAL
   ->
OUTREACH READINESS
```

The prototype is designed to help an operator move from a large pool of potential entities and partnership possibilities to a smaller, actionable queue for human review.

## Key Capabilities

- Public-web entity discovery and normalisation
- Entity resolution and canonicalisation
- Partnership opportunity generation
- Evidence-based opportunity qualification
- Opportunity prioritisation
- Partner research and briefing
- Pitch and outreach preparation
- Persistent human approval states
- Outreach-readiness tracking
- Agent/workflow health monitoring
- Operator attention and system-gap monitoring

## Prototype Results

The current prototype generated:

- **933** canonical entities
- **2,295** potential partnership opportunity paths
- **16** prioritised opportunities in the working review queue

These outputs are prototype results intended to demonstrate the operating workflow, rather than confirmed commercial partnerships.

## Human-in-the-Loop Design

PartnerScout AI is intentionally not designed to automate commercial judgement completely.

The workflow separates:

**AI-assisted work**
- Discovery
- Research
- Evidence gathering
- Qualification
- Prioritisation
- Brief generation
- Pitch preparation

from:

**Human decisions**
- Which opportunities are worth pursuing
- Whether a partner is commercially relevant
- Approval for outreach
- Relationship management
- Negotiation
- Final commercial decisions

This allows the system to automate research-heavy work while keeping consequential partnership decisions with the operator.

## Technology

- Python
- Streamlit
- Google Colab
- Rule-based and heuristic workflow logic
- Public-web research inputs

The prototype is intentionally built as a lightweight, replaceable workflow rather than relying on a proprietary AI model or paid API dependency.

## Project Structure

```text
PartnerScout-AI/
├── partnerscout_app.py
├── requirements.txt
└── README.md
```

## Running Locally

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run partnerscout_app.py
```

## Project Context

PartnerScout AI was built as a practical exploration of how an AI-native growth operator could structure partnership acquisition workflows around research, prioritisation, preparation and human decision-making.

The prototype was built around the type of business and acquisition problem relevant to web-data and proxy businesses, using that market as a realistic test environment rather than presenting the generated opportunities as confirmed partnerships.
