"""
Configuration for Data Pipelines
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Shopify Configuration
SHOPIFY_STORE_URL = os.getenv("SHOPIFY_STORE_URL", "your-store.myshopify.com")
SHOPIFY_ACCESS_TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN", "your-shopify-token")
SHOPIFY_API_VERSION = "2024-01"

# Stripe Configuration
STRIPE_API_KEY = os.getenv("STRIPE_API_KEY", "your-stripe-api-key")
STRIPE_API_URL = "https://api.stripe.com/v1"

# CRM Configuration
CRM_API_ENDPOINT = os.getenv("CRM_API_ENDPOINT", "https://api.crm-system.com/v1")
CRM_API_KEY = os.getenv("CRM_API_KEY", "your-crm-api-key")

# Dashboard Configuration
DASHBOARD_API_URL = os.getenv("DASHBOARD_API_URL", "https://api.dashboard-service.com/v1")
DASHBOARD_API_KEY = os.getenv("DASHBOARD_API_KEY", "your-dashboard-api-key")

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/analytics")

# Redis Configuration (for Celery)
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# Pipeline Configuration
PROCESSING_SCHEDULE = "0 8 * * *"  # Daily at 8 AM
BATCH_SIZE = 1000  # Process 1000 records at a time
MAX_RETRIES = 3

# Reporting Configuration
REPORT_RECIPIENTS = os.getenv("REPORT_RECIPIENTS", "reports@company.com").split(",")
REPORT_TIMEZONE = "America/New_York"

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "data_pipelines.log"
