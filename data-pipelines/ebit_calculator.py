"""
EBIT Calculator for Data Pipelines
Calculates Earnings Before Interest and Taxes
"""

import json
import time
from typing import Dict, List
from dataclasses import dataclass


@dataclass
class Expense:
    """Business expense"""
    expense_id: str
    date: str
    category: str
    description: str
    amount: float
    type: str  # fixed, variable, one_time


class EBITCalculator:
    """Calculate EBIT metrics"""

    def __init__(self):
        self.revenue = 0
        self.expenses = []

    def set_revenue(self, revenue: float):
        """
        Set total revenue

        Args:
            revenue: Total revenue
        """
        self.revenue = revenue
        print(f"   ✅ Revenue set: ${revenue:.2f}")

    def add_expense(self, expense: Expense):
        """
        Add an expense

        Args:
            expense: Expense object
        """
        self.expenses.append(expense)
        print(f"   ✅ Expense added: ${expense.amount:.2f} ({expense.category})")

    def calculate_ebit(self) -> Dict:
        """
        Calculate EBIT and related metrics

        Returns:
            EBIT calculation results
        """
        # Total expenses
        total_expenses = sum(expense.amount for expense in self.expenses)

        # Categorize expenses
        expense_breakdown = self._categorize_expenses()

        # Calculate EBIT
        ebit = self.revenue - total_expenses

        # Calculate EBIT margin
        ebit_margin = (ebit / self.revenue * 100) if self.revenue > 0 else 0

        # Calculate gross profit
        cogs = expense_breakdown.get('cogs', 0)  # Cost of Goods Sold
        gross_profit = self.revenue - cogs
        gross_margin = (gross_profit / self.revenue * 100) if self.revenue > 0 else 0

        # Calculate operating expenses
        operating_expenses = sum(
            expense_breakdown.get(cat, 0)
            for cat in ['salaries', 'marketing', 'software', 'office']
        )

        return {
            "revenue": self.revenue,
            "total_expenses": total_expenses,
            "ebit": ebit,
            "ebit_margin": ebit_margin,
            "gross_profit": gross_profit,
            "gross_margin": gross_margin,
            "operating_expenses": operating_expenses,
            "expense_breakdown": expense_breakdown,
            "expense_count": len(self.expenses)
        }

    def _categorize_expenses(self) -> Dict:
        """Categorize expenses"""
        categories = {}
        for expense in self.expenses:
            category = expense.category
            categories[category] = categories.get(category, 0) + expense.amount

        return categories

    def get_profitability_analysis(self) -> Dict:
        """
        Get profitability analysis

        Returns:
            Profitability insights
        """
        ebit_data = self.calculate_ebit()

        # Determine profitability status
        if ebit_data['ebit'] > 0:
            if ebit_data['ebit_margin'] > 20:
                status = "Highly Profitable"
            elif ebit_data['ebit_margin'] > 10:
                status = "Profitable"
            else:
                status = "Marginally Profitable"
        else:
            status = "Not Profitable"

        # Expense analysis
        total_expenses = ebit_data['total_expenses']
        if total_expenses > 0:
            largest_expense_category = max(
                ebit_data['expense_breakdown'].items(),
                key=lambda x: x[1]
            )[0]
        else:
            largest_expense_category = ("N/A", 0)

        return {
            "profitability_status": status,
            "ebit": ebit_data['ebit'],
            "ebit_margin": ebit_data['ebit_margin'],
            "revenue": ebit_data['revenue'],
            "total_expenses": total_expenses,
            "largest_expense_category": largest_expense_category[0],
            "largest_expense_amount": largest_expense_category[1],
            "recommendations": self._generate_recommendations(ebit_data)
        }

    def _generate_recommendations(self, ebit_data: Dict) -> List[str]:
        """Generate recommendations based on EBIT data"""
        recommendations = []

        if ebit_data['ebit_margin'] < 10:
            recommendations.append("💡 Consider reducing operating expenses to improve EBIT margin")

        largest_category = max(ebit_data['expense_breakdown'].items(), key=lambda x: x[1])[0]
        if ebit_data['expense_breakdown'][largest_category] > ebit_data['revenue'] * 0.3:
            recommendations.append(f"💡 {largest_category.capitalize()} expenses are 30%+ of revenue - review optimization")

        if ebit_data['operating_expenses'] > ebit_data['ebit'] * 0.8:
            recommendations.append("💡 Operating expenses are high - consider automation to reduce costs")

        if ebit_data['ebit'] > 0 and ebit_data['ebit_margin'] > 20:
            recommendations.append("🎯 Excellent profitability - consider reinvesting in growth initiatives")

        if not recommendations:
            recommendations.append("✅ Current financial performance is healthy")

        return recommendations


