# Task Manager Skill

## Purpose
Organize, prioritize, and track tasks through their lifecycle.

## Task Lifecycle
```
New Task → In_Progress → Completed → Archived
    ↓           ↓            ↓
 Needs_Action  Blocked     Done/
```

## Process

### Step 1: Task Intake
When new task file appears in `/Needs_Action/`:

Read task metadata:
```yaml
---
type: task
title: Task description
priority: high/medium/low
category: email/project/admin
created: timestamp
deadline: YYYY-MM-DD (optional)
estimated_time: 30min/1hr/etc (optional)
---
```

### Step 2: Categorize by Urgency Matrix

| Urgent? | Important? | Action |
|---------|-----------|--------|
| Yes | Yes | **DO TODAY** - Add to top of Dashboard |
| No | Yes | **SCHEDULE** - Add to "This Week" section |
| Yes | No | **QUICK WIN** - Note for batch processing |
| No | No | **BACKLOG** - Weekly review list |

### Step 3: Break Down Complex Tasks

If task seems large (>2 hours estimated):
- Create subtasks
- Add checkbox list
- Estimate each subtask separately

Example:
```markdown
## 📋 Project: Website Redesign

- [ ] Research competitor sites (1 hr)
- [ ] Create wireframes (2 hrs)
- [ ] Get client approval (waiting)
- [ ] Implement design (4 hrs)
```

### Step 4: Update Dashboard

Add to appropriate section:

**High Priority:**
```markdown
## 🔥 High Priority (Needs Immediate Attention)

- [ ] 🚨 **DEADLINE TODAY**: Submit proposal to Client X
  - Est. time: 1 hour
  - Status: 60% complete
  - Blocker: Waiting on pricing from vendor
  - 🔗 [[In_Progress/TASK_proposal_client_x]]
```

**This Week:**
```markdown
## 📅 This Week's Focus

### Monday
- [ ] Review Q1 financials (2 hrs)
- [ ] Team standup meeting (30 min)

### Tuesday
- [ ] Client presentation prep (3 hrs)
```

### Step 5: Track Progress

Maintain progress indicators:
- `🟢 Started` - Work begun
- `🟡 In Progress` - Actively working
- `🔴 Blocked` - Waiting on something
- `✅ Complete` - Finished

### Step 6: Handle Blockers

If task is blocked:
1. Move to "Blocked" section
2. Note what's blocking it
3. Set follow-up reminder
4. Suggest alternatives if possible
```markdown
## ⛔ Blocked Tasks

- [ ] Deploy new feature
  - Blocked by: Waiting for server access from IT
  - Requested: 2025-01-05
  - Follow-up: Check again on 2025-01-07
  - Alternative: Test on staging server instead?
```

### Step 7: Daily Cleanup

End of day (6 PM):
- Move completed tasks to `/Done/`
- Archive tasks older than 7 days
- Update progress percentages
- Prepare tomorrow's focus list

## Output to Dashboard

### Morning Briefing Section
```markdown
## 🌅 Today's Focus ({{date}})

**Top 3 Priorities:**
1. ⚡ Complete client proposal - DUE TODAY
2. 📞 Schedule Q1 review meeting
3. 📧 Respond to 5 pending emails

**Time Allocated:**
- High Priority: 4 hours
- Meetings: 1.5 hours
- Email: 1 hour
- Buffer: 1.5 hours

**Potential Blockers:**
- None identified ✅
```

## Quality Checks
- ✅ No task in multiple sections
- ✅ Deadlines clearly visible
- ✅ All high-priority tasks have time estimates
- ✅ Blocked tasks have follow-up dates
- ✅ Completed tasks moved to Done/

## Smart Suggestions

Analyze patterns:
- "You have 3 tasks waiting on John - consider a quick sync call"
- "Website project deadline is Friday but only 40% complete - flag for review?"
- "You've completed 4 quick tasks - good momentum!"