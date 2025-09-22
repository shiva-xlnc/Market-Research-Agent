from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
import logging
from typing import List, Dict, Tuple
import statistics

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SentimentAnalyzer:
    """Sentiment analysis using VADER and TextBlob"""
    
    def __init__(self):
        self.vader_analyzer = SentimentIntensityAnalyzer()
    
    def analyze_vader_sentiment(self, text: str) -> Dict[str, float]:
        """Analyze sentiment using VADER"""
        try:
            scores = self.vader_analyzer.polarity_scores(text)
            return {
                "positive": scores['pos'],
                "negative": scores['neg'],
                "neutral": scores['neu'],
                "compound": scores['compound']
            }
        except Exception as e:
            logger.error(f"Error in VADER sentiment analysis: {str(e)}")
            return {"positive": 0, "negative": 0, "neutral": 1, "compound": 0}
    
    def analyze_textblob_sentiment(self, text: str) -> Dict[str, float]:
        """Analyze sentiment using TextBlob"""
        try:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity  # -1 to 1
            subjectivity = blob.sentiment.subjectivity  # 0 to 1
            
            return {
                "polarity": polarity,
                "subjectivity": subjectivity
            }
        except Exception as e:
            logger.error(f"Error in TextBlob sentiment analysis: {str(e)}")
            return {"polarity": 0, "subjectivity": 0}
    
    def get_sentiment_label(self, compound_score: float) -> str:
        """Convert compound score to sentiment label"""
        if compound_score >= 0.05:
            return "Positive"
        elif compound_score <= -0.05:
            return "Negative"
        else:
            return "Neutral"
    
    def analyze_text_sentiment(self, text: str) -> Dict:
        """Comprehensive sentiment analysis of a single text"""
        try:
            vader_scores = self.analyze_vader_sentiment(text)
            textblob_scores = self.analyze_textblob_sentiment(text)
            
            sentiment_label = self.get_sentiment_label(vader_scores['compound'])
            
            return {
                "text": text[:200] + "..." if len(text) > 200 else text,
                "vader_scores": vader_scores,
                "textblob_scores": textblob_scores,
                "overall_sentiment": sentiment_label,
                "confidence": abs(vader_scores['compound'])
            }
        except Exception as e:
            logger.error(f"Error analyzing text sentiment: {str(e)}")
            return {
                "text": text[:200] + "..." if len(text) > 200 else text,
                "vader_scores": {"positive": 0, "negative": 0, "neutral": 1, "compound": 0},
                "textblob_scores": {"polarity": 0, "subjectivity": 0},
                "overall_sentiment": "Neutral",
                "confidence": 0
            }
    
    def analyze_multiple_texts(self, texts: List[str]) -> Dict:
        """Analyze sentiment for multiple texts and provide summary"""
        try:
            if not texts:
                return self._empty_analysis()
            
            individual_analyses = []
            compound_scores = []
            sentiment_counts = {"Positive": 0, "Negative": 0, "Neutral": 0}
            
            for text in texts:
                if text.strip():  # Only analyze non-empty texts
                    analysis = self.analyze_text_sentiment(text)
                    individual_analyses.append(analysis)
                    compound_scores.append(analysis['vader_scores']['compound'])
                    sentiment_counts[analysis['overall_sentiment']] += 1
            
            if not compound_scores:
                return self._empty_analysis()
            
            # Calculate summary statistics
            avg_compound = statistics.mean(compound_scores)
            overall_sentiment = self.get_sentiment_label(avg_compound)
            
            total_texts = len(individual_analyses)
            sentiment_distribution = {
                sentiment: (count / total_texts * 100) if total_texts > 0 else 0
                for sentiment, count in sentiment_counts.items()
            }
            
            return {
                "individual_analyses": individual_analyses,
                "summary": {
                    "total_texts_analyzed": total_texts,
                    "average_compound_score": avg_compound,
                    "overall_sentiment": overall_sentiment,
                    "sentiment_distribution": sentiment_distribution,
                    "sentiment_counts": sentiment_counts
                }
            }
            
        except Exception as e:
            logger.error(f"Error analyzing multiple texts: {str(e)}")
            return self._empty_analysis()
    
    def analyze_competitor_sentiment(self, competitor_data: Dict) -> Dict:
        """Analyze sentiment for competitor-related content"""
        try:
            all_texts = []
            
            # Extract text from different sources
            if "general_info" in competitor_data:
                for item in competitor_data["general_info"]:
                    if item.get("snippet"):
                        all_texts.append(item["snippet"])
                        
            if "recent_news" in competitor_data:
                for item in competitor_data["recent_news"]:
                    if item.get("snippet"):
                        all_texts.append(item["snippet"])
                    if item.get("title"):
                        all_texts.append(item["title"])
            
            if "products_services" in competitor_data:
                for item in competitor_data["products_services"]:
                    if item.get("snippet"):
                        all_texts.append(item["snippet"])
            
            analysis = self.analyze_multiple_texts(all_texts)
            analysis["competitor_name"] = competitor_data.get("competitor", "Unknown")
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing competitor sentiment: {str(e)}")
            return self._empty_analysis()
    
    def analyze_market_sentiment(self, market_data: Dict) -> Dict:
        """Analyze sentiment for market trend data"""
        try:
            all_texts = []
            
            # Extract text from trend data
            for category in ["trend_data", "market_research", "industry_reports"]:
                if category in market_data:
                    for item in market_data[category]:
                        if item.get("snippet"):
                            all_texts.append(item["snippet"])
                        if item.get("title"):
                            all_texts.append(item["title"])
            
            analysis = self.analyze_multiple_texts(all_texts)
            analysis["industry"] = market_data.get("industry", "Unknown")
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing market sentiment: {str(e)}")
            return self._empty_analysis()
    
    def _empty_analysis(self) -> Dict:
        """Return empty analysis structure"""
        return {
            "individual_analyses": [],
            "summary": {
                "total_texts_analyzed": 0,
                "average_compound_score": 0,
                "overall_sentiment": "Neutral",
                "sentiment_distribution": {"Positive": 0, "Negative": 0, "Neutral": 0},
                "sentiment_counts": {"Positive": 0, "Negative": 0, "Neutral": 0}
            }
        }
