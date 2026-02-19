# AI Employee System

An autonomous AI-powered personal assistant that monitors your Gmail, processes emails, manages tasks, an`d generates daily briefings using **Claude Code** and a modular skill-based architecture.

## Overview

The AI Employee system automates your digital workflow by:

- 📧 **Monitoring Gmail** - Watches for new emails and creates actionable task files
- 🤖 **AI Processing** - Uses Claude Code to autonomously process tasks following defined skills
- 📋 **Task Management** - Organizes work through a structured vault system (Needs_Action → In_Progress)
- 📊 **Daily Briefings** - Generates morning briefings and maintains a live dashboard
- 🔔 **Scheduled Automation** - Runs hourly task checks and 8 AM briefings

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Gmail Watcher  │────▶│  Orchestrator    │────▶│  Claude Code    │
│  (gmail_watcher │     │  (orchestrator.py│     │  (AI Processing │
│      .py)       │     │   main loop)     │     │   via skills)   │
└─────────────────┘     └──────────────────┘     └─────────────────┘
         │                       │                        │
         ▼                       ▼                        ▼
  Creates task files      Manages workflows         Executes skills
  in Needs_Action/        & scheduled tasks         from Skills/
```

## Project Structure

```
ai-employee/
├── main.py              # Entry point (placeholder)
├── orchestrator.py      # Master controller - manages workflows & scheduling
├── gmail_watcher.py     # Gmail API monitor - creates task files from emails
├── run_claude_task.ps1  # PowerShell script to execute Claude Code tasks
├── .env                 # Environment configuration (VAULT_PATH, credentials)
├── gmail_credentials.json  # Gmail OAuth credentials
├── gmail_token.json     # OAuth token (auto-generated after first auth)
└── secure/
    └── session/
        └── state.json   # Session state management
```

## Vault Structure (External)

The system operates on an Obsidian vault defined by `VAULT_PATH`:

```
AI_Employee_Vault/
├── Needs_Action/        # Incoming tasks awaiting processing
├── In_Progress/         # Tasks currently being worked on
├── Skills/              # Agent skill definitions & Company Handbook
├── Briefings/           # Daily morning briefings
├── Logs/                # System logs (orchestrator, watcher)
├── Dashboard.md         # Live status dashboard
└── Company_Handbook.md  # Rules, priorities, and operating procedures
```

## Installation

### Prerequisites

- **Python 3.10+**
- **uv** package manager (or pip)
- **Claude Code** CLI installed and authenticated
- **Gmail API credentials** (`gmail_credentials.json`)

### Setup

1. **Clone and install dependencies:**
   ```bash
   uv sync
   ```

2. **Configure environment:**
   Edit `.env` with your paths:
   ```env
   VAULT_PATH=C:\Path\To\Your\Obsidian Vault\AI_Employee_Vault
   GMAIL_CREDENTIALS_PATH=C:\Path\To\gmail_credentials.json
   CHECK_INTERVAL=300
   TIMEZONE=America/New_York
   ```

3. **Create vault structure:**
   Ensure all required folders exist in your vault:
   ```
   Needs_Action/, In_Progress/, Skills/, Briefings/, Logs/
   ```

4. **Authenticate Gmail (first run only):**
   Running `gmail_watcher.py` will open a browser for OAuth authentication.

## Usage

### Start Gmail Watcher

Monitors Gmail and creates task files for new emails:

```bash
uv run python gmail_watcher.py
```

**What it does:**
- Authenticates with Gmail API (opens browser on first run)
- Checks for unread emails every 5 minutes
- Creates markdown task files in `Needs_Action/` with priority levels
- Tracks processed emails to avoid duplicates

### Start Orchestrator

Manages scheduled tasks and triggers Claude Code processing:

```bash
uv run python orchestrator.py
```

**Scheduled tasks:**
| Time | Task |
|------|------|
| 8:00 AM daily | Generate morning briefing |
| Every hour (:00) | Process pending tasks in Needs_Action |

