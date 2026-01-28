"""
Configuration for Customer Support Automation
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# GPT-4 API Configuration
GPT4_API_KEY = os.getenv("GPT4_API_KEY", "your-gpt4-api-key-here")
GPT4_API_URL = "https://api.openai.com/v1/chat/completions"
GPT4_MODEL = "gpt-4"

# Slack Configuration
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "your-slack-webhook-url")
SLACK_CHANNEL = "#customer-support"

# CRM Configuration
CRM_API_ENDPOINT = os.getenv("CRM_API_ENDPOINT", "https://api.crm-system.com/v1")
CRM_API_KEY = os.getenv("CRM_API_KEY", "your-crm-api-key")

# Ticket System Configuration
TICKET_API_ENDPOINT = os.getenv("TICKET_API_ENDPOINT", "https://api.ticketsystem.com/v1")
TICKET_API_KEY = os.getenv("TICKET_API_KEY", "your-ticket-api-key")

# Escalation Thresholds
ESCALATION_URGENT_THRESHOLD = 0.8  # 80% negative sentiment
ESCALATION_HIGH_THRESHOLD = 0.6      # 60% negative sentiment
AUTO_REPLY_ENABLED = True

# Response Configuration
MAX_AUTO_REPLY_LENGTH = 500
RESPONSE_DELAY_SECONDS = 60  # Wait 1 minute before auto-reply

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "customer_support.log"
