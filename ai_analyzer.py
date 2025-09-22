from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate
from langchain.schema import HumanMessage, SystemMessage
import json
import logging
from typing import Dict, List, Any
from config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AIAnalyzer:
    """AI-powered analysis using LangChain with OpenAI or Groq"""
    
    def __init__(self):
        self.ai_provider = Config.AI_PROVIDER.lower()
        
        if self.ai_provider == "groq":
            if not Config.GROQ_API_KEY:
                raise ValueError("Groq API key not found in configuration")
            
            self.llm = ChatGroq(
                api_key=Config.GROQ_API_KEY,
                model="llama3-70b-8192",  # Fast and capable model
                temperature=0.3
            )
            logger.info("Initialized with Groq AI (llama3-70b-8192)")
            
        elif self.ai_provider == "openai":
            if not Config.OPENAI_API_KEY:
                raise ValueError("OpenAI API key not found in configuration")
            
            self.llm = ChatOpenAI(
                api_key=Config.OPENAI_API_KEY,
                model="gpt-3.5-turbo",
                temperature=0.3
            )
            logger.info("Initialized with OpenAI (gpt-3.5-turbo)")
            
        else:
            # Auto-detect available provider
            if Config.GROQ_API_KEY:
                self.llm = ChatGroq(
                    api_key=Config.GROQ_API_KEY,
                    model="llama3-70b-8192",
                    temperature=0.3
                )
                self.ai_provider = "groq"
                logger.info("Auto-detected Groq API key, using Groq AI")
            elif Config.OPENAI_API_KEY:
                self.llm = ChatOpenAI(
                    api_key=Config.OPENAI_API_KEY,
                    model="gpt-3.5-turbo",
                    temperature=0.3
                )
                self.ai_provider = "openai"
                logger.info("Auto-detected OpenAI API key, using OpenAI")
            else:
                raise ValueError("No AI API key found. Please configure GROQ_API_KEY or OPENAI_API_KEY")
    
    def analyze_market_research(self, market_data: Dict, sentiment_analysis: Dict) -> Dict:
        """Analyze market research data and provide insights"""
        try:
            # Prepare data for analysis
            industry = market_data.get("industry", "Unknown")
            
            # Create a comprehensive prompt
            prompt = ChatPromptTemplate.from_messages([
                SystemMessage(content="""You are an expert market research analyst. 
                Analyze the provided market data and sentiment analysis to generate comprehensive insights.
                Focus on trends, opportunities, threats, and actionable recommendations.
                Provide your analysis in a structured JSON format."""),
                
                HumanMessage(content=f"""
                Please analyze the following market research data for the {industry} industry:
                
                Market Data:
                {json.dumps(market_data, indent=2)}
                
                Sentiment Analysis:
                {json.dumps(sentiment_analysis, indent=2)}
                
                Please provide a comprehensive analysis in the following JSON structure:
                {{
                    "executive_summary": "Brief overview of key findings",
                    "market_trends": ["list of identified trends"],
                    "opportunities": ["list of market opportunities"],
                    "threats": ["list of potential threats"],
                    "sentiment_insights": "Analysis of market sentiment",
                    "recommendations": ["list of actionable recommendations"],
                    "market_size_indicators": ["any market size insights found"],
                    "growth_projections": ["any growth projections identified"]
                }}
                """)
            ])
            
            response = self.llm.invoke(prompt.format_messages())
            
            try:
                # Try to parse JSON response
                analysis = json.loads(response.content)
            except json.JSONDecodeError:
                # If JSON parsing fails, create structured response
                analysis = {
                    "executive_summary": response.content[:500],
                    "market_trends": [],
                    "opportunities": [],
                    "threats": [],
                    "sentiment_insights": f"Overall sentiment: {sentiment_analysis.get('summary', {}).get('overall_sentiment', 'Neutral')}",
                    "recommendations": [],
                    "market_size_indicators": [],
                    "growth_projections": []
                }
            
            logger.info(f"Completed market research analysis for {industry}")
            return analysis
            
        except Exception as e:
            logger.error(f"Error in market research analysis: {str(e)}")
            return self._empty_market_analysis()
    
    def analyze_competitor(self, competitor_data: Dict, sentiment_analysis: Dict) -> Dict:
        """Analyze competitor data and provide insights"""
        try:
            competitor_name = competitor_data.get("competitor", "Unknown")
            
            prompt = ChatPromptTemplate.from_messages([
                SystemMessage(content="""You are an expert competitive intelligence analyst.
                Analyze the provided competitor data and sentiment analysis to generate comprehensive insights.
                Focus on strengths, weaknesses, positioning, and competitive threats/opportunities.
                Provide your analysis in a structured JSON format."""),
                
                HumanMessage(content=f"""
                Please analyze the following competitor data for {competitor_name}:
                
                Competitor Data:
                {json.dumps(competitor_data, indent=2)}
                
                Sentiment Analysis:
                {json.dumps(sentiment_analysis, indent=2)}
                
                Please provide a comprehensive analysis in the following JSON structure:
                {{
                    "competitor_overview": "Brief overview of the competitor",
                    "strengths": ["list of competitor strengths"],
                    "weaknesses": ["list of competitor weaknesses"],
                    "market_position": "Assessment of market positioning",
                    "product_offerings": ["key products/services identified"],
                    "recent_developments": ["recent news and developments"],
                    "sentiment_summary": "Summary of public sentiment",
                    "competitive_threats": ["threats this competitor poses"],
                    "opportunities": ["opportunities to compete against them"],
                    "recommendations": ["strategic recommendations"]
                }}
                """)
            ])
            
            response = self.llm.invoke(prompt.format_messages())
            
            try:
                analysis = json.loads(response.content)
            except json.JSONDecodeError:
                analysis = {
                    "competitor_overview": response.content[:300],
                    "strengths": [],
                    "weaknesses": [],
                    "market_position": "Analysis pending",
                    "product_offerings": [],
                    "recent_developments": [],
                    "sentiment_summary": f"Overall sentiment: {sentiment_analysis.get('summary', {}).get('overall_sentiment', 'Neutral')}",
                    "competitive_threats": [],
                    "opportunities": [],
                    "recommendations": []
                }
            
            analysis["competitor_name"] = competitor_name
            logger.info(f"Completed competitor analysis for {competitor_name}")
            return analysis
            
        except Exception as e:
            logger.error(f"Error in competitor analysis: {str(e)}")
            return self._empty_competitor_analysis(competitor_data.get("competitor", "Unknown"))
    
    def generate_trend_summary(self, market_analyses: List[Dict], competitor_analyses: List[Dict]) -> Dict:
        """Generate comprehensive trend summary from all analyses"""
        try:
            prompt = ChatPromptTemplate.from_messages([
                SystemMessage(content="""You are a senior business strategy consultant.
                Synthesize the provided market and competitor analyses to generate a comprehensive trend summary.
                Focus on overarching patterns, strategic implications, and future outlook.
                Provide actionable insights for business decision-making."""),
                
                HumanMessage(content=f"""
                Please synthesize the following analyses into a comprehensive trend summary:
                
                Market Analyses:
                {json.dumps(market_analyses, indent=2)}
                
                Competitor Analyses:
                {json.dumps(competitor_analyses, indent=2)}
                
                Please provide a synthesis in the following JSON structure:
                {{
                    "key_trends": ["overarching market trends identified"],
                    "competitive_landscape": "Summary of competitive dynamics",
                    "market_opportunities": ["cross-cutting opportunities"],
                    "strategic_threats": ["major threats and challenges"],
                    "innovation_areas": ["areas of innovation and disruption"],
                    "customer_sentiment": "Overall customer/market sentiment analysis",
                    "future_outlook": "Projected market direction and timeline",
                    "strategic_recommendations": ["high-level strategic recommendations"],
                    "risk_factors": ["key risk factors to monitor"],
                    "success_metrics": ["suggested metrics to track progress"]
                }}
                """)
            ])
            
            response = self.llm.invoke(prompt.format_messages())
            
            try:
                summary = json.loads(response.content)
            except json.JSONDecodeError:
                summary = {
                    "key_trends": [],
                    "competitive_landscape": response.content[:500],
                    "market_opportunities": [],
                    "strategic_threats": [],
                    "innovation_areas": [],
                    "customer_sentiment": "Mixed sentiment observed",
                    "future_outlook": "Outlook pending detailed analysis",
                    "strategic_recommendations": [],
                    "risk_factors": [],
                    "success_metrics": []
                }
            
            logger.info("Completed trend summary generation")
            return summary
            
        except Exception as e:
            logger.error(f"Error generating trend summary: {str(e)}")
            return self._empty_trend_summary()
    
    def generate_executive_summary(self, full_analysis: Dict) -> str:
        """Generate executive summary from full analysis"""
        try:
            prompt = ChatPromptTemplate.from_messages([
                SystemMessage(content="""You are a senior executive report writer.
                Create a concise, impactful executive summary suitable for C-level executives.
                Focus on key insights, strategic implications, and actionable recommendations.
                Keep it professional and data-driven."""),
                
                HumanMessage(content=f"""
                Please create an executive summary based on this comprehensive market research analysis:
                
                {json.dumps(full_analysis, indent=2)}
                
                The summary should be 3-5 paragraphs and cover:
                1. Key market findings and trends
                2. Competitive landscape insights
                3. Strategic opportunities and threats
                4. Recommended actions
                
                Write in a professional, concise style suitable for executive presentation.
                """)
            ])
            
            response = self.llm.invoke(prompt.format_messages())
            
            logger.info("Generated executive summary")
            return response.content
            
        except Exception as e:
            logger.error(f"Error generating executive summary: {str(e)}")
            return "Executive summary could not be generated due to an error. Please review the detailed analysis below."
    
    def _empty_market_analysis(self) -> Dict:
        """Return empty market analysis structure"""
        return {
            "executive_summary": "Analysis not available",
            "market_trends": [],
            "opportunities": [],
            "threats": [],
            "sentiment_insights": "No sentiment data available",
            "recommendations": [],
            "market_size_indicators": [],
            "growth_projections": []
        }
    
    def _empty_competitor_analysis(self, competitor_name: str) -> Dict:
        """Return empty competitor analysis structure"""
        return {
            "competitor_name": competitor_name,
            "competitor_overview": "Analysis not available",
            "strengths": [],
            "weaknesses": [],
            "market_position": "Unknown",
            "product_offerings": [],
            "recent_developments": [],
            "sentiment_summary": "No sentiment data available",
            "competitive_threats": [],
            "opportunities": [],
            "recommendations": []
        }
    
    def _empty_trend_summary(self) -> Dict:
        """Return empty trend summary structure"""
        return {
            "key_trends": [],
            "competitive_landscape": "Analysis not available",
            "market_opportunities": [],
            "strategic_threats": [],
            "innovation_areas": [],
            "customer_sentiment": "No data available",
            "future_outlook": "Analysis pending",
            "strategic_recommendations": [],
            "risk_factors": [],
            "success_metrics": []
        }
