import streamlit as st
import asyncio
import os
import json
from datetime import datetime
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import List, Dict

from market_research_agent import MarketResearchAgent
from config import Config

# Configure Streamlit page
st.set_page_config(
    page_title="Autonomous Market Research Agent",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1e3a8a;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #1e40af;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .metric-container {
        background-color: #f0f9ff;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #3b82f6;
    }
    .status-success {
        background-color: #dcfce7;
        color: #166534;
        padding: 0.5rem;
        border-radius: 0.25rem;
    }
    .status-error {
        background-color: #fef2f2;
        color: #dc2626;
        padding: 0.5rem;
        border-radius: 0.25rem;
    }
    .stAlert > div {
        padding-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

def init_session_state():
    """Initialize session state variables"""
    if 'analysis_results' not in st.session_state:
        st.session_state.analysis_results = {}
    if 'agent' not in st.session_state:
        st.session_state.agent = None
    if 'analysis_running' not in st.session_state:
        st.session_state.analysis_running = False

def validate_config_display():
    """Display configuration validation status"""
    missing_keys = Config.validate_config()
    
    if missing_keys:
        st.sidebar.error(f"⚠️ Missing configuration: {', '.join(missing_keys)}")
        st.sidebar.info("Please set up your API keys in the .env file for full functionality.")
        return False
    else:
        st.sidebar.success("✅ Configuration validated")
        return True

def display_system_status():
    """Display system status in sidebar"""
    if st.session_state.agent:
        status = st.session_state.agent.get_system_status()
        
        st.sidebar.markdown("### System Status")
        
        # Overall status
        if status['status'] == 'operational':
            st.sidebar.markdown('<div class="status-success">🟢 Fully Operational</div>', unsafe_allow_html=True)
        elif status['status'] == 'partial':
            st.sidebar.markdown('<div class="status-error">🟡 Partially Operational</div>', unsafe_allow_html=True)
        else:
            st.sidebar.markdown('<div class="status-error">🔴 System Error</div>', unsafe_allow_html=True)
        
        # Component status
        components = status.get('components', {})
        for component, component_status in components.items():
            icon = "✅" if component_status == "ready" else "❌"
            st.sidebar.text(f"{icon} {component.replace('_', ' ').title()}")
        
        # Show AI provider if agent is initialized
        if st.session_state.agent and hasattr(st.session_state.agent, 'ai_analyzer'):
            ai_provider = getattr(st.session_state.agent.ai_analyzer, 'ai_provider', 'unknown')
            st.sidebar.info(f"🤖 AI Provider: {ai_provider.upper()}")

def create_sentiment_chart(sentiment_data: Dict):
    """Create sentiment analysis chart using Plotly"""
    if not sentiment_data or 'summary' not in sentiment_data:
        return None
    
    summary = sentiment_data['summary']
    distribution = summary.get('sentiment_distribution', {})
    
    if not distribution:
        return None
    
    # Create pie chart
    fig = px.pie(
        values=list(distribution.values()),
        names=list(distribution.keys()),
        title="Sentiment Distribution",
        color_discrete_map={
            'Positive': '#22c55e',
            'Negative': '#ef4444', 
            'Neutral': '#64748b'
        }
    )
    
    fig.update_layout(
        font=dict(size=14),
        showlegend=True,
        height=400
    )
    
    return fig

def create_competitor_comparison_chart(competitor_analyses: List[Dict]):
    """Create competitor comparison chart"""
    if not competitor_analyses:
        return None
    
    competitors = []
    strengths = []
    weaknesses = []
    threats = []
    
    for comp in competitor_analyses:
        competitors.append(comp.get('competitor_name', 'Unknown')[:20])
        strengths.append(len(comp.get('strengths', [])))
        weaknesses.append(len(comp.get('weaknesses', [])))
        threats.append(len(comp.get('competitive_threats', [])))
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(name='Strengths', x=competitors, y=strengths, marker_color='#22c55e'))
    fig.add_trace(go.Bar(name='Weaknesses', x=competitors, y=weaknesses, marker_color='#ef4444'))
    fig.add_trace(go.Bar(name='Threats', x=competitors, y=threats, marker_color='#f59e0b'))
    
    fig.update_layout(
        title='Competitor Analysis Comparison',
        xaxis_title='Competitors',
        yaxis_title='Count',
        barmode='group',
        height=500
    )
    
    return fig

