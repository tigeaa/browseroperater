#!/usr/bin/env python3
"""
Browser Operator - Demo Script

This script demonstrates the capabilities of the browser automation tool.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from src.agent import create_agent


def demo_google_search():
    """Demo: Google search."""
    print("=" * 60)
    print("📝 Demo: Google Search")
    print("=" * 60)
    
    agent = create_agent()
    result = agent.run(
        "Google検索で「Playwright Python tutorial」を検索して、最初の3つの結果のタイトルを教えて",
        start_url="https://www.google.com"
    )
    
    print("\n📌 Result:", result)
    return result


def demo_bot_detection_test():
    """Demo: Bot detection test site."""
    print("=" * 60)
    print("🔍 Demo: Bot Detection Test")
    print("=" * 60)
    
    agent = create_agent()
    result = agent.run(
        "このページの内容を確認して、Botとして検出されているかどうか教えて。特にWebDriver Detectedの項目を確認して。",
        start_url="https://bot.sannysoft.com"
    )
    
    print("\n📌 Result:", result)
    return result


def demo_wikipedia():
    """Demo: Wikipedia browsing."""
    print("=" * 60)
    print("📚 Demo: Wikipedia Browsing")
    print("=" * 60)
    
    agent = create_agent()
    result = agent.run(
        "Wikipediaで「人工知能」について調べて、概要を3文で要約して",
        start_url="https://ja.wikipedia.org"
    )
    
    print("\n📌 Result:", result)
    return result


def main():
    """Run demos."""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                  Browser Operator Demo                       ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    # Check API key
    if not os.environ.get("GOOGLE_API_KEY"):
        print("❌ Error: GOOGLE_API_KEY is not set")
        print("Set it with: export GOOGLE_API_KEY='your-key'")
        sys.exit(1)
    
    print("Available demos:")
    print("  1. Google Search")
    print("  2. Bot Detection Test (sannysoft.com)")
    print("  3. Wikipedia Browsing")
    print("  4. Run all demos")
    print("  0. Exit")
    print()
    
    try:
        choice = input("Select demo (1-4, or 0 to exit): ").strip()
        
        if choice == "1":
            demo_google_search()
        elif choice == "2":
            demo_bot_detection_test()
        elif choice == "3":
            demo_wikipedia()
        elif choice == "4":
            demo_google_search()
            print("\n" + "=" * 60 + "\n")
            demo_bot_detection_test()
            print("\n" + "=" * 60 + "\n")
            demo_wikipedia()
        elif choice == "0":
            print("👋 Goodbye!")
        else:
            print("Invalid choice")
            
    except KeyboardInterrupt:
        print("\n👋 Interrupted. Goodbye!")


if __name__ == "__main__":
    main()
