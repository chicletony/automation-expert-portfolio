"""
Order Status Updater for E-commerce Automation
Manages order lifecycle and state machine
"""

import json
import time
from typing import Dict, List
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum


class OrderStatus(Enum):
    """Order status enum"""
    CREATED = "created"
    PROCESSING = "processing"
    FULFILLED = "fulfilled"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"


@dataclass
class Order:
    """E-commerce order"""
    order_id: str
    customer_email: str
    customer_name: str
    total_price: float
    items: List[Dict]
    status: OrderStatus
    tracking_number: str = None
    estimated_delivery: str = None
    created_at: str = None
    updated_at: str = None
    notes: List[str] = None

    def __post_init__(self):
        if self.notes is None:
            self.notes = []


class OrderStatusUpdater:
    """Update and manage order status"""

    def __init__(self):
        self.orders = {}
        self.status_transitions = {
            OrderStatus.CREATED: [OrderStatus.PROCESSING, OrderStatus.CANCELLED],
            OrderStatus.PROCESSING: [OrderStatus.FULFILLED, OrderStatus.CANCELLED],
            OrderStatus.FULFILLED: [OrderStatus.SHIPPED],
            OrderStatus.SHIPPED: [OrderStatus.DELIVERED],
            OrderStatus.CANCELLED: [OrderStatus.REFUNDED],
            OrderStatus.DELIVERED: []  # Final state
        }

    def create_order(self, order_data: Dict) -> Order:
        """
        Create new order

        Args:
            order_data: Order data from webhook

        Returns:
            Order object
        """
        order = Order(
            order_id=order_data['id'],
            customer_email=order_data['customer']['email'],
            customer_name=order_data['customer']['first_name'] + ' ' + order_data['customer']['last_name'],
            total_price=float(order_data['total_price']),
            items=order_data.get('line_items', []),
            status=OrderStatus.CREATED,
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat()
        )

        self.orders[order.order_id] = order
        return order

    def update_status(self, order_id: str, new_status: OrderStatus, tracking_number: str = None, notes: str = None) -> bool:
        """
        Update order status

        Args:
            order_id: Order ID
            new_status: New status
            tracking_number: Tracking number (optional)
            notes: Notes about status change (optional)

        Returns:
            Success status
        """
        if order_id not in self.orders:
            print(f"   ❌ Order {order_id} not found")
            return False

        order = self.orders[order_id]
        current_status = order.status

        # Validate transition
        if new_status not in self.status_transitions.get(current_status, []):
            print(f"   ❌ Invalid transition: {current_status.value} -> {new_status.value}")
            return False

        # Update order
        order.status = new_status
        order.updated_at = datetime.now().isoformat()

        if tracking_number:
            order.tracking_number = tracking_number

        if notes:
            order.notes.append(notes)

        print(f"   ✅ Order {order_id} updated: {current_status.value} -> {new_status.value}")

        return True

    def get_order(self, order_id: str) -> Order:
        """
        Get order by ID

        Args:
            order_id: Order ID

        Returns:
            Order object or None
        """
        return self.orders.get(order_id)

    def get_orders_by_status(self, status: OrderStatus) -> List[Order]:
        """
        Get orders by status

        Args:
            status: Order status

        Returns:
            List of orders
        """
        return [order for order in self.orders.values() if order.status == status]

    def process_payment_confirmation(self, order_id: str) -> bool:
        """
        Process payment confirmation

        Args:
            order_id: Order ID

        Returns:
            Success status
        """
        return self.update_status(order_id, OrderStatus.PROCESSING, notes="Payment confirmed")

    def process_fulfillment(self, order_id: str, tracking_number: str) -> bool:
        """
        Process order fulfillment

        Args:
            order_id: Order ID
            tracking_number: Tracking number

        Returns:
            Success status
        """
        success = self.update_status(order_id, OrderStatus.SHIPPED, tracking_number=tracking_number, notes=f"Shipped with tracking {tracking_number}")

        if success:
            # Calculate estimated delivery
            order = self.orders[order_id]
            delivery_date = datetime.now() + timedelta(days=5)
            order.estimated_delivery = delivery_date.isoformat()

        return success

    def process_delivery(self, order_id: str) -> bool:
        """
        Process order delivery

        Args:
            order_id: Order ID

        Returns:
            Success status
        """
        return self.update_status(order_id, OrderStatus.DELIVERED, notes="Delivered successfully")

    def process_cancellation(self, order_id: str, reason: str = None) -> bool:
        """
        Process order cancellation

        Args:
            order_id: Order ID
            reason: Cancellation reason (optional)

        Returns:
            Success status
        """
        notes = f"Cancelled: {reason}" if reason else "Cancelled by customer"
        return self.update_status(order_id, OrderStatus.CANCELLED, notes=notes)

    def process_refund(self, order_id: str, amount: float = None) -> bool:
        """
        Process order refund

        Args:
            order_id: Order ID
            amount: Refund amount (optional)

        Returns:
            Success status
        """
        order = self.orders[order_id]
        notes = f"Refunded: ${amount if amount else order.total_price}"
        return self.update_status(order_id, OrderStatus.REFUNDED, notes=notes)

    def get_order_statistics(self) -> Dict:
        """
        Get order statistics

        Returns:
            Dictionary with stats
        """
        total = len(self.orders)
        by_status = {}

        for status in OrderStatus:
            by_status[status.value] = len(self.get_orders_by_status(status))

        # Calculate total revenue
        total_revenue = sum(
            order.total_price
            for order in self.orders.values()
            if order.status in [OrderStatus.SHIPPED, OrderStatus.DELIVERED]
        )

        return {
            "total_orders": total,
            "by_status": by_status,
            "total_revenue": total_revenue,
            "average_order_value": total_revenue / total if total > 0 else 0
        }