async def run_analysis(industry: str, keywords: List[str], competitors: List[str], email_recipients: List[str]):
    """Run the market research analysis"""
    try:
        st.session_state.analysis_running = True
        
        # Initialize agent if not already done
        if not st.session_state.agent:
            st.session_state.agent = MarketResearchAgent()
        
        # Run analysis
        results = await st.session_state.agent.conduct_market_research(
            industry=industry,
            keywords=keywords,
            competitors=competitors if competitors else None,
            include_sentiment=True,
            generate_report=True,
            email_recipients=email_recipients if email_recipients else None
        )
        
        st.session_state.analysis_results = results
        st.session_state.analysis_running = False
        
        return results
        
    except Exception as e:
        st.session_state.analysis_running = False
        st.error(f"Analysis failed: {str(e)}")
        return None

def display_analysis_results(results: Dict):
    """Display analysis results"""
    if 'error' in results:
        st.error(f"Analysis failed: {results['error']}")
        return
    
    # Executive Summary
    st.markdown('<div class="section-header">📋 Executive Summary</div>', unsafe_allow_html=True)
    if 'executive_summary' in results:
        st.write(results['executive_summary'])
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-container">', unsafe_allow_html=True)
        st.metric("Industry", results.get('industry', 'N/A'))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        competitors_count = len(results.get('competitor_analyses', []))
        st.markdown('<div class="metric-container">', unsafe_allow_html=True)
        st.metric("Competitors Analyzed", competitors_count)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        market_sentiment = results.get('market_sentiment', {}).get('summary', {}).get('overall_sentiment', 'N/A')
        st.markdown('<div class="metric-container">', unsafe_allow_html=True)
        st.metric("Market Sentiment", market_sentiment)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        report_generated = "Yes" if results.get('report_path') else "No"
        st.markdown('<div class="metric-container">', unsafe_allow_html=True)
        st.metric("Report Generated", report_generated)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Charts Section
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        if 'market_sentiment' in results:
            sentiment_chart = create_sentiment_chart(results['market_sentiment'])
            if sentiment_chart:
                st.plotly_chart(sentiment_chart, use_container_width=True)
    
    with chart_col2:
        if 'competitor_analyses' in results:
            comp_chart = create_competitor_comparison_chart(results['competitor_analyses'])
            if comp_chart:
                st.plotly_chart(comp_chart, use_container_width=True)
    
    # Detailed Analysis Sections
    tabs = st.tabs(["Market Analysis", "Competitor Analysis", "Trend Summary", "Raw Data"])
    
    with tabs[0]:
        if 'market_analysis' in results:
            market_data = results['market_analysis']
            
            st.subheader("Market Trends")
            for trend in market_data.get('market_trends', []):
                st.write(f"• {trend}")
            
            st.subheader("Opportunities")
            for opp in market_data.get('opportunities', []):
                st.write(f"• {opp}")
            
            st.subheader("Threats")
            for threat in market_data.get('threats', []):
                st.write(f"• {threat}")
    
    with tabs[1]:
        if 'competitor_analyses' in results:
            for comp in results['competitor_analyses']:
                st.subheader(f"Analysis: {comp.get('competitor_name', 'Unknown')}")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Strengths:**")
                    for strength in comp.get('strengths', []):
                        st.write(f"• {strength}")
                
                with col2:
                    st.write("**Weaknesses:**")
                    for weakness in comp.get('weaknesses', []):
                        st.write(f"• {weakness}")
                
                st.write("**Competitive Threats:**")
                for threat in comp.get('competitive_threats', []):
                    st.write(f"• {threat}")
                
                st.divider()
    
    with tabs[2]:
        if 'trend_summary' in results:
            trend_data = results['trend_summary']
            
            st.subheader("Key Trends")
            for trend in trend_data.get('key_trends', []):
                st.write(f"• {trend}")
            
            st.subheader("Strategic Recommendations")
            for rec in trend_data.get('strategic_recommendations', []):
                st.write(f"• {rec}")
            
            st.subheader("Future Outlook")
            st.write(trend_data.get('future_outlook', 'No outlook data available'))
    
    with tabs[3]:
        st.json(results)
    
    # Download Report
    if results.get('report_path') and os.path.exists(results['report_path']):
        with open(results['report_path'], 'rb') as file:
            st.download_button(
                label="📄 Download PDF Report",
                data=file.read(),
                file_name=os.path.basename(results['report_path']),
                mime="application/pdf"
            )