def main():
    """Demo EBIT calculator"""
    print("=" * 70)
    print("  EBIT CALCULATOR DEMO")
    print("=" * 70)
    print()

    # Initialize calculator
    calculator = EBITCalculator()

    # Set revenue
    print("💰 Setting revenue...")
    calculator.set_revenue(50000.00)  # $50,000 monthly revenue

    time.sleep(0.5)

    # Add expenses
    print("\n📊 Adding expenses...")
    sample_expenses = [
        {
            "expense_id": "EXP-001",
            "date": "2024-01-28",
            "category": "cogs",
            "description": "Cost of goods sold",
            "amount": 15000.00,
            "type": "variable"
        },
        {
            "expense_id": "EXP-002",
            "date": "2024-01-28",
            "category": "salaries",
            "description": "Employee salaries",
            "amount": 12000.00,
            "type": "fixed"
        },
        {
            "expense_id": "EXP-003",
            "date": "2024-01-28",
            "category": "marketing",
            "description": "Marketing and advertising",
            "amount": 5000.00,
            "type": "variable"
        },
        {
            "expense_id": "EXP-004",
            "date": "2024-01-28",
            "category": "software",
            "description": "Software subscriptions",
            "amount": 1500.00,
            "type": "fixed"
        },
        {
            "expense_id": "EXP-005",
            "date": "2024-01-28",
            "category": "office",
            "description": "Office expenses",
            "amount": 2000.00,
            "type": "fixed"
        }
    ]

    for expense_data in sample_expenses:
        expense = Expense(**expense_data)
        calculator.add_expense(expense)

    print(f"\nTotal expenses: {len(sample_expenses)}")
    time.sleep(0.5)

    # Calculate EBIT
    print("\n📈 CALCULATING EBIT METRICS")
    print("-" * 70)

    ebit_data = calculator.calculate_ebit()

    print(f"Revenue: ${ebit_data['revenue']:,.2f}")
    print(f"Total Expenses: ${ebit_data['total_expenses']:,.2f}")
    print(f"EBIT: ${ebit_data['ebit']:,.2f}")
    print(f"EBIT Margin: {ebit_data['ebit_margin']:.1f}%")
    print(f"Gross Profit: ${ebit_data['gross_profit']:,.2f}")
    print(f"Gross Margin: {ebit_data['gross_margin']:.1f}%")
    print(f"Operating Expenses: ${ebit_data['operating_expenses']:,.2f}")
    print(f"Expense Count: {ebit_data['expense_count']}")

    print("\nExpense Breakdown:")
    for category, amount in ebit_data['expense_breakdown'].items():
        print(f"  • {category.capitalize()}: ${amount:,.2f}")

    time.sleep(0.5)

    # Profitability analysis
    print("\n" + "=" * 70)
    print("  PROFITABILITY ANALYSIS")
    print("=" * 70)

    analysis = calculator.get_profitability_analysis()

    print(f"\nStatus: {analysis['profitability_status']}")
    print(f"EBIT: ${analysis['ebit']:,.2f}")
    print(f"EBIT Margin: {analysis['ebit_margin']:.1f}%")

    print("\nLargest Expense:")
    print(f"  • Category: {analysis['largest_expense_category'].capitalize()}")
    print(f"  • Amount: ${analysis['largest_expense_amount']:,.2f}")

    print("\nRecommendations:")
    for rec in analysis['recommendations']:
        print(f"  {rec}")

    print("\n" + "=" * 70)
    print("  DEMO COMPLETE")
    print("=" * 70)
    print()
    print("In production:")
    print("• Connect to real accounting software (QuickBooks, Xero)")
    print("• Sync expense data automatically from bank feeds")
    print("• Schedule daily/weekly/monthly EBIT calculations")
    print("• Send automated reports to stakeholders")
    print("• Integrate with dashboard for real-time tracking")


if __name__ == "__main__":
    main()
