"""
Customer Notifier for E-commerce Automation
Sends multi-channel notifications for order updates
"""

import json
import time
from typing import Dict, List
from dataclasses import dataclass


@dataclass
class Notification:
    """Customer notification"""
    channel: str  # email, sms, whatsapp
    recipient: str
    subject: str
    message: str
    status: str = "pending"
    sent_at: str = None
    error: str = None


class CustomerNotifier:
    """Send multi-channel customer notifications"""

    def __init__(self, templates_file: str = "mock_data/notification_templates.json"):
        self.templates = self._load_templates(templates_file)
        self.notifications = []

    def _load_templates(self, file_path: str) -> Dict:
        """Load notification templates"""
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return self._get_default_templates()

    def _get_default_templates(self) -> Dict:
        """Default notification templates"""
        return {
            "order_created": {
                "email": {
                    "subject": "Order Confirmation - #{order_id}",
                    "message": "Thank you for your order! We've received your order #{order_id} and will begin processing it immediately.\n\nOrder Details:\n• Order ID: {order_id}\n• Total: ${total}\n• Items: {item_count}\n\nYou'll receive updates as your order progresses."
                },
                "sms": {
                    "message": "Thanks for order #{order_id}! Total: ${total}. We'll send updates."
                },
                "whatsapp": {
                    "message": "🛒 Order Confirmed! Order #{order_id}\n\nTotal: ${total}\nItems: {item_count}\n\nWe'll keep you updated on your order status!"
                }
            },
            "order_shipped": {
                "email": {
                    "subject": "Your Order Has Shipped! 🚚",
                    "message": "Great news! Your order #{order_id} has been shipped and is on its way to you.\n\nShipping Details:\n• Tracking Number: {tracking_number}\n• Carrier: {carrier}\n• Estimated Delivery: {delivery_date}\n\nTrack your package: {tracking_url}\n\nThank you for shopping with us!"
                },
                "sms": {
                    "message": "Order #{order_id} shipped! Track: {tracking_number} Est. delivery: {delivery_date}"
                },
                "whatsapp": {
                    "message": "🚚 Order #{order_id} Shipped!\n\nTracking: {tracking_number}\nCarrier: {carrier}\nEst. Delivery: {delivery_date}\n\nTrack here: {tracking_url}"
                }
            },
            "order_delivered": {
                "email": {
                    "subject": "Order Delivered! 📦",
                    "message": "Your order #{order_id} has been delivered! We hope you enjoy your purchase.\n\nIf you have any questions or concerns, please don't hesitate to contact our customer support team.\n\nWe'd love to hear your feedback! Please take a moment to review your purchase: {review_url}"
                },
                "sms": {
                    "message": "Order #{order_id} delivered! Thanks for your purchase. Review: {review_url}"
                },
                "whatsapp": {
                    "message": "📦 Order #{order_id} Delivered!\n\nEnjoy your purchase! We'd love your feedback: {review_url}\n\nNeed help? We're here for you!"
                }
            },
            "order_cancelled": {
                "email": {
                    "subject": "Order Cancelled - #{order_id}",
                    "message": "Your order #{order_id} has been cancelled as requested. If you paid by credit card, a refund has been processed and should appear on your statement within 5-7 business days.\n\nIf you have any questions, please contact our customer support team."
                },
                "sms": {
                    "message": "Order #{order_id} cancelled. Refund processed within 5-7 days."
                },
                "whatsapp": {
                    "message": "❌ Order #{order_id} Cancelled\n\nYour order has been cancelled. Refund will be processed within 5-7 business days.\n\nNeed help? Contact us!"
                }
            }
        }

    def send_notification(
        self,
        order_id: str,
        event_type: str,
        recipient: str,
        channels: List[str],
        data: Dict = None
    ) -> List[Notification]:
        """
        Send notification via multiple channels

        Args:
            order_id: Order ID
            event_type: Event type (order_created, order_shipped, etc.)
            recipient: Customer email/phone
            channels: List of channels (email, sms, whatsapp)
            data: Additional data for template

        Returns:
            List of sent notifications
        """
        if data is None:
            data = {}

        sent_notifications = []

        for channel in channels:
            if channel not in ['email', 'sms', 'whatsapp']:
                continue

            # Get template
            template = self.templates.get(event_type, {}).get(channel, {})

            if not template:
                print(f"   ⚠️  No template for {event_type} via {channel}")
                continue

            # Populate template
            try:
                message = template['message'].format(order_id=order_id, **data)
                subject = template.get('subject', '').format(order_id=order_id, **data)
            except KeyError as e:
                print(f"   ❌ Template error: {e}")
                continue

            # Send notification (mock)
            notification = Notification(
                channel=channel,
                recipient=recipient,
                subject=subject,
                message=message,
                status="sent",
                sent_at=time.strftime("%Y-%m-%d %H:%M:%S")
            )

            sent_notifications.append(notification)
            self.notifications.append(notification)

            print(f"   ✅ {channel.upper()} sent to {recipient}")

        return sent_notifications

    def send_order_created(
        self,
        order_id: str,
        recipient: str,
        total: float,
        item_count: int,
        channels: List[str] = None
    ) -> List[Notification]:
        """
        Send order created notification

        Args:
            order_id: Order ID
            recipient: Customer email/phone
            total: Order total
            item_count: Number of items
            channels: Channels to send (default: all)

        Returns:
            List of sent notifications
        """
        if channels is None:
            channels = ['email', 'sms', 'whatsapp']

        data = {
            'total': f"{total:.2f}",
            'item_count': item_count
        }

        return self.send_notification(
            order_id=order_id,
            event_type='order_created',
            recipient=recipient,
            channels=channels,
            data=data
        )

    def send_order_shipped(
        self,
        order_id: str,
        recipient: str,
        tracking_number: str,
        carrier: str,
        delivery_date: str,
        tracking_url: str,
        channels: List[str] = None
    ) -> List[Notification]:
        """
        Send order shipped notification

        Args:
            order_id: Order ID
            recipient: Customer email/phone
            tracking_number: Tracking number
            carrier: Shipping carrier
            delivery_date: Estimated delivery date
            tracking_url: Tracking URL
            channels: Channels to send (default: all)

        Returns:
            List of sent notifications
        """
        if channels is None:
            channels = ['email', 'sms', 'whatsapp']

        data = {
            'tracking_number': tracking_number,
            'carrier': carrier,
            'delivery_date': delivery_date,
            'tracking_url': tracking_url
        }

        return self.send_notification(
            order_id=order_id,
            event_type='order_shipped',
            recipient=recipient,
            channels=channels,
            data=data
        )

    def send_order_delivered(
        self,
        order_id: str,
        recipient: str,
        review_url: str,
        channels: List[str] = None
    ) -> List[Notification]:
        """
        Send order delivered notification

        Args:
            order_id: Order ID
            recipient: Customer email/phone
            review_url: Review URL
            channels: Channels to send (default: all)

        Returns:
            List of sent notifications
        """
        if channels is None:
            channels = ['email', 'sms', 'whatsapp']

        data = {
            'review_url': review_url
        }

        return self.send_notification(
            order_id=order_id,
            event_type='order_delivered',
            recipient=recipient,
            channels=channels,
            data=data
        )

    def send_order_cancelled(
        self,
        order_id: str,
        recipient: str,
        channels: List[str] = None
    ) -> List[Notification]:
        """
        Send order cancelled notification

        Args:
            order_id: Order ID
            recipient: Customer email/phone
            channels: Channels to send (default: all)

        Returns:
            List of sent notifications
        """
        if channels is None:
            channels = ['email', 'sms', 'whatsapp']

        return self.send_notification(
            order_id=order_id,
            event_type='order_cancelled',
            recipient=recipient,
            channels=channels
        )

    def get_notification_stats(self) -> Dict:
        """
        Get notification statistics

        Returns:
            Dictionary with stats
        """
        total = len(self.notifications)
        by_channel = {}
        by_status = {}

        for notification in self.notifications:
            # Count by channel
            channel = notification.channel
            by_channel[channel] = by_channel.get(channel, 0) + 1

            # Count by status
            status = notification.status
            by_status[status] = by_status.get(status, 0) + 1

        return {
            "total_notifications": total,
            "by_channel": by_channel,
            "by_status": by_status
        }