def main():
    """Main Streamlit application"""
    init_session_state()
    
    # Header
    st.markdown('<div class="main-header">📊 Autonomous Market Research Agent</div>', unsafe_allow_html=True)
    st.markdown("*AI-powered market research, competitor analysis, and trend insights*")
    
    # Sidebar Configuration
    st.sidebar.title("Configuration")
    config_valid = validate_config_display()
    
    if config_valid:
        display_system_status()
    
    # Main Interface
    st.markdown('<div class="section-header">🔍 Market Research Analysis</div>', unsafe_allow_html=True)
    
    with st.form("market_research_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            industry = st.text_input(
                "Industry/Market", 
                placeholder="e.g., Artificial Intelligence, E-commerce, Healthcare",
                help="Enter the industry or market you want to research"
            )
            
            keywords_input = st.text_area(
                "Research Keywords", 
                placeholder="Enter keywords separated by commas\ne.g., machine learning, automation, trends",
                help="Keywords related to your research topic"
            )
            
        with col2:
            competitors_input = st.text_area(
                "Competitors (Optional)", 
                placeholder="Enter competitor names separated by commas\ne.g., OpenAI, Google, Microsoft",
                help="Companies you want to analyze as competitors"
            )
            
            email_input = st.text_area(
                "Email Recipients (Optional)", 
                placeholder="Enter email addresses separated by commas",
                help="Email addresses to send the report to"
            )
        
        # Analysis Options
        st.markdown("### Analysis Options")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            include_sentiment = st.checkbox("Include Sentiment Analysis", value=True)
        with col2:
            generate_report = st.checkbox("Generate PDF Report", value=True)
        with col3:
            send_email = st.checkbox("Send Email Report", value=False)
        
        # Submit button
        submitted = st.form_submit_button("🚀 Start Analysis", type="primary")
        
        if submitted:
            if not industry.strip():
                st.error("Please enter an industry/market to research")
            elif not keywords_input.strip():
                st.error("Please enter research keywords")
            else:
                # Parse inputs
                keywords = [k.strip() for k in keywords_input.split(',') if k.strip()]
                competitors = [c.strip() for c in competitors_input.split(',') if c.strip()] if competitors_input.strip() else []
                email_recipients = [e.strip() for e in email_input.split(',') if e.strip()] if email_input.strip() else []
                
                if send_email and not email_recipients:
                    st.error("Please enter email recipients if you want to send the report via email")
                else:
                    # Run analysis
                    with st.spinner("🔄 Running market research analysis... This may take several minutes."):
                        try:
                            # Create event loop for async function
                            results = asyncio.run(run_analysis(industry, keywords, competitors, email_recipients))
                            
                            if results:
                                st.success("✅ Analysis completed successfully!")
                                display_analysis_results(results)
                            
                        except Exception as e:
                            st.error(f"Analysis failed: {str(e)}")
    
    # Quick Analysis Section
    st.markdown('<div class="section-header">⚡ Quick Analysis</div>', unsafe_allow_html=True)
    
    with st.expander("Run Quick Analysis"):
        quick_col1, quick_col2 = st.columns(2)
        
        with quick_col1:
            quick_query = st.text_input("Search Query", placeholder="e.g., AI market trends 2024")
            search_type = st.selectbox("Search Type", ["general", "news", "competitor"])
        
        with quick_col2:
            if st.button("🔍 Quick Search"):
                if quick_query.strip():
                    if not st.session_state.agent:
                        st.session_state.agent = MarketResearchAgent()
                    
                    with st.spinner("Searching..."):
                        quick_results = st.session_state.agent.quick_analysis(quick_query, search_type)
                        
                        if quick_results and 'error' not in quick_results:
                            st.success("Quick analysis completed!")
                            
                            # Display search results
                            if 'search_results' in quick_results:
                                st.subheader("Search Results")
                                for i, result in enumerate(quick_results['search_results'][:5]):
                                    if isinstance(result, dict):
                                        st.write(f"**{result.get('title', 'No title')}**")
                                        st.write(result.get('snippet', 'No description'))
                                        if result.get('link'):
                                            st.write(f"[Read more]({result['link']})")
                                        st.divider()
                            
                            # Display sentiment if available
                            if 'sentiment_analysis' in quick_results and quick_results['sentiment_analysis']:
                                sentiment_chart = create_sentiment_chart(quick_results['sentiment_analysis'])
                                if sentiment_chart:
                                    st.plotly_chart(sentiment_chart, use_container_width=True)
                        else:
                            st.error("Quick analysis failed")
                else:
                    st.error("Please enter a search query")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #64748b;">
        <p>Autonomous Market Research Agent • Built with Streamlit, LangChain, Groq/OpenAI, and SerpAPI</p>
        <p>Technologies: Python, BeautifulSoup, VADER Sentiment, FPDF, Plotly</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
