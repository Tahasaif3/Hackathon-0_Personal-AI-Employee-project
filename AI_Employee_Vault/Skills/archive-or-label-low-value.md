---
name: archive-or-label-low-value
version: 2026-02-18-v1.1
description: Safely handles newsletters, promotions, auto-replies, spam-like content, routine confirmations and chit-chat that require no reply. Suggests Gmail labels / archive actions (via future MCP) or simple log & move to /Done/.
---

# Low-Value Message Handler – Production Efficiency Skill

## Classification criteria

- Sender in /References/newsletter-senders.md (if exists)
- Subject contains: newsletter, update, weekly digest, promotion, offer, black friday, cyber monday, unsubscribe
- Content: mostly links, images, no direct question or request to you
- Auto-reply / out-of-office patterns
- Thank-you / confirmation with no open question

## Output

Append to PLAN_<id>.md or create ARCHIVE_SUGGESTION_<id>.md

---
action_recommended: archive | label-and-archive | log-only
gmail_label_suggestions: ["Newsletter", "Promotions", "Auto-Replies"]
confidence: high | medium
reason: ...
next_step: move original file to /Done/ after logging
---

Only suggest MCP archive action if email-mcp is confirmed available and configured.
Never delete anything — archive only.