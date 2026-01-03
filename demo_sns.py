#!/usr/bin/env python3
"""
Browser Operator - SNS Demo (Reddit)

This script demonstrates browsing a social media site (Reddit) 
to show anti-detection capabilities.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from src.agent import create_agent


def demo_reddit_browsing():
    """Demo: Browsing Reddit."""
    print("=" * 60)
    print("📱 Demo: SNS Browsing (Reddit)")
    print("=" * 60)
    print("Target: https://www.reddit.com/r/technology/")
    print("Goal: Find an interesting post and click it")
    print("-" * 60)
    
    agent = create_agent(
        stealth=True,      # Enable stealth mode
        human_like=True    # Enable human-like movement
    )
    
    # Task: Browse technology subreddit, find a post, and click it
    task = """
    1. Go to https://www.reddit.com/r/technology/
    2. Scroll down a bit to see the posts.
    3. Find a post that looks interesting (has a lot of upvotes or comments).
    4. Click on the title of that post to open the comments.
    5. Tell me the title of the post you clicked.
    """
    
    result = agent.run(
        task,
        start_url="https://www.reddit.com/r/technology/"
    )
    
    print("\n📌 Result:", result)
    return result


if __name__ == "__main__":
    # Check API key
    if not os.environ.get("GOOGLE_API_KEY"):
        print("❌ Error: GOOGLE_API_KEY is not set")
        print("Set it with: export GOOGLE_API_KEY='your-key'")
        sys.exit(1)
        
    demo_reddit_browsing()
