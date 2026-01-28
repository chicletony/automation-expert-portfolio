"""
Dashboard Integration for Data Pipelines
Syncs data to dashboard and BI tools
"""

import json
import time
from typing import Dict, List
from dataclasses import dataclass


@dataclass
class DashboardMetric:
    """Dashboard metric"""
    metric_name: str
    value: float
    timestamp: str
    category: str
    unit: str


class DashboardIntegrator:
    """Integrate data with dashboard services"""

    def __init__(self, dashboard_api_url: str, api_key: str):
        self.dashboard_api_url = dashboard_api_url
        self.api_key = api_key
        self.metrics = []

    def add_metric(self, metric_name: str, value: float, category: str, unit: str = ""):
        """
        Add a metric to sync

        Args:
            metric_name: Name of the metric
            value: Metric value
            category: Category (revenue, expenses, kpis)
            unit: Unit ($, %, count, etc.)
        """
        metric = DashboardMetric(
            metric_name=metric_name,
            value=value,
            timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
            category=category,
            unit=unit
        )
        self.metrics.append(metric)
        print(f"   ✅ Metric added: {metric_name} = {value} {unit}")

    def sync_metrics(self) -> bool:
        """
        Sync all metrics to dashboard

        Returns:
            Success status
        """
        print("\n📤 Syncing metrics to dashboard...")
        print(f"   API: {self.dashboard_api_url}")
        print(f"   Metrics: {len(self.metrics)}")

        # In production, send to real API
        # response = requests.post(
        #     f"{self.dashboard_api_url}/metrics",
        #     json={"metrics": self.metrics, "api_key": self.api_key}
        # )
        # return response.status_code == 200

        # Mock response
        time.sleep(0.3)
        success = True
        print(f"   {'✅' if success else '❌'} Sync {'successful' if success else 'failed'}")

        return success

    def get_metrics_by_category(self, category: str) -> List[DashboardMetric]:
        """
        Get metrics by category

        Args:
            category: Category (revenue, expenses, kpis)

        Returns:
            List of metrics
        """
        return [metric for metric in self.metrics if metric.category == category]

    def create_dashboard_widget(self, widget_type: str, metrics: List[str]) -> Dict:
        """
        Create dashboard widget configuration

        Args:
            widget_type: Type of widget (chart, kpi-card, table)
            metrics: List of metric names to include

        Returns:
            Widget configuration
        """
        widget = {
            "widget_type": widget_type,
            "title": f"{widget_type.title()} Dashboard Widget",
            "metrics": metrics,
            "refresh_interval": "5m",
            "created_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        return widget

    def generate_dashboard_report(self) -> Dict:
        """
        Generate comprehensive dashboard report

        Returns:
            Dashboard report
        """
        # Categorize metrics
        by_category = {}
        for metric in self.metrics:
            category = metric.category
            if category not in by_category:
                by_category[category] = []
            by_category[category].append(metric)

        # Calculate totals
        total_revenue = sum(
            metric.value for metric in by_category.get('revenue', [])
        )
        total_expenses = sum(
            metric.value for metric in by_category.get('expenses', [])
        )

        report = {
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "total_metrics": len(self.metrics),
            "by_category": {k: len(v) for k, v in by_category.items()},
            "revenue_metrics": {
                "total": total_revenue,
                "metrics": len(by_category.get('revenue', []))
            },
            "expense_metrics": {
                "total": total_expenses,
                "metrics": len(by_category.get('expenses', []))
            },
            "kpi_metrics": {
                "metrics": len(by_category.get('kpis', []))
            },
            "net_profit": total_revenue - total_expenses
        }

        return report


def main():
    """Demo dashboard integration"""
    print("=" * 70)
    print("  DASHBOARD INTEGRATION DEMO")
    print("=" * 70)
    print()

    # Initialize integrator
    integrator = DashboardIntegrator(
        dashboard_api_url="https://api.dashboard-service.com/v1",
        api_key="your-dashboard-api-key"
    )

    # Add sample metrics
    print("📊 Adding sample metrics...")
    print("-" * 70)

    # Revenue metrics
    integrator.add_metric("monthly_revenue", 50000.00, "revenue", "$")
    integrator.add_metric("daily_revenue", 2500.00, "revenue", "$")
    integrator.add_metric("ytd_revenue", 150000.00, "revenue", "$")

    # Expense metrics
    integrator.add_metric("monthly_expenses", 30000.00, "expenses", "$")
    integrator.add_metric("salaries", 12000.00, "expenses", "$")
    integrator.add_metric("marketing", 5000.00, "expenses", "$")

    # KPI metrics
    integrator.add_metric("ebit_margin", 40.0, "kpis", "%")
    integrator.add_metric("gross_margin", 35.0, "kpis", "%")
    integrator.add_metric("customer_acquisition_cost", 50.00, "kpis", "$")
    integrator.add_metric("lifetime_value", 200.00, "kpis", "$")
    integrator.add_metric("conversion_rate", 3.5, "kpis", "%")

    time.sleep(0.5)

    # Create widgets
    print("\n📈 Creating dashboard widgets...")
    print("-" * 70)

    revenue_widget = integrator.create_dashboard_widget(
        widget_type="chart",
        metrics=["monthly_revenue", "daily_revenue", "ytd_revenue"]
    )

    kpi_widget = integrator.create_dashboard_widget(
        widget_type="kpi-card",
        metrics=["ebit_margin", "gross_margin", "customer_acquisition_cost", "lifetime_value", "conversion_rate"]
    )

    print(f"   ✅ Revenue widget created: {revenue_widget['title']}")
    print(f"   ✅ KPI widget created: {kpi_widget['title']}")

    # Sync metrics
    success = integrator.sync_metrics()

    # Generate report
    print("\n" + "=" * 70)
    print("  DASHBOARD REPORT")
    print("=" * 70)

    report = integrator.generate_dashboard_report()

    print(f"\nGenerated At: {report['generated_at']}")
    print(f"Total Metrics: {report['total_metrics']}")

    print("\nBy Category:")
    for category, count in report['by_category'].items():
        print(f"  • {category.capitalize()}: {count}")

    print("\nRevenue Metrics:")
    print(f"  • Total Revenue: ${report['revenue_metrics']['total']:,.2f}")
    print(f"  • Revenue Metrics: {report['revenue_metrics']['metrics']}")

    print("\nExpense Metrics:")
    print(f"  • Total Expenses: ${report['expense_metrics']['total']:,.2f}")
    print(f"  • Expense Metrics: {report['expense_metrics']['metrics']}")

    print("\nKPI Metrics:")
    print(f"  • KPI Metrics: {report['kpi_metrics']['metrics']}")

    print(f"\nNet Profit: ${report['net_profit']:,.2f}")

    print("\n" + "=" * 70)
    print("  DEMO COMPLETE")
    print("=" * 70)
    print()
    print("✅ Dashboard integration demonstrated!")
    print()
    print("Production Implementation:")
    print("• Connect to real dashboard API (Looker, Metabase)")
    print("• Implement OAuth2 authentication")
    print("• Create dynamic widgets based on user needs")
    print("• Set up real-time data streaming")
    print("• Configure automated refresh intervals")
    print("• Add alert thresholds and notifications")
    print()
    print("🚀 Ready to power business intelligence dashboards!")


if __name__ == "__main__":
    main()
