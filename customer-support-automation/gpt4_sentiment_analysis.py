"""
GPT-4 Sentiment Analysis for Customer Support
Analyzes customer inquiries to determine sentiment and priority
"""

import json
import time
from typing import Dict, List, Optional
from dataclasses import dataclass
import requests

# Mock implementation for demonstration
class GPT4SentimentAnalyzer:
    """Mock GPT-4 API for sentiment analysis"""

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.mock_responses = [
            {"sentiment": "negative", "score": 0.85, "reasoning": "Customer expresses frustration with delayed order"},
            {"sentiment": "negative", "score": 0.92, "reasoning": "Strong negative emotional language detected"},
            {"sentiment": "neutral", "score": 0.35, "reasoning": "Customer asking for information, no emotional content"},
            {"sentiment": "positive", "score": -0.20, "reasoning": "Customer expressing satisfaction with service"},
            {"sentiment": "neutral", "score": 0.45, "reasoning": "Inquiry about product features, neutral tone"}
        ]

    def analyze(self, text: str) -> Dict:
        """
        Analyze customer message sentiment

        Args:
            text: Customer message text

        Returns:
            Dict with sentiment analysis results
        """
        # Simulate API call
        time.sleep(0.1)

        # Mock response based on text keywords
        text_lower = text.lower()

        if any(word in text_lower for word in ['angry', 'frustrated', 'terrible', 'hate', 'disappointed']):
            return self.mock_responses[0]
        elif any(word in text_lower for word in ['refund', 'cancel', 'worst', 'never again']):
            return self.mock_responses[1]
        elif any(word in text_lower for word in ['how', 'what', 'where', 'when', 'price', 'cost']):
            return self.mock_responses[2]
        elif any(word in text_lower for word in ['thank', 'great', 'excellent', 'love', 'happy']):
            return self.mock_responses[3]
        else:
            return self.mock_responses[4]

    def analyze_batch(self, messages: List[str]) -> List[Dict]:
        """
        Analyze multiple messages in batch

        Args:
            messages: List of customer messages

        Returns:
            List of sentiment analysis results
        """
        results = []
        for message in messages:
            result = self.analyze(message)
            results.append(result)
        return results


def determine_priority(sentiment: str, score: float) -> str:
    """
    Determine ticket priority based on sentiment

    Args:
        sentiment: Sentiment category (positive/neutral/negative)
        score: Sentiment score (0-1 for negative, -1 to 0 for positive)

    Returns:
        Priority level (urgent/high/medium/low)
    """
    if sentiment == "negative":
        if score > 0.8:
            return "urgent"
        elif score > 0.5:
            return "high"
        else:
            return "medium"
    elif sentiment == "neutral":
        return "medium"
    else:  # positive
        return "low"


def main():
    """Demo sentiment analysis"""
    print("=" * 60)
    print("  GPT-4 SENTIMENT ANALYSIS DEMO")
    print("=" * 60)
    print()

    # Sample messages
    sample_messages = [
        "I'm very frustrated with my order! It's been 2 weeks and still not delivered!",
        "What is the price for your premium subscription?",
        "Thank you so much for the excellent customer service!",
        "I want a refund immediately. This is the worst experience I've ever had.",
        "Can you help me with setting up my account?"
    ]

    # Initialize analyzer
    analyzer = GPT4SentimentAnalyzer(api_key="mock-api-key")

    # Analyze each message
    for i, message in enumerate(sample_messages, 1):
        print(f"\n{i}. Message:")
        print(f"   '{message}'")
        print()

        result = analyzer.analyze(message)

        print("   Analysis Results:")
        print(f"   • Sentiment: {result['sentiment'].upper()}")
        print(f"   • Score: {result['score']:.2f}")
        print(f"   • Priority: {determine_priority(result['sentiment'], result['score']).upper()}")

        if 'reasoning' in result:
            print(f"   • Reasoning: {result['reasoning']}")

        time.sleep(0.5)

    print("\n" + "=" * 60)
    print("  DEMO COMPLETE")
    print("=" * 60)
    print()
    print("In production:")
    print("• Use real GPT-4 API: https://api.openai.com/v1/chat/completions")
    print("• Handle API errors and rate limits")
    print("• Cache results for repeated messages")
    print("• Integrate with N8N workflow")


if __name__ == "__main__":
    main()
