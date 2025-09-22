#!/usr/bin/env python3
"""
Example usage of the Autonomous Market Research Agent

This script demonstrates how to use the market research agent
programmatically for various analysis tasks.
"""

import asyncio
import os
from datetime import datetime

from market_research_agent import MarketResearchAgent
from config import Config

async def example_full_analysis():
    """Example: Full market research analysis"""
    print("🚀 Starting Full Market Research Analysis Example")
    print("=" * 60)
    
    # Initialize the agent
    agent = MarketResearchAgent()
    
    # Check system status
    status = agent.get_system_status()
    print(f"System Status: {status['status']}")
    print()
    
    # Define analysis parameters
    industry = "Artificial Intelligence"
    keywords = [
        "machine learning",
        "artificial intelligence trends",
        "AI automation",
        "generative AI",
        "AI market growth"
    ]
    competitors = [
        "OpenAI",
        "Google AI",
        "Microsoft AI"
    ]
    
    print(f"Industry: {industry}")
    print(f"Keywords: {', '.join(keywords)}")
    print(f"Competitors: {', '.join(competitors)}")
    print()
    
    try:
        # Run comprehensive analysis
        print("📊 Running comprehensive market research...")
        results = await agent.conduct_market_research(
            industry=industry,
            keywords=keywords,
            competitors=competitors,
            include_sentiment=True,
            generate_report=True,
            email_recipients=None  # Set to your email if you want to test email
        )
        
        if 'error' in results:
            print(f"❌ Analysis failed: {results['error']}")
            return
        
        print("✅ Analysis completed successfully!")
        print()
        
        # Display key results
        print("📋 EXECUTIVE SUMMARY:")
        print("-" * 40)
        print(results.get('executive_summary', 'No summary available')[:500] + "...")
        print()
        
        # Market sentiment
        if 'market_sentiment' in results:
            sentiment_summary = results['market_sentiment'].get('summary', {})
            print(f"📈 MARKET SENTIMENT: {sentiment_summary.get('overall_sentiment', 'N/A')}")
            print(f"   Texts Analyzed: {sentiment_summary.get('total_texts_analyzed', 0)}")
            print()
        
        # Key trends
        if 'trend_summary' in results:
            trends = results['trend_summary'].get('key_trends', [])
            print("🔍 KEY TRENDS:")
            for i, trend in enumerate(trends[:3], 1):
                print(f"   {i}. {trend}")
            print()
        
        # Report information
        if results.get('report_path'):
            print(f"📄 PDF Report generated: {results['report_path']}")
            print()
        
        return results
        
    except Exception as e:
        print(f"❌ Error during analysis: {str(e)}")
        return None

async def example_quick_analysis():
    """Example: Quick analysis for specific queries"""
    print("⚡ Starting Quick Analysis Examples")
    print("=" * 60)
    
    agent = MarketResearchAgent()
    
    # Example 1: General market search
    print("1. General Market Search:")
    print("-" * 30)
    
    results1 = agent.quick_analysis(
        query="AI market trends 2024 2025",
        search_type="general",
        include_sentiment=True
    )
    
    if results1 and 'error' not in results1:
        print(f"   Query: {results1['query']}")
        print(f"   Results found: {len(results1.get('search_results', []))}")
        
        # Show first result
        search_results = results1.get('search_results', [])
        if search_results:
            first_result = search_results[0]
            print(f"   Top result: {first_result.get('title', 'No title')}")
        
        # Show sentiment
        sentiment = results1.get('sentiment_analysis', {}).get('summary', {})
        if sentiment:
            print(f"   Overall sentiment: {sentiment.get('overall_sentiment', 'N/A')}")
    else:
        print("   ❌ Quick analysis failed")
    
    print()
    
    # Example 2: News search
    print("2. News Search:")
    print("-" * 30)
    
    results2 = agent.quick_analysis(
        query="OpenAI news latest developments",
        search_type="news",
        include_sentiment=True
    )
    
    if results2 and 'error' not in results2:
        print(f"   Query: {results2['query']}")
        news_results = results2.get('search_results', [])
        print(f"   News articles found: {len(news_results)}")
        
        # Show first news item
        if news_results:
            first_news = news_results[0]
            print(f"   Latest: {first_news.get('title', 'No title')}")
            print(f"   Date: {first_news.get('date', 'No date')}")
    else:
        print("   ❌ News search failed")
    
    print()

def example_system_status():
    """Example: Check system status and configuration"""
    print("🔧 System Status Check")
    print("=" * 60)
    
    agent = MarketResearchAgent()
    status = agent.get_system_status()
    
    print(f"Overall Status: {status['status']}")
    print()
    
    print("Component Status:")
    components = status.get('components', {})
    for component, comp_status in components.items():
        status_icon = "✅" if comp_status == "ready" else "❌"
        print(f"  {status_icon} {component.replace('_', ' ').title()}: {comp_status}")
    
    print()
    
    # Configuration check
    missing_config = status.get('missing_configuration', [])
    if missing_config:
        print(f"⚠️  Missing Configuration: {', '.join(missing_config)}")
        print("   Please check your .env file and add the required API keys")
    else:
        print("✅ All required configuration is present")
    
    print()

async def main():
    """Main example function"""
    print("🤖 Autonomous Market Research Agent - Examples")
    print("=" * 70)
    print()
    
    # Check if API keys are configured
    missing_keys = Config.validate_config()
    if missing_keys:
        print("⚠️  WARNING: Missing API keys!")
        print(f"   Please configure: {', '.join(missing_keys)}")
        print("   Some examples may not work without proper configuration.")
        print()
    
    # Example 1: System Status
    example_system_status()
    
    # Example 2: Quick Analysis (works with limited configuration)
    try:
        await example_quick_analysis()
    except Exception as e:
        print(f"Quick analysis example failed: {str(e)}")
        print()
    
    # Example 3: Full Analysis (requires API keys)
    if not missing_keys:
        try:
            results = await example_full_analysis()
            
            if results:
                print("🎉 Full analysis example completed successfully!")
                print("   Check the 'reports' directory for generated PDF report.")
            
        except Exception as e:
            print(f"Full analysis example failed: {str(e)}")
    else:
        print("⏭️  Skipping full analysis example (missing API keys)")
        print("   Configure your API keys in .env file to run full analysis")
    
    print()
    print("=" * 70)
    print("Examples completed! Check the generated reports and console output.")
    print("For more information, see the README.md file.")

if __name__ == "__main__":
    # Run the examples
    asyncio.run(main())
