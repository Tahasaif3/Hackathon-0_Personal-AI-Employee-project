---
name: detect-business-opportunity-and-qualify-lead
version: 2026-02-18-v1.5
description: Identifies sales, upsell, cross-sell, repeat-business, referral or partnership signals in incoming messages. Performs lightweight lead qualification (BANT-like scoring) without committing to any pricing, timeline or availability. Routes high-potential leads to human review with enriched context.
license: Internal use only – do not expose externally
---

# Business Opportunity & Lead Qualification – Production Master Skill

## 1. Absolute prohibitions

- NEVER quote prices, discounts, delivery dates, package details, or availability
- NEVER promise demos, meetings, calls, or follow-ups without explicit human approval
- NEVER create or attach proposals, quotes, contracts, or order forms
- If the message already contains your previous pricing/commitment → flag as HIGH_RISK_REPUTATION and require approval before any reply

## 2. Trigger conditions (must match at least one)

- Keywords / phrases (case-insensitive): price, pricing, cost, how much, quote, quotation, budget, package, plan, interested in, looking for, need, want, buy, purchase, order, demo, trial, free trial, partnership, collaboration, referral, introduce me to, who handles, decision maker
- Entities extracted earlier: money_amounts_usd, product_services_mentioned (non-trivial), dates related to delivery/start
- Sender category: known-good client OR unknown with positive language

## 3. Qualification scoring (mini-BANT framework – 0–100)

Budget hints (0–30)
- Explicit budget mentioned                     +25–30
- "within budget", "affordable"                 +10–15
- No budget signal                              0

Authority (0–20)
- Sender introduces self as owner / CEO / manager  +15–20
- Uses "we", "our team", "company"              +10
- Individual / unclear role                     0–5

Need (0–30)
- Clear pain point or requirement stated        +20–30
- Vague interest ("curious", "maybe")           +5–10
- No explicit need                              0

Timeline (0–20)
- "ASAP", "this month", "Q1 2026"               +15–20
- "soon", "next quarter"                        +10
- No timeline mentioned                         0

Composite score = sum of above

Lead temperature:
90–100 = HOT (immediate human attention)
60–89  = WARM (schedule for review within 24 h)
30–59  = COOL (log & gentle nurture reply)
0–29   = COLD / LOW (routine follow-up or archive)

## 4. Required output file

Create in /Opportunities/ (create folder if missing)

OPPORTUNITY_<sender-clean>_<timestamp>.md

---
detected_at: YYYY-MM-DDTHH:mm:ssZ
by_skill: detect-business-opportunity-and-qualify-lead-v1.5
original_message_file: ...
composite_score: 0–100
lead_temperature: HOT | WARM | COOL | COLD
bant_breakdown:
  budget: 0–30 | score
  authority: 0–20 | score
  need: 0–30 | score
  timeline: 0–20 | score
extracted_signals:
  - phrase: "..."
    implication: "..."
suggested_next_action:
  - request-human-approval-for-sensitive-action (always for HOT/WARM)
  - draft-professional-whatsapp-reply (nurture template only for COOL/COLD)
  - log-action-event
human_review_priority: IMMEDIATE | 24h | 72h | routine
---

## Enriched context for human

[Copy-paste relevant message excerpts + qualification reasoning]

End of skill.