def main():
    """Demo order status updater"""
    print("=" * 70)
    print("  ORDER STATUS UPDATER DEMO")
    print("=" * 70)
    print()

    # Initialize updater
    updater = OrderStatusUpdater()

    # Sample orders
    sample_orders = [
        {
            "id": "ORDER-001",
            "customer": {
                "email": "john.doe@example.com",
                "first_name": "John",
                "last_name": "Doe"
            },
            "total_price": "99.99",
            "line_items": [{"name": "Product A", "quantity": 2}]
        },
        {
            "id": "ORDER-002",
            "customer": {
                "email": "jane.smith@example.com",
                "first_name": "Jane",
                "last_name": "Smith"
            },
            "total_price": "149.99",
            "line_items": [{"name": "Product B", "quantity": 1}]
        },
        {
            "id": "ORDER-003",
            "customer": {
                "email": "bob.johnson@example.com",
                "first_name": "Bob",
                "last_name": "Johnson"
            },
            "total_price": "79.99",
            "line_items": [{"name": "Product C", "quantity": 3}]
        }
    ]

    # Create orders
    print("📦 Creating orders...")
    for order_data in sample_orders:
        order = updater.create_order(order_data)
        print(f"   ✅ Order {order.order_id} created: {order.customer_email}")

    print()

    # Process order lifecycle
    print("\n🔄 Processing order lifecycle...")
    print("-" * 70)

    # Order 001: Full lifecycle
    print("\n1. ORDER-001 Lifecycle:")
    updater.process_payment_confirmation("ORDER-001")
    time.sleep(0.2)
    updater.process_fulfillment("ORDER-001", tracking_number="TRK-001-ABC")
    time.sleep(0.2)
    updater.process_delivery("ORDER-001")

    # Order 002: Cancellation
    print("\n2. ORDER-002 Cancellation:")
    updater.process_payment_confirmation("ORDER-002")
    time.sleep(0.2)
    updater.process_cancellation("ORDER-002", reason="Customer request")
    time.sleep(0.2)
    updater.process_refund("ORDER-002")

    # Order 003: In processing
    print("\n3. ORDER-003 Processing:")
    updater.process_payment_confirmation("ORDER-003")

    # Show statistics
    print("\n" + "=" * 70)
    print("  ORDER STATISTICS")
    print("=" * 70)

    stats = updater.get_order_statistics()

    print(f"\nTotal Orders: {stats['total_orders']}")
    print(f"Total Revenue: ${stats['total_revenue']:.2f}")
    print(f"Average Order Value: ${stats['average_order_value']:.2f}")
    print("\nBy Status:")
    for status, count in stats['by_status'].items():
        print(f"  • {status}: {count}")

    print("\n" + "=" * 70)
    print("  DEMO COMPLETE")
    print("=" * 70)
    print()
    print("In production:")
    print("• Integrate with Shopify API for real-time sync")
    print("• Connect to fulfillment provider for tracking")
    print("• Send notifications at each status change")
    print("• Store orders in database for persistence")
    print("• Implement order search and filtering")


if __name__ == "__main__":
    main()
