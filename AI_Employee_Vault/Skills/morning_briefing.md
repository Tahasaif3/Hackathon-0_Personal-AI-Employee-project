# Morning Briefing Generator Skill

## Purpose
Create a comprehensive yet concise morning briefing every day at 8:00 AM.

## Data Sources
1. `/Needs_Action/` - New items overnight
2. `/In_Progress/` - Ongoing tasks
3. `/Logs/{{yesterday}}.md` - Yesterday's activity
4. `Company_Handbook.md` - Personal preferences
5. `Dashboard.md` - Current state

## Briefing Structure

### 1. Executive Summary (2-3 sentences)
```markdown
## 📊 Morning Briefing - {{date:dddd, MMMM DD, YYYY}}

**Status**: [🟢 All Clear | 🟡 Attention Needed | 🔴 Urgent Items]

**Summary**: [X] new items overnight. [Y] tasks due today. [Z] items need your decision.
```

### 2. Overnight Activity
```markdown
## 🌙 Overnight Activity

### New Emails: [Count]
- 🔴 **URGENT**: [Subject] from [Sender] - [1-line summary]
- 🟡 [Subject] from [Sender]
- 🟢 [Count] low-priority emails (newsletters, etc.)

### System Activity
- ✅ All watchers running normally
- 📥 [X] files processed
- ⚠️ [Any errors or warnings]
```

### 3. Today's Agenda
```markdown
## 🎯 Your Top 3 Priorities Today

1. **[Task Name]** ⚡ DEADLINE TODAY
   - Why: [Brief context]
   - Time needed: [Estimate]
   - Status: [Current state]

2. **[Task Name]**
   - Why: [Brief context]
   - Time needed: [Estimate]

3. **[Task Name]**
   - Why: [Brief context]
   - Time needed: [Estimate]

**Total time allocated**: [X] hours
**Available time**: [Y] hours [🟢 Comfortable | 🟡 Tight | 🔴 Overbooked]
```

### 4. Decisions Needed
```markdown
## ⚖️ Awaiting Your Decision

- [ ] **[Decision topic]**
  - Context: [Brief explanation]
  - Options: A) [option] B) [option]
  - Impact if delayed: [Consequence]
  - Recommend: [A/B] because [reason]
```

### 5. Quick Wins
```markdown
## ⚡ Quick Wins (< 15 min each)

Small tasks you can knock out between meetings:
- [ ] Reply to [person] - just needs "yes" confirmation
- [ ] Review [document] - brief skim needed
- [ ] Approve [request] - straightforward
```

### 6. Upcoming This Week
```markdown
## 📅 Radar (Next 3 Days)

**Tomorrow**:
- [Event/Deadline]

**This Week**:
- [Thursday] Client presentation
- [Friday] Q1 review deadline
```

### 7. Insights & Patterns
```markdown
## 💡 AI Insights

**Patterns Noticed:**
- You've responded to emails 30% faster this week 📈
- 3 tasks have been "in progress" for >5 days - need attention?

**Suggestions:**
- Consider blocking 10 AM - 12 PM for focused work
- [Client X] hasn't responded in 4 days - gentle follow-up?

**Good News:**
- 🎉 Cleared 12 tasks yesterday - productive day!
- 📧 Inbox down to 8 items (from 23 last week)
```

## Generation Process

### Step 1: Data Collection (Automated)
Run at 7:45 AM to gather:
```python
# Pseudocode
overnight_emails = count_files('/Needs_Action/EMAIL_*', since='yesterday 6pm')
tasks_today = get_tasks(deadline='today')
in_progress = count_files('/In_Progress/*')
completed_yesterday = count_files('/Done/*', created='yesterday')
```

### Step 2: Priority Scoring
Score tasks by:
- Deadline proximity (weight: 40%)
- Priority tag (weight: 30%)
- Estimated time (weight: 15%)
- Dependencies (weight: 15%)

### Step 3: Generate Briefing File
Create: `/Briefings/{{date:YYYY-MM-DD}}_Morning.md`

### Step 4: Update Dashboard
Insert briefing summary at top of Dashboard.md

### Step 5: Notification
If HIGH priority items exist:
- Create alert file: `/Needs_Action/ALERT_Morning_Briefing.md`

## Tone & Style

### Good Examples:
✅ "3 new emails overnight - 1 needs your attention today"
✅ "Client meeting tomorrow - presentation is ready"
✅ "Quiet night - good time to tackle that backlog"

### Avoid:
❌ "There are three emails in your inbox that require processing"
❌ "You have a scheduled meeting occurring tomorrow"
❌ "System has no critical errors to report"

Keep it:
- Conversational but professional
- Action-oriented
- Scannable (use bold, bullets, emoji)
- Honest about workload

## Quality Checks
- ✅ Briefing file created in `/Briefings/`
- ✅ Dashboard updated with summary
- ✅ All high-priority items mentioned
- ✅ Time estimates realistic
- ✅ No technical jargon
- ✅ Length: 200-400 words

## Special Cases

### No Activity Overnight
```markdown
## 🌙 Overnight Activity

All quiet! No new emails or urgent items.

**Recommendation**: Good opportunity to tackle [pending project].
```

### Overbooked Day
```markdown
## ⚠️ Capacity Alert

You have 8 hours of tasks scheduled but only 6 hours available.

**Suggestions:**
- Delegate [task X] if possible
- Move [task Y] to tomorrow (not urgent)
- Block 1 hour of "no meetings" time
```

### Vacation/Out of Office
```markdown
## 🏖️ Out of Office Mode

Monitoring only. No briefing generated.
- X items queued for your return
- No urgent escalations
```