"""
Revenue Tracker for Data Pipelines
Aggregates revenue data from multiple sources
"""

import json
import time
from typing import Dict, List
from dataclasses import dataclass
from datetime import datetime, timedelta, date


@dataclass
class Sale:
    """Sales transaction"""
    transaction_id: str
    date: str
    customer_email: str
    amount: float
    payment_method: str
    product_category: str
    order_id: str = None


class RevenueTracker:
    """Track and aggregate revenue data"""

    def __init__(self):
        self.sales = []
        self.sources = []

    def add_sale(self, sale: Sale):
        """
        Add a sale transaction

        Args:
            sale: Sale object
        """
        self.sales.append(sale)
        print(f"   ✅ Sale added: ${sale.amount:.2f}")

    def aggregate_daily(self, date: str) -> Dict:
        """
        Aggregate revenue by day

        Args:
            date: Date to aggregate (YYYY-MM-DD)

        Returns:
            Aggregated revenue data
        """
        daily_sales = [
            sale for sale in self.sales
            if sale.date.startswith(date)
        ]

        if not daily_sales:
            return {"date": date, "total_revenue": 0, "transaction_count": 0, "average_order_value": 0}

        total_revenue = sum(sale.amount for sale in daily_sales)
        transaction_count = len(daily_sales)
        average_order_value = total_revenue / transaction_count if transaction_count > 0 else 0

        return {
            "date": date,
            "total_revenue": total_revenue,
            "transaction_count": transaction_count,
            "average_order_value": average_order_value,
            "by_category": self._aggregate_by_category(daily_sales),
            "by_payment_method": self._aggregate_by_payment_method(daily_sales)
        }

    def aggregate_weekly(self, start_date: str, end_date: str) -> Dict:
        """
        Aggregate revenue by week

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)

        Returns:
            Aggregated weekly revenue data
        """
        weekly_sales = [
            sale for sale in self.sales
            if start_date <= sale.date <= end_date
        ]

        if not weekly_sales:
            return {"period": f"{start_date} to {end_date}", "total_revenue": 0, "transaction_count": 0}

        total_revenue = sum(sale.amount for sale in weekly_sales)
        transaction_count = len(weekly_sales)
        daily_average = total_revenue / 7 if transaction_count > 0 else 0

        return {
            "period": f"{start_date} to {end_date}",
            "total_revenue": total_revenue,
            "transaction_count": transaction_count,
            "daily_average": daily_average,
            "by_category": self._aggregate_by_category(weekly_sales),
            "by_payment_method": self._aggregate_by_payment_method(weekly_sales)
        }

    def aggregate_monthly(self, month: str, year: str) -> Dict:
        """
        Aggregate revenue by month

        Args:
            month: Month (01-12)
            year: Year (YYYY)

        Returns:
            Aggregated monthly revenue data
        """
        month_prefix = f"{year}-{month}"
        monthly_sales = [
            sale for sale in self.sales
            if sale.date.startswith(month_prefix)
        ]

        if not monthly_sales:
            return {"month": f"{year}-{month}", "total_revenue": 0, "transaction_count": 0, "days_in_month": 0}

        total_revenue = sum(sale.amount for sale in monthly_sales)
        transaction_count = len(monthly_sales)
        daily_average = total_revenue / 30 if transaction_count > 0 else 0

        # Calculate days in month
        year_int, month_int = int(year), int(month)
        import calendar
        days_in_month = calendar.monthrange(year_int, month_int)[1]

        return {
            "month": f"{year}-{month}",
            "total_revenue": total_revenue,
            "transaction_count": transaction_count,
            "daily_average": daily_average,
            "days_in_month": days_in_month,
            "by_category": self._aggregate_by_category(monthly_sales),
            "by_payment_method": self._aggregate_by_payment_method(monthly_sales)
        }

    def _aggregate_by_category(self, sales: List[Sale]) -> Dict:
        """Aggregate sales by category"""
        by_category = {}
        for sale in sales:
            category = sale.product_category
            by_category[category] = by_category.get(category, {"count": 0, "revenue": 0})
            by_category[category]["count"] += 1
            by_category[category]["revenue"] += sale.amount

        return by_category

    def _aggregate_by_payment_method(self, sales: List[Sale]) -> Dict:
        """Aggregate sales by payment method"""
        by_method = {}
        for sale in sales:
            method = sale.payment_method
            by_method[method] = by_method.get(method, {"count": 0, "revenue": 0})
            by_method[method]["count"] += 1
            by_method[method]["revenue"] += sale.amount

        return by_method

    def get_total_revenue(self) -> Dict:
        """
        Get total revenue

        Returns:
            Total revenue summary
        """
        if not self.sales:
            return {"total_revenue": 0, "transaction_count": 0, "average_order_value": 0}

        total_revenue = sum(sale.amount for sale in self.sales)
        transaction_count = len(self.sales)
        average_order_value = total_revenue / transaction_count if transaction_count > 0 else 0

        return {
            "total_revenue": total_revenue,
            "transaction_count": transaction_count,
            "average_order_value": average_order_value,
            "by_category": self._aggregate_by_category(self.sales),
            "by_payment_method": self._aggregate_by_payment_method(self.sales)
        }


