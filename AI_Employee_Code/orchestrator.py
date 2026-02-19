"""
Master Orchestrator - Manages the AI Employee system
Windows-compatible version
"""

import os
import time
import subprocess
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
import logging

load_dotenv()

import sys
try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except AttributeError:
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer)
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer)

# Use Path for cross-platform compatibility
VAULT_PATH = Path(os.getenv('VAULT_PATH'))

# Custom formatter to handle emoji encoding on Windows
class SafeFormatter(logging.Formatter):
    def format(self, record):
        # Replace emojis with ASCII-safe alternatives for console output
        msg = record.getMessage()
        emoji_map = {
            '🤖': '[BOT]',
            '📅': '[DATE]',
            '✅': '[OK]',
            '❌': '[ERROR]',
            '👀': '[WATCH]',
            '⏰': '[TIME]',
            '📋': '[TASK]',
            '👋': '[EXIT]',
            '☀️': '[MORNING]',
        }
        for emoji, replacement in emoji_map.items():
            msg = msg.replace(emoji, replacement)
        record.msg = msg
        record.args = ()
        return super().format(record)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(VAULT_PATH / 'Logs' / f'orchestrator_{datetime.now().date()}.log', encoding='utf-8'),
        logging.StreamHandler(stream=sys.stdout)
    ]
)

# Apply custom formatter to all handlers
formatter = SafeFormatter('%(asctime)s - %(levelname)s - %(message)s')
for handler in logging.root.handlers:
    handler.setFormatter(formatter)

logger = logging.getLogger('Orchestrator')


class AIEmployeeOrchestrator:
    """Manages the AI Employee workflows"""
    
    def __init__(self):
        self.vault = VAULT_PATH
        self.needs_action = self.vault / 'Needs_Action'
        self.in_progress = self.vault / 'In_Progress'
        self.skills = self.vault / 'Skills'
        self.logs = self.vault / 'Logs'
        
        # Ensure log directory exists
        self.logs.mkdir(exist_ok=True)
        
        logger.info(f"Orchestrator initialized - Vault: {self.vault}")
        
    def count_pending_tasks(self) -> int:
        """Count files in Needs_Action"""
        try:
            count = len(list(self.needs_action.glob('*.md')))
            return count
        except Exception as e:
            logger.error(f"Error counting tasks: {e}")
            return 0
    
    def trigger_claude_processing(self):
        """Trigger Claude to process pending tasks"""
        pending = self.count_pending_tasks()
        
        if pending == 0:
            logger.info("✅ No pending tasks to process")
            return
        
        logger.info(f"📋 Found {pending} tasks - triggering Claude Code...")
        
        # Create a processing prompt
        prompt = f"""I have {pending} new items in the /Needs_Action folder that need processing.

Please follow these steps:

1. Read ALL files in /Needs_Action/
2. For each file, follow the appropriate Agent Skill from /Skills/
3. Process emails using the email_processor skill
4. Update the Dashboard.md with new information
5. Move processed files to /In_Progress/
6. Create a brief summary of what you processed

Work autonomously through all items. Use the Company_Handbook.md as your guide for priorities and rules.

When complete, respond with: PROCESSING_COMPLETE
"""
        
        # Write prompt to a file for Claude
        prompt_file = self.vault / '.claude_prompt.txt'
        try:
            prompt_file.write_text(prompt, encoding='utf-8')
            logger.info("✅ Prompt created - Ready for Claude Code processing")
            logger.info("   Run: cd to vault and execute 'claude' to process")
        except Exception as e:
            logger.error(f"Error writing prompt: {e}")
        
    def generate_morning_briefing(self):
        """Generate morning briefing"""
        logger.info("☀️ Generating morning briefing...")
        
        prompt = f"""Please generate the morning briefing using the morning_briefing skill from /Skills/.

Follow the template exactly and create a comprehensive briefing for today.

Save it to /Briefings/{datetime.now().date()}_Morning.md

Then update the Dashboard.md with a summary at the top.

When complete, respond with: BRIEFING_COMPLETE
"""
        
        prompt_file = self.vault / '.claude_briefing_prompt.txt'
        try:
            prompt_file.write_text(prompt, encoding='utf-8')
            logger.info("✅ Morning briefing prompt ready")
        except Exception as e:
            logger.error(f"Error creating briefing prompt: {e}")
    
    def run_scheduled_tasks(self):
        """Run scheduled tasks based on time"""
        current_hour = datetime.now().hour
        current_minute = datetime.now().minute
        
        # Morning briefing at 8 AM (only once per day)
        if current_hour == 8 and current_minute < 5:  # Within first 5 min of 8 AM
            briefing_file = self.vault / 'Briefings' / f'{datetime.now().date()}_Morning.md'
            if not briefing_file.exists():
                logger.info("⏰ Time for morning briefing!")
                self.generate_morning_briefing()
        
        # Check for pending tasks every hour (at :00 minutes)
        if current_minute == 0:
            logger.info("🔍 Hourly check for pending tasks...")
            self.trigger_claude_processing()
    
    def health_check(self):
        """Verify system health"""
        issues = []
        
        if not self.vault.exists():
            issues.append(f"Vault not found: {self.vault}")
        if not self.needs_action.exists():
            issues.append(f"Needs_Action folder missing")
        if not self.skills.exists():
            issues.append(f"Skills folder missing")
            
        if issues:
            for issue in issues:
                logger.error(f"❌ {issue}")
            return False
        
        logger.info("✅ System health check passed")
        return True


def main():
    """Main orchestrator loop"""
    logger.info("=" * 60)
    logger.info("🤖 AI Employee Orchestrator Started")
    logger.info(f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 60)
    
    orchestrator = AIEmployeeOrchestrator()
    
    # Initial health check
    if not orchestrator.health_check():
        logger.error("System health check failed. Please fix issues and restart.")
        return
    
    logger.info("\n👀 Monitoring system every 5 minutes...")
    logger.info("⏰ Morning briefing: 8:00 AM daily")
    logger.info("📋 Task processing: Every hour on the hour")
    logger.info("Press Ctrl+C to stop\n")
    
    iteration = 0
    
    while True:
        try:
            iteration += 1
            
            # Log every 12 iterations (1 hour)
            if iteration % 12 == 0:
                logger.info(f"\n⏰ Hourly check - {datetime.now().strftime('%H:%M:%S')}")
            
            # Run scheduled tasks
            orchestrator.run_scheduled_tasks()
            
            # Sleep for 5 minutes
            time.sleep(300)
            
        except KeyboardInterrupt:
            logger.info("\n\n👋 Shutting down orchestrator...")
            logger.info("Goodbye!")
            break
        except Exception as e:
            logger.error(f"❌ Error: {e}", exc_info=True)
            logger.info("Waiting 60 seconds before retry...")
            time.sleep(60)


if __name__ == "__main__":
    main()