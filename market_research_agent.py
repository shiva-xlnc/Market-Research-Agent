import asyncio
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
import os

from web_scraper import WebScraper
from sentiment_analyzer import SentimentAnalyzer
from ai_analyzer import AIAnalyzer
from report_generator import MarketResearchReportGenerator
from email_sender import EmailSender
from config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MarketResearchAgent:
    """Main orchestrator for the autonomous market research system"""
    
    def __init__(self):
        """Initialize all components"""
        self.validate_configuration()
        
        self.web_scraper = WebScraper()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.ai_analyzer = AIAnalyzer()
        self.report_generator = MarketResearchReportGenerator()
        self.email_sender = EmailSender()
        
        logger.info("Market Research Agent initialized successfully")
    
    def validate_configuration(self):
        """Validate required configuration"""
        missing_keys = Config.validate_config()
        if missing_keys:
            logger.warning(f"Missing configuration keys: {missing_keys}")
            logger.warning("Some features may not work correctly without proper configuration")
        
        # Create necessary directories
        for directory in [Config.REPORTS_DIR, Config.TEMP_DIR]:
            if not os.path.exists(directory):
                os.makedirs(directory)
                logger.info(f"Created directory: {directory}")
    
    async def conduct_market_research(self, 
                                    industry: str,
                                    keywords: List[str],
                                    competitors: List[str] = None,
                                    include_sentiment: bool = True,
                                    generate_report: bool = True,
                                    email_recipients: List[str] = None) -> Dict[str, Any]:
        """
        Conduct comprehensive market research analysis
        
        Args:
            industry: Target industry for research
            keywords: List of keywords related to the research
            competitors: List of competitor names to analyze
            include_sentiment: Whether to include sentiment analysis
            generate_report: Whether to generate PDF report
            email_recipients: List of email addresses to send report to
            
        Returns:
            Dict containing all analysis results
        """
        try:
            logger.info(f"Starting market research for industry: {industry}")
            
            # Phase 1: Data Collection
            logger.info("Phase 1: Collecting market data...")
            market_data = await self._collect_market_data(industry, keywords)
            
            # Phase 2: Competitor Analysis
            competitor_data = []
            if competitors:
                logger.info("Phase 2: Analyzing competitors...")
                competitor_data = await self._analyze_competitors(competitors)
            
            # Phase 3: Sentiment Analysis
            market_sentiment = {}
            competitor_sentiments = []
            
            if include_sentiment:
                logger.info("Phase 3: Conducting sentiment analysis...")
                if market_data:
                    market_sentiment = self.sentiment_analyzer.analyze_market_sentiment(market_data)
                
                for comp_data in competitor_data:
                    comp_sentiment = self.sentiment_analyzer.analyze_competitor_sentiment(comp_data)
                    competitor_sentiments.append(comp_sentiment)
            
            # Phase 4: AI Analysis and Insights
            logger.info("Phase 4: Generating AI insights...")
            
            # Market analysis
            market_analysis = {}
            if market_data:
                market_analysis = self.ai_analyzer.analyze_market_research(market_data, market_sentiment)
            
            # Competitor analyses
            competitor_analyses = []
            for i, comp_data in enumerate(competitor_data):
                comp_sentiment = competitor_sentiments[i] if i < len(competitor_sentiments) else {}
                comp_analysis = self.ai_analyzer.analyze_competitor(comp_data, comp_sentiment)
                competitor_analyses.append(comp_analysis)
            
            # Trend summary
            trend_summary = self.ai_analyzer.generate_trend_summary(
                [market_analysis] if market_analysis else [], 
                competitor_analyses
            )
            
            # Executive summary
            full_analysis = {
                'industry': industry,
                'research_date': datetime.now().isoformat(),
                'market_analysis': market_analysis,
                'competitor_analyses': competitor_analyses,
                'trend_summary': trend_summary,
                'market_sentiment': market_sentiment,
                'competitor_sentiments': competitor_sentiments
            }
            
            executive_summary = self.ai_analyzer.generate_executive_summary(full_analysis)
            full_analysis['executive_summary'] = executive_summary
            
            # Phase 5: Report Generation
            report_path = None
            if generate_report:
                logger.info("Phase 5: Generating PDF report...")
                report_path = self.report_generator.generate_full_report(full_analysis)
                full_analysis['report_path'] = report_path
            
            # Phase 6: Email Delivery
            if email_recipients and report_path:
                logger.info("Phase 6: Sending email report...")
                email_success = self.email_sender.send_report_email(
                    email_recipients, 
                    report_path,
                    subject=f"Market Research Report: {industry} Industry Analysis"
                )
                full_analysis['email_sent'] = email_success
            
            logger.info("Market research analysis completed successfully")
            return full_analysis
            
        except Exception as e:
            logger.error(f"Error in market research analysis: {str(e)}")
            # Send error notification if email is configured
            if email_recipients:
                self.email_sender.send_notification_email(
                    email_recipients,
                    "Analysis Error",
                    f"An error occurred during market research analysis: {str(e)}"
                )
            return {"error": str(e)}
    
    async def _collect_market_data(self, industry: str, keywords: List[str]) -> Dict:
        """Collect market data using web scraping"""
        try:
            market_data = self.web_scraper.search_market_trends(industry, keywords)
            return market_data
        except Exception as e:
            logger.error(f"Error collecting market data: {str(e)}")
            return {}
    
    async def _analyze_competitors(self, competitors: List[str]) -> List[Dict]:
        """Analyze competitor information"""
        try:
            competitor_data = []
            for competitor in competitors[:Config.MAX_COMPETITOR_ANALYSIS]:  # Limit number of competitors
                logger.info(f"Analyzing competitor: {competitor}")
                comp_data = self.web_scraper.get_competitor_info(competitor)
                competitor_data.append(comp_data)
            return competitor_data
        except Exception as e:
            logger.error(f"Error analyzing competitors: {str(e)}")
            return []
    
    def quick_analysis(self, 
                      query: str,
                      search_type: str = "general",
                      include_sentiment: bool = True) -> Dict[str, Any]:
        """
        Perform quick analysis on a specific query
        
        Args:
            query: Search query or topic
            search_type: Type of search ('general', 'news', 'competitor')
            include_sentiment: Whether to include sentiment analysis
            
        Returns:
            Dict containing analysis results
        """
        try:
            logger.info(f"Starting quick analysis for: {query}")
            
            # Collect data based on search type
            if search_type == "news":
                search_results = self.web_scraper.search_news(query, 10)
            elif search_type == "competitor":
                search_results = self.web_scraper.get_competitor_info(query)
            else:
                search_results = self.web_scraper.search_google(query, 10)
            
            # Sentiment analysis
            sentiment_results = {}
            if include_sentiment and search_results:
                if search_type == "competitor":
                    sentiment_results = self.sentiment_analyzer.analyze_competitor_sentiment(search_results)
                else:
                    # Extract text for sentiment analysis
                    texts = []
                    for result in search_results:
                        if isinstance(result, dict):
                            texts.extend([result.get('title', ''), result.get('snippet', '')])
                        elif isinstance(result, list):
                            for item in result:
                                if isinstance(item, dict):
                                    texts.extend([item.get('title', ''), item.get('snippet', '')])
                    
                    sentiment_results = self.sentiment_analyzer.analyze_multiple_texts(texts)
            
            # AI analysis
            ai_insights = "Quick analysis completed. For detailed insights, please use the full market research feature."
            
            return {
                'query': query,
                'search_type': search_type,
                'search_results': search_results,
                'sentiment_analysis': sentiment_results,
                'ai_insights': ai_insights,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error in quick analysis: {str(e)}")
            return {"error": str(e)}
    
    def generate_quick_report(self, analysis_data: Dict, filename: str = None) -> str:
        """Generate a quick summary report"""
        try:
            return self.report_generator.generate_quick_summary_report(analysis_data, filename)
        except Exception as e:
            logger.error(f"Error generating quick report: {str(e)}")
            return None
    
    def send_analysis_email(self, 
                           analysis_summary: str, 
                           recipients: List[str],
                           subject: str = None) -> bool:
        """Send analysis summary via email"""
        try:
            return self.email_sender.send_analysis_summary_email(
                recipients, 
                analysis_summary, 
                subject
            )
        except Exception as e:
            logger.error(f"Error sending analysis email: {str(e)}")
            return False
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get system status and configuration"""
        try:
            # Test components
            email_config_valid = self.email_sender.validate_email_config()
            
            # Get configuration status
            missing_config = Config.validate_config()
            
            return {
                'status': 'operational' if not missing_config else 'partial',
                'components': {
                    'web_scraper': 'ready' if Config.SERPAPI_KEY else 'missing_api_key',
                    'ai_analyzer': 'ready' if Config.OPENAI_API_KEY else 'missing_api_key', 
                    'sentiment_analyzer': 'ready',
                    'report_generator': 'ready',
                    'email_sender': 'ready' if email_config_valid else 'not_configured'
                },
                'missing_configuration': missing_config,
                'directories': {
                    'reports': os.path.exists(Config.REPORTS_DIR),
                    'temp': os.path.exists(Config.TEMP_DIR)
                },
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error getting system status: {str(e)}")
            return {
                'status': 'error',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }

# Convenience function for quick usage
async def run_market_research(industry: str, 
                            keywords: List[str], 
                            competitors: List[str] = None,
                            email_recipients: List[str] = None) -> Dict[str, Any]:
    """
    Convenience function to run market research analysis
    
    Args:
        industry: Target industry for research
        keywords: List of keywords related to the research  
        competitors: List of competitor names to analyze
        email_recipients: List of email addresses to send report to
        
    Returns:
        Dict containing all analysis results
    """
    agent = MarketResearchAgent()
    return await agent.conduct_market_research(
        industry=industry,
        keywords=keywords,
        competitors=competitors,
        email_recipients=email_recipients
    )