def main():
    """Demo revenue tracker"""
    print("=" * 70)
    print("  REVENUE TRACKER DEMO")
    print("=" * 70)
    print()

    # Initialize tracker
    tracker = RevenueTracker()

    # Sample sales data
    sample_sales = [
        {
            "transaction_id": "TXN-001",
            "date": "2024-01-28",
            "customer_email": "john.doe@example.com",
            "amount": 99.99,
            "payment_method": "credit_card",
            "product_category": "electronics",
            "order_id": "ORDER-001"
        },
        {
            "transaction_id": "TXN-002",
            "date": "2024-01-28",
            "customer_email": "jane.smith@example.com",
            "amount": 149.99,
            "payment_method": "paypal",
            "product_category": "clothing",
            "order_id": "ORDER-002"
        },
        {
            "transaction_id": "TXN-003",
            "date": "2024-01-27",
            "customer_email": "bob.johnson@example.com",
            "amount": 79.99,
            "payment_method": "credit_card",
            "product_category": "home",
            "order_id": "ORDER-003"
        },
        {
            "transaction_id": "TXN-004",
            "date": "2024-01-27",
            "customer_email": "alice.brown@example.com",
            "amount": 199.99,
            "payment_method": "bank_transfer",
            "product_category": "electronics",
            "order_id": "ORDER-004"
        }
    ]

    # Add sales to tracker
    print("📊 Adding sales transactions...")
    for sale_data in sample_sales:
        sale = Sale(**sale_data)
        tracker.add_sale(sale)

    print(f"\nTotal sales: {len(sample_sales)}")
    time.sleep(0.5)

    # Aggregate daily
    print("\n📅 DAILY REVENUE - 2024-01-28")
    print("-" * 70)
    daily_report = tracker.aggregate_daily("2024-01-28")
    print(f"Total Revenue: ${daily_report['total_revenue']:.2f}")
    print(f"Transactions: {daily_report['transaction_count']}")
    print(f"Average Order Value: ${daily_report['average_order_value']:.2f}")
    print("\nBy Category:")
    for category, data in daily_report['by_category'].items():
        print(f"  • {category}: {data['count']} sales, ${data['revenue']:.2f}")

    time.sleep(0.5)

    # Aggregate monthly
    print("\n📊 MONTHLY REVENUE - January 2024")
    print("-" * 70)
    monthly_report = tracker.aggregate_monthly("01", "2024")
    print(f"Total Revenue: ${monthly_report['total_revenue']:.2f}")
    print(f"Transactions: {monthly_report['transaction_count']}")
    print(f"Daily Average: ${monthly_report['daily_average']:.2f}")
    print(f"Days in Month: {monthly_report['days_in_month']}")
    print("\nBy Category:")
    for category, data in monthly_report['by_category'].items():
        print(f"  • {category}: {data['count']} sales, ${data['revenue']:.2f}")

    time.sleep(0.5)

    # Total revenue
    print("\n" + "=" * 70)
    print("  TOTAL REVENUE SUMMARY")
    print("=" * 70)

    total_report = tracker.get_total_revenue()

    print(f"\nTotal Revenue: ${total_report['total_revenue']:.2f}")
    print(f"Total Transactions: {total_report['transaction_count']}")
    print(f"Average Order Value: ${total_report['average_order_value']:.2f}")
    print("\nBy Payment Method:")
    for method, data in total_report['by_payment_method'].items():
        print(f"  • {method}: {data['count']} transactions, ${data['revenue']:.2f}")

    print("\n" + "=" * 70)
    print("  DEMO COMPLETE")
    print("=" * 70)
    print()
    print("In production:")
    print("• Connect to real Shopify, Stripe, CRM APIs")
    print("• Store data in PostgreSQL database")
    print("• Schedule automated aggregation with Celery")
    print("• Sync to dashboard in real-time")
    print("• Generate email reports automatically")


if __name__ == "__main__":
    main()
