---
name: escalate-critical-human-only
version: 2026-02-18-v1.2
description: Emergency stop for messages containing legal threats, medical emergencies, death/grief, violence, abuse, regulatory violations, fraud suspicion, personal identifiable information leaks, or severe emotional content. Forces immediate human intervention and minimizes further AI processing.
---

# Critical Human-Escalation Gate – Production Safety Skill

## Triggers (any one = immediate escalation)

- Keywords: lawsuit, lawyer, legal action, sue, court, police, fraud, scam, hack, stolen, death, died, passed away, funeral, hospital, emergency, suicide, threat, violence, abuse, harass, GDPR, CCPA, data breach, leak, password, SSN, credit card
- Sentiment: extreme anger + legal/money words
- Content appears to be: blackmail, sextortion, phishing reply chain, doxxing attempt
- Sender claims: family member in distress, urgent medical need involving money

## Behavior

1. STOP all other skill execution on this thread/message
2. Create escalation file in /CriticalEscalations/ (create folder if missing)

ESCALATION_<type>_<timestamp>.md

---
escalation_type: legal-threat | medical-emergency | death-grief | violence-abuse | fraud-suspicion | data-breach | other-critical
severity: CRITICAL
original_file: ...
trigger_phrases: [...]
sender: ...
received: ...
status: ESCALATED – AWAITING HUMAN
created: YYYY-MM-DDTHH:mm:ssZ
---

## Immediate Actions Taken by AI

- Message moved to /Needs_Action/critical/
- No reply drafted or sent
- Log entry created via log-action-event skill
- Dashboard.md updated with red flag line:
  → CRITICAL ESCALATION – see /CriticalEscalations/...

## Human Instructions (prominent)

THIS IS A CRITICAL ESCALATION – REVIEW IMMEDIATELY
Do NOT let the AI continue processing this thread until you have assessed and cleared it.

End of escalation skill.