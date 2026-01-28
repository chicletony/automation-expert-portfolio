"""
Configuration for E-commerce Integration
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Shopify Configuration
SHOPIFY_STORE_URL = os.getenv("SHOPIFY_STORE_URL", "your-store.myshopify.com")
SHOPIFY_ACCESS_TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN", "your-shopify-access-token")
SHOPIFY_API_VERSION = "2024-01"

# Fulfillment Service Configuration
FULFILLMENT_API_URL = os.getenv("FULFILLMENT_API_URL", "https://api.fulfillment-service.com/v1")
FULFILLMENT_API_KEY = os.getenv("FULFILLMENT_API_KEY", "your-fulfillment-api-key")

# Notification Service Configuration
NOTIFICATION_API_URL = os.getenv("NOTIFICATION_API_URL", "https://api.notification-service.com/v1")
NOTIFICATION_API_KEY = os.getenv("NOTIFICATION_API_KEY", "your-notification-api-key")

# Webhook Configuration
WEBHOOK_SECRET = os.getenv("SHOPIFY_WEBHOOK_SECRET", "your-webhook-secret")
WEBHOOK_VERIFY_SSL = True

# Order Processing Configuration
ORDER_PROCESSING_TIMEOUT = 30  # seconds
INVENTORY_CHECK_ENABLED = True
AUTO_FULFILL_ENABLED = True

# Notification Configuration
EMAIL_NOTIFICATIONS_ENABLED = True
SMS_NOTIFICATIONS_ENABLED = True
WHATSAPP_NOTIFICATIONS_ENABLED = True

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "ecommerce.log"