**Manual processing:**
When tasks are pending, the orchestrator creates `.claude_prompt.txt` in the vault. Execute:

```bash
cd "C:\Path\To\Vault"
claude
```

Or use the PowerShell helper:
```powershell
.\run_claude_task.ps1 .claude_prompt.txt
```

## Components

### Gmail Watcher (`gmail_watcher.py`)

- **Authentication:** OAuth 2.0 flow with token persistence
- **Email scanning:** Checks unread emails from last 24 hours
- **Priority detection:**
  - 🔴 **HIGH**: Urgent keywords (ASAP, CRITICAL, DEADLINE), VIP senders
  - 🟡 **MEDIUM**: Default for standard emails
  - 🟢 **LOW**: Newsletters, notifications
- **Task file creation:** Generates structured markdown with AI instructions

### Orchestrator (`orchestrator.py`)

- **Health checks:** Validates vault structure on startup
- **Scheduling:** Time-based task triggers (briefings, hourly checks)
- **Logging:** UTF-8 safe logging with emoji support for Windows
- **Graceful shutdown:** Handles Ctrl+C cleanly

### Claude Task Runner (`run_claude_task.ps1`)

- Reads prompt files from the vault
- Executes Claude Code with proper context
- Archives processed prompts for audit trail

## Configuration

### Environment Variables (`.env`)

| Variable | Description | Default |
|----------|-------------|---------|
| `VAULT_PATH` | Path to Obsidian vault | Required |
| `GMAIL_CREDENTIALS_PATH` | Path to Gmail OAuth credentials | Required |
| `CHECK_INTERVAL` | Gmail check frequency (seconds) | `300` |
| `LOG_LEVEL` | Logging verbosity | `INFO` |
| `TIMEZONE` | Your timezone | `America/New_York` |

### Customization

**Priority rules:** Edit `determine_priority()` in `gmail_watcher.py`:
```python
# Add VIP sender domains
vip_domains = ['important-client.com', 'boss-company.com']

# Add high-priority keywords
high_keywords = ['URGENT', 'ASAP', 'IMMEDIATE', ...]
```

**Schedule times:** Edit `run_scheduled_tasks()` in `orchestrator.py`:
```python
# Change morning briefing time
if current_hour == 8 and current_minute < 5:  # 8:00-8:05 AM
```

## Logging

Logs are written to `Vault/Logs/`:
- `orchestrator_YYYY-MM-DD.log` - Orchestrator activity
- `watcher_YYYY-MM-DD.log` - Gmail watcher activity
- Daily activity summaries in `YYYY-MM-DD.md`

## Security

⚠️ **Never commit these files:**
- `.env` - Contains your paths and settings
- `gmail_credentials.json` - OAuth client secrets
- `gmail_token.json` - Your authentication token
- `secure/session/state.json` - Session data

These are excluded via `.gitignore` by default.

## Troubleshooting

### Gmail authentication fails
- Delete `gmail_token.json` and re-run `gmail_watcher.py`
- Ensure `gmail_credentials.json` has correct OAuth scopes

### Claude Code not responding
- Verify Claude Code is installed: `claude --version`
- Check you're authenticated: `claude login`
- Ensure vault path is correct in prompts

### Tasks not processing
- Check `Needs_Action/` folder has `.md` files
- Verify `.claude_prompt.txt` is created by orchestrator
- Run Claude manually in the vault directory

### Logs show encoding errors (Windows)
- The orchestrator uses a custom formatter for emoji-safe logging
- Check logs in `Vault/Logs/` for full details

## Development

### Running tests
(Add tests as needed - currently no test suite)

### Adding new skills
1. Create skill definition in `Vault/Skills/`
2. Reference skill in Company Handbook
3. Claude Code will discover and use it autonomously

## License

MIT

---

**Quick Start:**
```bash
# Terminal 1: Start Gmail watcher
uv run python gmail_watcher.py

# Terminal 2: Start orchestrator
uv run python orchestrator.py
```
