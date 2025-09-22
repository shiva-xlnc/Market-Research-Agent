import requests
from bs4 import BeautifulSoup
from serpapi import GoogleSearch
from typing import List, Dict, Optional
import time
import logging
from config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WebScraper:
    """Web scraping module using SerpAPI and BeautifulSoup"""
    
    def __init__(self):
        self.serpapi_key = Config.SERPAPI_KEY
        if not self.serpapi_key:
            raise ValueError("SERPAPI_KEY not found in configuration")
    
    def search_google(self, query: str, num_results: int = 10) -> List[Dict]:
        """Search Google using SerpAPI"""
        try:
            params = {
                "engine": "google",
                "q": query,
                "num": num_results,
                "api_key": self.serpapi_key,
                "location": "United States",
                "hl": "en",
                "gl": "us"
            }
            
            search = GoogleSearch(params)
            results = search.get_dict()
            
            organic_results = results.get("organic_results", [])
            
            formatted_results = []
            for result in organic_results:
                formatted_results.append({
                    "title": result.get("title", ""),
                    "link": result.get("link", ""),
                    "snippet": result.get("snippet", ""),
                    "position": result.get("position", 0)
                })
            
            logger.info(f"Found {len(formatted_results)} results for query: {query}")
            return formatted_results
            
        except Exception as e:
            logger.error(f"Error searching Google: {str(e)}")
            return []
    
    def search_news(self, query: str, num_results: int = 10) -> List[Dict]:
        """Search Google News using SerpAPI"""
        try:
            params = {
                "engine": "google_news",
                "q": query,
                "num": num_results,
                "api_key": self.serpapi_key,
                "hl": "en",
                "gl": "us"
            }
            
            search = GoogleSearch(params)
            results = search.get_dict()
            
            news_results = results.get("news_results", [])
            
            formatted_results = []
            for result in news_results:
                formatted_results.append({
                    "title": result.get("title", ""),
                    "link": result.get("link", ""),
                    "snippet": result.get("snippet", ""),
                    "date": result.get("date", ""),
                    "source": result.get("source", "")
                })
            
            logger.info(f"Found {len(formatted_results)} news results for query: {query}")
            return formatted_results
            
        except Exception as e:
            logger.error(f"Error searching Google News: {str(e)}")
            return []
    
    def scrape_webpage(self, url: str) -> Dict[str, str]:
        """Scrape webpage content using BeautifulSoup"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Extract text content
            title = soup.find('title')
            title_text = title.get_text().strip() if title else ""
            
            # Extract main content
            content = soup.get_text()
            lines = (line.strip() for line in content.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            # Limit content length
            if len(text) > 5000:
                text = text[:5000] + "..."
            
            return {
                "url": url,
                "title": title_text,
                "content": text,
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"Error scraping webpage {url}: {str(e)}")
            return {
                "url": url,
                "title": "",
                "content": "",
                "status": f"error: {str(e)}"
            }
    
    def get_competitor_info(self, competitor_name: str) -> Dict:
        """Get comprehensive competitor information"""
        try:
            # Search for basic company information
            search_results = self.search_google(f"{competitor_name} company information", 5)
            
            # Search for recent news
            news_results = self.search_news(f"{competitor_name} news", 5)
            
            # Search for product information
            product_results = self.search_google(f"{competitor_name} products services", 5)
            
            return {
                "competitor": competitor_name,
                "general_info": search_results,
                "recent_news": news_results,
                "products_services": product_results
            }
            
        except Exception as e:
            logger.error(f"Error getting competitor info for {competitor_name}: {str(e)}")
            return {
                "competitor": competitor_name,
                "general_info": [],
                "recent_news": [],
                "products_services": [],
                "error": str(e)
            }
    
    def search_market_trends(self, industry: str, keywords: List[str]) -> Dict:
        """Search for market trends and industry insights"""
        try:
            all_results = {
                "industry": industry,
                "trend_data": [],
                "market_research": [],
                "industry_reports": []
            }
            
            # Search for general trends
            for keyword in keywords:
                trend_query = f"{industry} {keyword} trends 2024 2025"
                trend_results = self.search_google(trend_query, 5)
                all_results["trend_data"].extend(trend_results)
                
                # Add small delay to avoid rate limiting
                time.sleep(0.5)
            
            # Search for market research reports
            market_query = f"{industry} market research report 2024"
            market_results = self.search_google(market_query, 5)
            all_results["market_research"] = market_results
            
            # Search for industry analysis
            industry_query = f"{industry} industry analysis outlook"
            industry_results = self.search_google(industry_query, 5)
            all_results["industry_reports"] = industry_results
            
            return all_results
            
        except Exception as e:
            logger.error(f"Error searching market trends: {str(e)}")
            return {
                "industry": industry,
                "trend_data": [],
                "market_research": [],
                "industry_reports": [],
                "error": str(e)
            }
