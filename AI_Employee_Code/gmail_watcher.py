"""
Gmail Watcher - Monitors Gmail and creates task files for AI processing
"""

import os
import time
import json
import logging
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from dotenv import load_dotenv

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Load environment variables
load_dotenv()

# Configuration
VAULT_PATH = Path(os.getenv('VAULT_PATH'))
CREDENTIALS_PATH = Path(os.getenv('GMAIL_CREDENTIALS_PATH'))
CHECK_INTERVAL = int(os.getenv('CHECK_INTERVAL', 300))  # 5 minutes
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(VAULT_PATH / 'Logs' / f'watcher_{datetime.now().date()}.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('GmailWatcher')


class GmailWatcher:
    """Monitors Gmail for new messages and creates task files"""
    
    def __init__(self):
        self.vault_path = VAULT_PATH
        self.needs_action = self.vault_path / 'Needs_Action'
        self.logs_dir = self.vault_path / 'Logs'
        self.service = None
        self.processed_ids_file = self.vault_path / '.processed_email_ids.json'
        self.processed_ids = self._load_processed_ids()
        
        # Ensure directories exist
        self.needs_action.mkdir(exist_ok=True)
        self.logs_dir.mkdir(exist_ok=True)
        
        logger.info(f"Initialized Gmail Watcher - Vault: {self.vault_path}")
    
    def _load_processed_ids(self) -> set:
        """Load previously processed email IDs"""
        if self.processed_ids_file.exists():
            with open(self.processed_ids_file, 'r') as f:
                return set(json.load(f))
        return set()
    
    def _save_processed_ids(self):
        """Save processed email IDs to file"""
        with open(self.processed_ids_file, 'w') as f:
            json.dump(list(self.processed_ids), f)
    
    def authenticate(self):
        """Authenticate with Gmail API"""
        creds = None
        token_path = CREDENTIALS_PATH.parent / 'gmail_token.json'
        
        # Load existing token
        if token_path.exists():
            creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
        
        # If no valid credentials, let user log in
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                logger.info("Refreshing expired token...")
                creds.refresh(Request())
            else:
                logger.info("Starting OAuth flow - browser will open...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(CREDENTIALS_PATH), SCOPES
                )
                creds = flow.run_local_server(port=0)
            
            # Save token for future use
            with open(token_path, 'w') as token:
                token.write(creds.to_json())
            logger.info("Authentication successful!")
        
        self.service = build('gmail', 'v1', credentials=creds)
        logger.info("Gmail service initialized")
    
    def check_for_new_emails(self) -> List[Dict]:
        """Check for new unread emails"""
        try:
            # Search for unread emails from the last 24 hours
            yesterday = datetime.now() - timedelta(days=1)
            query = f'is:unread after:{yesterday.strftime("%Y/%m/%d")}'
            
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=50
            ).execute()
            
            messages = results.get('messages', [])
            
            # Filter out already processed messages
            new_messages = [
                msg for msg in messages 
                if msg['id'] not in self.processed_ids
            ]
            
            logger.info(f"Found {len(new_messages)} new unread emails")
            return new_messages
            
        except HttpError as error:
            logger.error(f"Gmail API error: {error}")
            return []
    
    def get_email_details(self, message_id: str) -> Optional[Dict]:
        """Fetch full email details"""
        try:
            message = self.service.users().messages().get(
                userId='me',
                id=message_id,
                format='full'
            ).execute()
            
            # Extract headers
            headers = {
                h['name']: h['value']
                for h in message['payload']['headers']
            }
            
            # Get email body
            body = self._get_email_body(message['payload'])
            
            return {
                'id': message_id,
                'thread_id': message['threadId'],
                'from': headers.get('From', 'Unknown'),
                'to': headers.get('To', ''),
                'subject': headers.get('Subject', 'No Subject'),
                'date': headers.get('Date', ''),
                'body': body,
                'snippet': message.get('snippet', ''),
                'labels': message.get('labelIds', [])
            }
            
        except HttpError as error:
            logger.error(f"Error fetching email {message_id}: {error}")
            return None
    
    def _get_email_body(self, payload: Dict) -> str:
        """Extract email body from payload"""
        body = ""
        
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    if 'data' in part['body']:
                        import base64
                        body = base64.urlsafe_b64decode(
                            part['body']['data']
                        ).decode('utf-8')
                        break
        elif 'body' in payload and 'data' in payload['body']:
            import base64
            body = base64.urlsafe_b64decode(
                payload['body']['data']
            ).decode('utf-8')
        
        return body[:500]  # Limit to first 500 chars
    
    def determine_priority(self, email: Dict) -> str:
        """Determine email priority based on handbook rules"""
        subject = email['subject'].upper()
        from_email = email['from'].lower()
        body = email.get('body', '').upper()
        
        # HIGH priority keywords
        high_keywords = [
            'URGENT', 'ASAP', 'IMMEDIATE', 'CRITICAL', 'EMERGENCY',
            'ACTION REQUIRED', 'DEADLINE', 'PAYMENT', 'INVOICE', 'CONTRACT'
        ]
        
        # Check for high priority
        if any(keyword in subject for keyword in high_keywords):
            return 'HIGH'
        if any(keyword in body for keyword in high_keywords):
            return 'HIGH'
        
        # VIP senders (you can customize this)
        vip_domains = ['important-client.com', 'boss-company.com']
        if any(domain in from_email for domain in vip_domains):
            return 'HIGH'
        
        # MEDIUM priority (default for most emails)
        return 'MEDIUM'
    
    def create_task_file(self, email: Dict):
        """Create a task file for the AI to process"""
        priority = self.determine_priority(email)
        
        # Create filename
        safe_subject = "".join(
            c for c in email['subject'][:50] 
            if c.isalnum() or c in (' ', '-', '_')
        ).rstrip()
        filename = f"EMAIL_{email['id'][:12]}_{safe_subject}.md"
        filepath = self.needs_action / filename
        
        # Determine priority emoji
        priority_emoji = {
            'HIGH': '🔴',
            'MEDIUM': '🟡',
            'LOW': '🟢'
        }
        
        # Create task file content
        content = f"""---
type: email
email_id: {email['id']}
thread_id: {email['thread_id']}
from: {email['from']}
subject: {email['subject']}
date: {email['date']}
priority: {priority}
status: pending
created: {datetime.now().isoformat()}
---

# {priority_emoji[priority]} Email: {email['subject']}

## 📬 Details
- **From**: {email['from']}
- **Received**: {email['date']}
- **Priority**: {priority}
- **Labels**: {', '.join(email['labels'])}

## 📄 Content Preview
{email['snippet']}

---

## 🤖 AI Instructions

Please process this email according to the Company Handbook rules:

1. **Categorize** this email (work/personal/newsletter/etc.)
2. **Determine action needed**:
   - Reply required?
   - Forward to someone?
   - Create task?
   - Just FYI?
3. **Estimate response time** needed
4. **Draft suggested response** (if applicable)
5. **Update Dashboard** with this email
6. **Move this file** to `/In_Progress/` when you start processing

## ✅ Completion Checklist
- [ ] Email categorized
- [ ] Action determined
- [ ] Dashboard updated
- [ ] File moved to In_Progress
- [ ] Suggested response drafted (if needed)

---

*Auto-generated by Gmail Watcher on {datetime.now().strftime("%Y-%m-%d at %H:%M:%S")}*
"""
        
        # Write file
        filepath.write_text(content, encoding='utf-8')
        logger.info(f"Created task file: {filename} (Priority: {priority})")
        
        # Log to daily log
        self._log_activity(email, priority)
        
        # Mark as processed
        self.processed_ids.add(email['id'])
        self._save_processed_ids()
    
    def _log_activity(self, email: Dict, priority: str):
        """Log watcher activity"""
        log_file = self.logs_dir / f"{datetime.now().date()}.md"
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"\n[{timestamp}] 📧 New email: \"{email['subject']}\" from {email['from']} - Priority: {priority}"
        
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry)
    
    def run(self):
        """Main watcher loop"""
        logger.info("=" * 60)
        logger.info("Gmail Watcher Started")
        logger.info(f"Checking every {CHECK_INTERVAL} seconds")
        logger.info(f"Vault: {self.vault_path}")
        logger.info("=" * 60)
        
        # Authenticate first
        self.authenticate()
        
        iteration = 0
        while True:
            try:
                iteration += 1
                logger.info(f"\n--- Check #{iteration} at {datetime.now().strftime('%H:%M:%S')} ---")
                
                # Check for new emails
                new_messages = self.check_for_new_emails()
                
                if new_messages:
                    logger.info(f"Processing {len(new_messages)} new emails...")
                    
                    for message in new_messages:
                        email_details = self.get_email_details(message['id'])
                        if email_details:
                            self.create_task_file(email_details)
                    
                    logger.info(f"✅ Created {len(new_messages)} task files")
                else:
                    logger.info("No new emails")
                
                # Wait before next check
                logger.info(f"Sleeping for {CHECK_INTERVAL} seconds...")
                time.sleep(CHECK_INTERVAL)
                
            except KeyboardInterrupt:
                logger.info("\n\nShutting down gracefully...")
                break
            except Exception as e:
                logger.error(f"Unexpected error: {e}", exc_info=True)
                logger.info("Waiting 60 seconds before retry...")
                time.sleep(60)


if __name__ == "__main__":
    watcher = GmailWatcher()
    watcher.run()