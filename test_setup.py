#!/usr/bin/env python3
"""
Quick test script to verify the Market Research Agent setup
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing package imports...")
    
    try:
        import streamlit
        print("  ✅ Streamlit")
    except ImportError as e:
        print(f"  ❌ Streamlit: {e}")
        return False
    
    try:
        import langchain
        print("  ✅ LangChain")
    except ImportError as e:
        print(f"  ❌ LangChain: {e}")
        return False
    
    try:
        from langchain_groq import ChatGroq
        print("  ✅ LangChain-Groq")
    except ImportError as e:
        print(f"  ❌ LangChain-Groq: {e}")
        return False
    
    try:
        import groq
        print("  ✅ Groq")
    except ImportError as e:
        print(f"  ❌ Groq: {e}")
        return False
    
    try:
        from serpapi import GoogleSearch
        print("  ✅ SerpAPI")
    except ImportError as e:
        print(f"  ❌ SerpAPI: {e}")
        return False
    
    try:
        from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
        print("  ✅ VADER Sentiment")
    except ImportError as e:
        print(f"  ❌ VADER Sentiment: {e}")
        return False
    
    try:
        from fpdf import FPDF
        print("  ✅ FPDF")
    except ImportError as e:
        print(f"  ❌ FPDF: {e}")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print("  ✅ Matplotlib")
    except ImportError as e:
        print(f"  ❌ Matplotlib: {e}")
        return False
    
    try:
        import plotly.graph_objects as go
        print("  ✅ Plotly")
    except ImportError as e:
        print(f"  ❌ Plotly: {e}")
        return False
    
    try:
        from bs4 import BeautifulSoup
        print("  ✅ BeautifulSoup")
    except ImportError as e:
        print(f"  ❌ BeautifulSoup: {e}")
        return False
    
    return True

def test_project_modules():
    """Test if project modules can be imported"""
    print("\n🔍 Testing project modules...")
    
    try:
        from config import Config
        print("  ✅ Config module")
    except ImportError as e:
        print(f"  ❌ Config module: {e}")
        return False
    
    try:
        from web_scraper import WebScraper
        print("  ✅ WebScraper module")
    except ImportError as e:
        print(f"  ❌ WebScraper module: {e}")
        return False
    
    try:
        from sentiment_analyzer import SentimentAnalyzer
        print("  ✅ SentimentAnalyzer module")
    except ImportError as e:
        print(f"  ❌ SentimentAnalyzer module: {e}")
        return False
    
    try:
        from ai_analyzer import AIAnalyzer
        print("  ✅ AIAnalyzer module")
    except ImportError as e:
        print(f"  ❌ AIAnalyzer module: {e}")
        return False
    
    try:
        from report_generator import MarketResearchReportGenerator
        print("  ✅ ReportGenerator module")
    except ImportError as e:
        print(f"  ❌ ReportGenerator module: {e}")
        return False
    
    try:
        from email_sender import EmailSender
        print("  ✅ EmailSender module")
    except ImportError as e:
        print(f"  ❌ EmailSender module: {e}")
        return False
    
    try:
        from market_research_agent import MarketResearchAgent
        print("  ✅ MarketResearchAgent module")
    except ImportError as e:
        print(f"  ❌ MarketResearchAgent module: {e}")
        return False
    
    return True

def test_configuration():
    """Test configuration setup"""
    print("\n🔍 Testing configuration...")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        print("  ✅ .env file found")
        
        # Basic check for required keys
        with open('.env', 'r') as f:
            content = f.read()
            
        if 'GROQ_API_KEY' in content or 'OPENAI_API_KEY' in content:
            print("  ✅ AI API key configured")
        else:
            print("  ⚠️  No AI API key found in .env")
            
        if 'SERPAPI_KEY' in content:
            print("  ✅ SerpAPI key configured")
        else:
            print("  ⚠️  No SerpAPI key found in .env")
            
    else:
        print("  ⚠️  .env file not found")
        print("    Create .env file with your API keys")
    
    return True

def test_ai_initialization():
    """Test AI analyzer initialization"""
    print("\n🔍 Testing AI initialization...")
    
    try:
        from config import Config
        
        # Check what's configured
        if Config.GROQ_API_KEY:
            print("  ✅ Groq API key loaded")
            try:
                from ai_analyzer import AIAnalyzer
                analyzer = AIAnalyzer()
                print(f"  ✅ AI Analyzer initialized with {analyzer.ai_provider}")
                return True
            except Exception as e:
                print(f"  ❌ AI Analyzer initialization failed: {e}")
                return False
        elif Config.OPENAI_API_KEY:
            print("  ✅ OpenAI API key loaded")
            try:
                from ai_analyzer import AIAnalyzer
                analyzer = AIAnalyzer()
                print(f"  ✅ AI Analyzer initialized with {analyzer.ai_provider}")
                return True
            except Exception as e:
                print(f"  ❌ AI Analyzer initialization failed: {e}")
                return False
        else:
            print("  ⚠️  No AI API key configured")
            print("    Add GROQ_API_KEY or OPENAI_API_KEY to .env file")
            return False
            
    except Exception as e:
        print(f"  ❌ Configuration test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🤖 Market Research Agent - Setup Test")
    print("=" * 50)
    
    # Test 1: Package imports
    imports_ok = test_imports()
    
    # Test 2: Project modules
    modules_ok = test_project_modules()
    
    # Test 3: Configuration
    config_ok = test_configuration()
    
    # Test 4: AI initialization
    ai_ok = test_ai_initialization()
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Summary:")
    print(f"  Package Imports: {'✅ PASS' if imports_ok else '❌ FAIL'}")
    print(f"  Project Modules: {'✅ PASS' if modules_ok else '❌ FAIL'}")
    print(f"  Configuration:   {'✅ PASS' if config_ok else '❌ FAIL'}")
    print(f"  AI Initialization: {'✅ PASS' if ai_ok else '❌ FAIL'}")
    
    if all([imports_ok, modules_ok]):
        print("\n🎉 Setup test completed successfully!")
        if config_ok and ai_ok:
            print("🚀 Your Market Research Agent is ready to use!")
            print("\nNext steps:")
            print("  1. Run: streamlit run app.py")
            print("  2. Open: http://localhost:8501")
            print("  3. Start analyzing markets!")
        else:
            print("\n⚠️  Configuration needed:")
            print("  1. Create .env file with your API keys")
            print("  2. Get free Groq API key: https://console.groq.com/")
            print("  3. Get free SerpAPI key: https://serpapi.com/")
    else:
        print("\n❌ Setup test failed!")
        print("  Please check the error messages above and:")
        print("  1. Make sure you're in a virtual environment")
        print("  2. Run: pip install -r requirements.txt")
        print("  3. Check for any missing dependencies")

if __name__ == "__main__":
    main()
