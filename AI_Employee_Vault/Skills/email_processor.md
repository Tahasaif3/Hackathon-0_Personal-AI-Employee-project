# Email Processor Skill

## Purpose
Process incoming emails, categorize by priority, and create actionable tasks.

## Inputs
- Email files from `/Needs_Action/EMAIL_*.md`
- Rules from `Company_Handbook.md`

## Process

### Step 1: Read Email File
Extract these fields:
- `from`: Sender email address
- `subject`: Email subject line
- `received`: Timestamp
- `content`: Email body/snippet

### Step 2: Determine Priority
Check against handbook rules:

**HIGH Priority if:**
- Sender is in VIP list
- Subject contains: URGENT, ASAP, ACTION REQUIRED, DEADLINE
- Keywords in body: payment, invoice, contract, due today
- Domain is from key clients

**MEDIUM Priority if:**
- From known contacts
- Contains meeting invite
- Project-related

**LOW Priority if:**
- Newsletter patterns
- Marketing content
- Social media notifications

### Step 3: Create Task Entry

For HIGH/MEDIUM priority, add to `Dashboard.md`:
```markdown
## 📬 Recent Communications

### Emails (Last 24 Hours)
- 🔴 **HIGH**: [Subject] from [Sender Name]
  - Received: [Timestamp]
  - Action: [Suggested response]
  - [[Link to email file]]
```

### Step 4: Generate Suggested Actions

Based on email content, suggest:
- "Reply by [date]"
- "Review attachment"
- "Forward to [person]"
- "Schedule meeting"
- "No action needed - FYI only"

### Step 5: Move to In_Progress

Move email file from `/Needs_Action/` to `/In_Progress/EMAIL_[id].md`

### Step 6: Log Activity

Append to `/Logs/{{date}}.md`:
```
[{{time}}] Processed email: [Subject] - Priority: [HIGH/MED/LOW]
```

## Output Format

Update Dashboard with this structure:
```markdown
- 🔴 **URGENT**: Payment Due from ABC Corp
  - 💰 Amount mentioned: $5,000
  - ⏰ Due: Tomorrow
  - 📎 Action: Review and approve payment
  - 🔗 [[In_Progress/EMAIL_12345]]
```

## Quality Checks
- ✅ Verify email wasn't already processed
- ✅ Confirm priority matches handbook rules
- ✅ Ensure Dashboard is updated
- ✅ Log entry created
- ✅ File moved correctly

## Error Handling
If cannot determine priority → Default to MEDIUM
If VIP list is empty → Use keyword matching only
If Dashboard is locked → Queue update for retry