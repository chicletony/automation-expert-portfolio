"""
Auto-Reply Workflow for Customer Support
Generates context-aware responses based on sentiment and customer intent
"""

import json
import time
from typing import Dict, List
from dataclasses import dataclass


@dataclass
class AutoReply:
    """Auto-reply response"""
    message: str
    category: str
    tone: str
    estimated_resolution: str
    requires_human: bool = False


class AutoReplyGenerator:
    """Generate context-aware auto-replies"""

    def __init__(self, templates_file: str = "mock_data/response_templates.json"):
        self.templates = self._load_templates(templates_file)

    def _load_templates(self, file_path: str) -> Dict:
        """Load response templates"""
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return self._get_default_templates()

    def _get_default_templates(self) -> Dict:
        """Default response templates"""
        return {
            "refund_request": {
                "message": "I understand your request for a refund. I've reviewed your order and initiated the refund process. You should receive confirmation within 24-48 hours. Is there anything else I can help with?",
                "category": "billing",
                "tone": "empathetic",
                "estimated_resolution": "24-48 hours",
                "requires_human": True
            },
            "shipping_delay": {
                "message": "I sincerely apologize for the delay in shipping your order. I've checked with our logistics team and your order is scheduled for delivery by [DATE]. I've also added a 10% discount to your account as a goodwill gesture.",
                "category": "logistics",
                "tone": "apologetic",
                "estimated_resolution": "3-5 business days",
                "requires_human": False
            },
            "product_inquiry": {
                "message": "Thank you for your interest! Our premium subscription is $29.99/month and includes unlimited access to all features, priority support, and exclusive content. Would you like me to help you sign up?",
                "category": "sales",
                "tone": "helpful",
                "estimated_resolution": "immediate",
                "requires_human": False
            },
            "technical_issue": {
                "message": "I'm sorry you're experiencing technical difficulties. Based on your description, this appears to be a common issue. Try clearing your browser cache and cookies, then restarting your browser. If the issue persists, please contact our technical team at tech-support@example.com",
                "category": "technical",
                "tone": "helpful",
                "estimated_resolution": "5-10 minutes",
                "requires_human": False
            },
            "general_inquiry": {
                "message": "Thank you for contacting us! I'd be happy to help. Could you please provide more details about your inquiry? This will help me assist you better.",
                "category": "general",
                "tone": "professional",
                "estimated_resolution": "immediate",
                "requires_human": False
            },
            "compliment": {
                "message": "Thank you so much for your kind words! We truly appreciate your feedback and are delighted to hear you had a great experience. If there's anything else we can do for you, please don't hesitate to reach out!",
                "category": "feedback",
                "tone": "grateful",
                "estimated_resolution": "immediate",
                "requires_human": False
            }
        }

    def generate_reply(
        self,
        message: str,
        sentiment: str,
        priority: str,
        customer_info: Dict = None
    ) -> AutoReply:
        """
        Generate context-aware auto-reply

        Args:
            message: Customer message
            sentiment: Sentiment analysis result
            priority: Ticket priority level
            customer_info: Additional customer context

        Returns:
            AutoReply object
        """
        message_lower = message.lower()

        # Determine intent based on keywords
        if any(word in message_lower for word in ['refund', 'money back', 'cancel']):
            template = self.templates['refund_request']
        elif any(word in message_lower for word in ['delay', 'late', 'shipping', 'delivery']):
            template = self.templates['shipping_delay']
        elif any(word in message_lower for word in ['price', 'cost', 'subscription', 'plan']):
            template = self.templates['product_inquiry']
        elif any(word in message_lower for word in ['error', 'bug', 'issue', 'problem', 'broken']):
            template = self.templates['technical_issue']
        elif any(word in message_lower for word in ['thank', 'great', 'excellent', 'love', 'happy']):
            template = self.templates['compliment']
        else:
            template = self.templates['general_inquiry']

        # Adjust tone based on sentiment
        if sentiment == 'negative':
            template['tone'] = 'empathetic'
        elif sentiment == 'positive':
            template['tone'] = 'enthusiastic'

        # Create AutoReply object
        return AutoReply(
            message=template['message'],
            category=template['category'],
            tone=template['tone'],
            estimated_resolution=template['estimated_resolution'],
            requires_human=template['requires_human']
        )

    def generate_batch_replies(
        self,
        messages: List[Dict],
        sentiments: List[Dict],
        priorities: List[str]
    ) -> List[AutoReply]:
        """
        Generate replies for multiple messages

        Args:
            messages: List of customer messages
            sentiments: List of sentiment analysis results
            priorities: List of priority levels

        Returns:
            List of AutoReply objects
        """
        replies = []
        for i in range(len(messages)):
            reply = self.generate_reply(
                message=messages[i]['text'],
                sentiment=sentiments[i]['sentiment'],
                priority=priorities[i],
                customer_info=messages[i].get('customer_info', {})
            )
            replies.append(reply)
        return replies


def main():
    """Demo auto-reply generation"""
    print("=" * 60)
    print("  AUTO-REPLY WORKFLOW DEMO")
    print("=" * 60)
    print()

    # Sample tickets
    sample_tickets = [
        {
            "text": "I want a refund immediately! This is ridiculous!",
            "sentiment": "negative",
            "priority": "urgent"
        },
        {
            "text": "How much does the premium plan cost?",
            "sentiment": "neutral",
            "priority": "medium"
        },
        {
            "text": "Thank you for the excellent support!",
            "sentiment": "positive",
            "priority": "low"
        }
    ]

    # Initialize generator
    generator = AutoReplyGenerator()

    # Generate replies
    for i, ticket in enumerate(sample_tickets, 1):
        print(f"\n{i}. Ticket:")
        print(f"   Message: '{ticket['text']}'")
        print(f"   Sentiment: {ticket['sentiment']}")
        print(f"   Priority: {ticket['priority']}")
        print()

        reply = generator.generate_reply(
            message=ticket['text'],
            sentiment=ticket['sentiment'],
            priority=ticket['priority']
        )

        print("   Auto-Reply:")
        print(f"   '{reply.message}'")
        print()
        print("   Metadata:")
        print(f"   • Category: {reply.category}")
        print(f"   • Tone: {reply.tone}")
        print(f"   • Resolution: {reply.estimated_resolution}")
        print(f"   • Requires Human: {'Yes' if reply.requires_human else 'No'}")

        time.sleep(0.5)

    print("\n" + "=" * 60)
    print("  DEMO COMPLETE")
    print("=" * 60)
    print()
    print("In production:")
    print("• Use real customer data from CRM")
    print("• Personalize with customer name/order details")
    print("• Integrate with GPT-4 for more natural responses")
    print("• Route tickets requiring human intervention to agents")


if __name__ == "__main__":
    main()