def main():
    """Demo customer notifier"""
    print("=" * 70)
    print("  CUSTOMER NOTIFIER DEMO")
    print("=" * 70)
    print()

    # Initialize notifier
    notifier = CustomerNotifier()

    # Scenario 1: Order created
    print("1. ORDER CREATED - ORDER-001")
    print("-" * 70)
    notifier.send_order_created(
        order_id="ORDER-001",
        recipient="john.doe@example.com",
        total=99.99,
        item_count=2,
        channels=['email', 'sms', 'whatsapp']
    )

    print()

    # Scenario 2: Order shipped
    print("2. ORDER SHIPPED - ORDER-001")
    print("-" * 70)
    notifier.send_order_shipped(
        order_id="ORDER-001",
        recipient="john.doe@example.com",
        tracking_number="TRK-001-ABC",
        carrier="FedEx",
        delivery_date="2024-02-02",
        tracking_url="https://track.fedex.com/TRK-001-ABC",
        channels=['email', 'sms', 'whatsapp']
    )

    print()

    # Scenario 3: Order delivered
    print("3. ORDER DELIVERED - ORDER-001")
    print("-" * 70)
    notifier.send_order_delivered(
        order_id="ORDER-001",
        recipient="john.doe@example.com",
        review_url="https://example.com/review/ORDER-001",
        channels=['email']
    )

    print()

    # Scenario 4: Order cancelled
    print("4. ORDER CANCELLED - ORDER-002")
    print("-" * 70)
    notifier.send_order_cancelled(
        order_id="ORDER-002",
        recipient="jane.smith@example.com",
        channels=['email', 'sms']
    )

    # Show statistics
    print("\n" + "=" * 70)
    print("  NOTIFICATION STATISTICS")
    print("=" * 70)

    stats = notifier.get_notification_stats()

    print(f"\nTotal Notifications Sent: {stats['total_notifications']}")
    print("\nBy Channel:")
    for channel, count in stats['by_channel'].items():
        print(f"  • {channel.upper()}: {count}")

    print("\nBy Status:")
    for status, count in stats['by_status'].items():
        print(f"  • {status.upper()}: {count}")

    print("\n" + "=" * 70)
    print("  DEMO COMPLETE")
    print("=" * 70)
    print()
    print("In production:")
    print("• Integrate with real email service (SendGrid, AWS SES)")
    print("• Connect to SMS provider (Twilio, AWS SNS)")
    print("• Integrate with WhatsApp API (Twilio, Meta)")
    print("• Implement delivery tracking and retry logic")
    print("• Add unsubscribe/opt-out management")


if __name__ == "__main__":
    main()
