"""
Ticket Handler for Customer Support Automation
Routes tickets based on priority and manages escalation
"""

import json
import time
from typing import Dict, List
from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class Ticket:
    """Customer support ticket"""
    id: str
    customer_name: str
    customer_email: str
    message: str
    sentiment: str
    sentiment_score: float
    priority: str
    category: str
    status: str = "new"
    assigned_to: str = None
    created_at: str = None
    escalation_triggered: bool = False


class TicketHandler:
    """Handle ticket routing and escalation"""

    def __init__(self, escalation_threshold_urgent: float = 0.8):
        self.escalation_threshold_urgent = escalation_threshold_urgent
        self.escalation_threshold_high = 0.6
        self.tickets = []
        self.agent_availability = {
            "urgent": ["senior_agent_1", "senior_agent_2"],
            "high": ["agent_1", "agent_2", "agent_3"],
            "medium": ["agent_4", "agent_5", "agent_6"],
            "low": ["agent_7", "agent_8", "agent_9"]
        }

    def create_ticket(
        self,
        customer_name: str,
        customer_email: str,
        message: str,
        sentiment: str,
        sentiment_score: float,
        priority: str,
        category: str
    ) -> Ticket:
        """
        Create a new ticket

        Args:
            customer_name: Customer's name
            customer_email: Customer's email
            message: Customer's message
            sentiment: Sentiment analysis result
            sentiment_score: Sentiment score
            priority: Ticket priority
            category: Ticket category

        Returns:
            Ticket object
        """
        ticket = Ticket(
            id=f"TICKET-{int(time.time() * 1000)}",
            customer_name=customer_name,
            customer_email=customer_email,
            message=message,
            sentiment=sentiment,
            sentiment_score=sentiment_score,
            priority=priority,
            category=category,
            status="new",
            created_at=datetime.now().isoformat()
        )

        self.tickets.append(ticket)
        return ticket

    def route_ticket(self, ticket: Ticket) -> bool:
        """
        Route ticket to appropriate agent

        Args:
            ticket: Ticket to route

        Returns:
            Success status
        """
        # Get available agents for priority level
        available_agents = self.agent_availability.get(ticket.priority, [])

        if not available_agents:
            print(f"   ⚠️  No agents available for {ticket.priority} priority")
            return False

        # Assign ticket (round-robin for demo)
        agent_index = len(self.tickets) % len(available_agents)
        assigned_agent = available_agents[agent_index]

        ticket.assigned_to = assigned_agent
        ticket.status = "assigned"

        return True

    def check_escalation(self, ticket: Ticket) -> bool:
        """
        Check if ticket needs escalation

        Args:
            ticket: Ticket to check

        Returns:
            True if escalation needed
        """
        # Escalate if sentiment is very negative
        if ticket.sentiment == "negative" and ticket.sentiment_score > self.escalation_threshold_urgent:
            return True

        # Escalate if urgent priority and not assigned within 1 hour
        if ticket.priority == "urgent" and ticket.status == "new":
            created_time = datetime.fromisoformat(ticket.created_at)
            if datetime.now() - created_time > timedelta(hours=1):
                return True

        return False

    def escalate_ticket(self, ticket: Ticket) -> bool:
        """
        Escalate ticket to senior agent

        Args:
            ticket: Ticket to escalate

        Returns:
            Success status
        """
        senior_agents = self.agent_availability["urgent"]

        if not senior_agents:
            print(f"   ⚠️  No senior agents available")
            return False

        # Assign to senior agent
        assigned_agent = senior_agents[0]
        ticket.assigned_to = assigned_agent
        ticket.escalation_triggered = True
        ticket.status = "escalated"

        print(f"   🔔 TICKET ESCALATED to {assigned_agent}")
        return True

    def process_ticket(self, ticket: Ticket) -> Dict:
        """
        Process a single ticket end-to-end

        Args:
            ticket: Ticket to process

        Returns:
            Processing result
        """
        result = {
            "ticket_id": ticket.id,
            "routed": False,
            "escalated": False,
            "agent": None
        }

        # Route ticket
        routed = self.route_ticket(ticket)
        result["routed"] = routed

        if routed:
            result["agent"] = ticket.assigned_to

        # Check escalation
        needs_escalation = self.check_escalation(ticket)

        if needs_escalation:
            escalated = self.escalate_ticket(ticket)
            result["escalated"] = escalated
            result["agent"] = ticket.assigned_to

        return result

    def get_tickets_by_status(self, status: str) -> List[Ticket]:
        """
        Get tickets by status

        Args:
            status: Ticket status (new, assigned, escalated, closed)

        Returns:
            List of tickets
        """
        return [t for t in self.tickets if t.status == status]

    def get_ticket_stats(self) -> Dict:
        """
        Get ticket statistics

        Returns:
            Dictionary with stats
        """
        total = len(self.tickets)
        by_status = {}
        by_priority = {}

        for ticket in self.tickets:
            # Count by status
            by_status[ticket.status] = by_status.get(ticket.status, 0) + 1

            # Count by priority
            by_priority[ticket.priority] = by_priority.get(ticket.priority, 0) + 1

        return {
            "total_tickets": total,
            "by_status": by_status,
            "by_priority": by_priority
        }


