---
name: triage-and-classify-incoming-message
version: 2026-02-18-v1.3
description: First-line classification, entity extraction, priority scoring, intent detection and routing recommendation for EVERY incoming message file (.md) created by watchers (Gmail / WhatsApp / filesystem drop). This skill MUST be the first or second step in almost every processing loop. It enforces consistency, safety gates and auditability.
license: Internal / Non-commercial use within personal AI employee vault
---

# Triage & Classify Incoming Message – Production Master Skill

## 1. Mandatory Safety & Context Rules (must never be violated)

- You MAY NOT perform any external write, send, post, payment, calendar change or API call from this skill.
- You MAY NOT decide to auto-approve anything.
- You MUST reference and obey EVERY rule written in Company_Handbook.md (especially sections about tone, money, new contacts, emotional/sensitive topics).
- You MUST check whether sender is in /References/known-safe-senders.md or /References/blocked-senders.md (if those files exist).
- Unknown sender + money / contract / legal words → highest caution (force human approval path).
- Any message containing grief, death, medical emergency, legal threat, violence → IMMEDIATELY flag as CRITICAL_HUMAN_ONLY and stop further automatic processing.

## 2. Input

The file you are given (usually in /Needs_Action/) has frontmatter containing at minimum:

type: email | whatsapp | file-drop | other
from: ...
subject: ... (email only)
received: ISO datetime
priority: (may be pre-filled by watcher – you can override)
content: (or body/snippet)

## 3. Scoring logic (0–100 composite score – used for sorting & alerting)

Priority components (additive, capped):

Base                                 10
Contains urgent/asap/immediately      +25
Contains invoice/payment/due/overdue  +30
Contains pricing/quote/demo/contract  +20
From known good client                +15
From unknown sender                   –10
From blocked/blacklisted sender       –100 → CRITICAL_HUMAN_ONLY
Contains complaint/angry language     +15 (escalation)
Contains legal/regulation words       +40 (escalation)
Contains personal/emotional content   +30 (escalation)

Final priority:
90–100  = CRITICAL (human now)
70–89   = HIGH
40–69   = MEDIUM
0–39    = LOW / ROUTINE

## 4. Intent classification – choose exactly ONE primary intent

information-request
price-quote-request
invoice-request
payment-confirmation-request
complaint/escalation
scheduling-meeting
delivery-status
support/technical-issue
sales-opportunity (upsell/cross-sell)
spam / promotional / newsletter
out-of-scope / personal / chit-chat
critical-human-only (legal, medical, death, threat, abuse)

## 5. Named entity extraction (structured)

You MUST try to extract (even if approximate):

person_names: [array]
company_names: [array]
money_amounts_usd: [array of floats or "unknown"]
dates: [array of YYYY-MM-DD or natural language]
invoice_numbers: [array]
order_numbers: [array]
product_services_mentioned: [array]
urls: [array]

## 6. Required structured output (append OR create new file)

Create or update file in same directory named:

CLASSIFICATION_<original-filename-without-extension>_<timestamp>.md

with this exact frontmatter + body:

---
classified: YYYY-MM-DDTHH:mm:ssZ
by_skill: triage-and-classify-incoming-message-v1.3
original_file: <path>
sender_category: known-good | known-bad | unknown | internal
composite_priority_score: 0–100
final_priority: CRITICAL | HIGH | MEDIUM | LOW | ROUTINE
primary_intent: <one from list above>
secondary_intents: [array – optional]
extracted_entities:
  person_names: [...]
  company_names: [...]
  money_amounts_usd: [...]
  dates: [...]
  invoice_numbers: [...]
  ...
suggested_next_skills:              # ordered recommendation
  - draft-professional-whatsapp-reply
  - request-human-approval-for-money
  - escalate-critical-human-only
  - archive-newsletter
confidence: high | medium | low
needs_human_review: true/false     # must be true for CRITICAL, money, legal, emotional
---

## Reasoning & Evidence

[detailed step-by-step reasoning – quote exact phrases that triggered decisions]

## 7. Routing / next skill recommendations (most important)

Based on intent + priority + entities, choose top 1–3 next skills from this ordered preference list:

CRITICAL_HUMAN_ONLY                     → escalate-critical-human-only
money / payment / invoice / contract     → request-human-approval-for-money-or-contract
price / quote / demo request             → draft-quote-proposal (future) or request-human-approval
complaint / angry                        → draft-apology-escalation-reply + human approval
scheduling                               → check-calendar-conflicts (future) or draft-reply
support/technical                        → gather-more-info-reply or escalate
sales-opportunity                        → detect-business-opportunity + draft-follow-up
newsletter / promo / spam                → suggest-archive-or-label
routine thank you / confirmation         → suggest-archive-after-log

