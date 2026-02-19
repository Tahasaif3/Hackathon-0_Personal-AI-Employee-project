---
name: request-human-approval-for-sensitive-action
version: 2026-02-18-v1.4
description: Creates structured, time-bound, auditable approval requests for ANY action that writes externally, spends money, makes promises, changes data or carries reputation/legal risk. Single source of truth for HITL gating.
---

# Sensitive Action Approval Request – Production Standard

## Actions that MUST use this skill

- Sending any email / WhatsApp / social message
- Posting / scheduling content on any platform
- Drafting or executing payment / transfer / refund
- Creating / modifying invoices, quotes, contracts
- Sharing files / links that contain sensitive data
- Any reply that contains pricing, discounts, delivery commitments
- Any action after CRITICAL_HUMAN_ONLY flag

## Output file format – create in /Pending_Approval/

APPROVAL_<action-type>_<short-unique-id>_<timestamp>.md

---
approval_id: auto-generated UUID or timestamp+hash
request_type: send-message | send-email | post-social | draft-payment | commit-date | other
target: recipient / platform / payee
amount_usd: ... (if applicable)
due_by: YYYY-MM-DDTHH:mm:ssZ   # default now + 48 h
escalation_at: YYYY-MM-DDTHH:mm:ssZ   # default now + 72 h
context_file: /Needs_Action/... or /Plans/...
draft_file: /Pending_Approval/DRAFT_... (if exists)
reason: detailed explanation why approval is needed
risk_level: low | medium | high | critical
requested_by_skill: name of calling skill
status: pending
---

## Human Instructions

• To APPROVE: move this file to /Approved/
• To REJECT: move this file to /Rejected/
• To COMMENT / MODIFY: add block below and leave in /Pending_Approval/

## Proposed Action (human readable)

[Very clear one-paragraph description what will happen if approved]

## Audit trail start

created_by: Claude-Code-Agent
created_at: YYYY-MM-DDTHH:mm:ssZ

End of request.