def main():
    """Demo ticket handling"""
    print("=" * 60)
    print("  TICKET HANDLER DEMO")
    print("=" * 60)
    print()

    # Initialize handler
    handler = TicketHandler()

    # Sample tickets
    sample_data = [
        {
            "customer_name": "John Doe",
            "customer_email": "john.doe@example.com",
            "message": "I'm furious! My order is still not delivered after 2 weeks!",
            "sentiment": "negative",
            "sentiment_score": 0.92,
            "priority": "urgent",
            "category": "logistics"
        },
        {
            "customer_name": "Jane Smith",
            "customer_email": "jane.smith@example.com",
            "message": "What are your subscription options?",
            "sentiment": "neutral",
            "sentiment_score": 0.35,
            "priority": "medium",
            "category": "sales"
        },
        {
            "customer_name": "Bob Johnson",
            "customer_email": "bob.johnson@example.com",
            "message": "Thank you for the great service!",
            "sentiment": "positive",
            "sentiment_score": -0.20,
            "priority": "low",
            "category": "feedback"
        }
    ]

    # Create and process tickets
    for i, data in enumerate(sample_data, 1):
        print(f"\n{i}. Processing Ticket:")
        print(f"   Customer: {data['customer_name']} ({data['customer_email']})")
        print(f"   Message: '{data['message']}'")
        print(f"   Sentiment: {data['sentiment']} (score: {data['sentiment_score']})")
        print(f"   Priority: {data['priority']}")
        print()

        # Create ticket
        ticket = handler.create_ticket(**data)

        # Process ticket
        result = handler.process_ticket(ticket)

        print("   Result:")
        print(f"   • Routed: {'Yes' if result['routed'] else 'No'}")
        print(f"   • Escalated: {'Yes' if result['escalated'] else 'No'}")
        if result['agent']:
            print(f"   • Assigned To: {result['agent']}")
        print(f"   • Status: {ticket.status}")

        time.sleep(0.5)

    # Show statistics
    print("\n" + "=" * 60)
    print("  TICKET STATISTICS")
    print("=" * 60)

    stats = handler.get_ticket_stats()

    print(f"\nTotal Tickets: {stats['total_tickets']}")
    print("\nBy Status:")
    for status, count in stats['by_status'].items():
        print(f"  • {status}: {count}")

    print("\nBy Priority:")
    for priority, count in stats['by_priority'].items():
        print(f"  • {priority}: {count}")

    print("\n" + "=" * 60)
    print("  DEMO COMPLETE")
    print("=" * 60)
    print()
    print("In production:")
    print("• Integrate with CRM for ticket tracking")
    print("• Send notifications to agents via Slack/Email")
    print("• Implement escalation timeouts and SLAs")
    print("• Track agent performance and metrics")


if __name__ == "__main__":
    main()