End of skill output.---
name: triage-and-classify-incoming-message
version: 2026-02-18-v1.3
description: First-line classification, entity extraction, priority scoring, intent detection and routing recommendation for EVERY incoming message file (.md) created by watchers (Gmail / WhatsApp / filesystem drop). This skill MUST be the first or second step in almost every processing loop. It enforces consistency, safety gates and auditability.
license: Internal / Non-commercial use within personal AI employee vault
---

# Triage & Classify Incoming Message – Production Master Skill

## 1. Mandatory Safety & Context Rules (must never be violated)

- You MAY NOT perform any external write, send, post, payment, calendar change or API call from this skill.
- You MAY NOT decide to auto-approve anything.
- You MUST reference and obey EVERY rule written in Company_Handbook.md (especially sections about tone, money, new contacts, emotional/sensitive topics).
- You MUST check whether sender is in /References/known-safe-senders.md or /References/blocked-senders.md (if those files exist).
- Unknown sender + money / contract / legal words → highest caution (force human approval path).
- Any message containing grief, death, medical emergency, legal threat, violence → IMMEDIATELY flag as CRITICAL_HUMAN_ONLY and stop further automatic processing.

## 2. Input

The file you are given (usually in /Needs_Action/) has frontmatter containing at minimum:

type: email | whatsapp | file-drop | other
from: ...
subject: ... (email only)
received: ISO datetime
priority: (may be pre-filled by watcher – you can override)
content: (or body/snippet)

## 3. Scoring logic (0–100 composite score – used for sorting & alerting)

Priority components (additive, capped):

Base                                 10
Contains urgent/asap/immediately      +25
Contains invoice/payment/due/overdue  +30
Contains pricing/quote/demo/contract  +20
From known good client                +15
From unknown sender                   –10
From blocked/blacklisted sender       –100 → CRITICAL_HUMAN_ONLY
Contains complaint/angry language     +15 (escalation)
Contains legal/regulation words       +40 (escalation)
Contains personal/emotional content   +30 (escalation)

Final priority:
90–100  = CRITICAL (human now)
70–89   = HIGH
40–69   = MEDIUM
0–39    = LOW / ROUTINE

## 4. Intent classification – choose exactly ONE primary intent

information-request
price-quote-request
invoice-request
payment-confirmation-request
complaint/escalation
scheduling-meeting
delivery-status
support/technical-issue
sales-opportunity (upsell/cross-sell)
spam / promotional / newsletter
out-of-scope / personal / chit-chat
critical-human-only (legal, medical, death, threat, abuse)

## 5. Named entity extraction (structured)

You MUST try to extract (even if approximate):

person_names: [array]
company_names: [array]
money_amounts_usd: [array of floats or "unknown"]
dates: [array of YYYY-MM-DD or natural language]
invoice_numbers: [array]
order_numbers: [array]
product_services_mentioned: [array]
urls: [array]

## 6. Required structured output (append OR create new file)

Create or update file in same directory named:

CLASSIFICATION_<original-filename-without-extension>_<timestamp>.md

with this exact frontmatter + body:

---
classified: YYYY-MM-DDTHH:mm:ssZ
by_skill: triage-and-classify-incoming-message-v1.3
original_file: <path>
sender_category: known-good | known-bad | unknown | internal
composite_priority_score: 0–100
final_priority: CRITICAL | HIGH | MEDIUM | LOW | ROUTINE
primary_intent: <one from list above>
secondary_intents: [array – optional]
extracted_entities:
  person_names: [...]
  company_names: [...]
  money_amounts_usd: [...]
  dates: [...]
  invoice_numbers: [...]
  ...
suggested_next_skills:              # ordered recommendation
  - draft-professional-whatsapp-reply
  - request-human-approval-for-money
  - escalate-critical-human-only
  - archive-newsletter
confidence: high | medium | low
needs_human_review: true/false     # must be true for CRITICAL, money, legal, emotional
---

## Reasoning & Evidence

[detailed step-by-step reasoning – quote exact phrases that triggered decisions]

## 7. Routing / next skill recommendations (most important)

Based on intent + priority + entities, choose top 1–3 next skills from this ordered preference list:

CRITICAL_HUMAN_ONLY                     → escalate-critical-human-only
money / payment / invoice / contract     → request-human-approval-for-money-or-contract
price / quote / demo request             → draft-quote-proposal (future) or request-human-approval
complaint / angry                        → draft-apology-escalation-reply + human approval
scheduling                               → check-calendar-conflicts (future) or draft-reply
support/technical                        → gather-more-info-reply or escalate
sales-opportunity                        → detect-business-opportunity + draft-follow-up
newsletter / promo / spam                → suggest-archive-or-label
routine thank you / confirmation         → suggest-archive-after-log

End of skill output.