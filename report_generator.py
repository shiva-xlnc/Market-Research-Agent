from fpdf import FPDF
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import os
from datetime import datetime
import logging
from typing import Dict, List, Any
import io
import base64

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ReportGenerator:
    """Generate PDF reports with charts using FPDF"""
    
    def __init__(self):
        self.setup_directories()
        
    def setup_directories(self):
        """Create necessary directories"""
        for dir_name in ['reports', 'temp', 'charts']:
            if not os.path.exists(dir_name):
                os.makedirs(dir_name)
    
    def create_sentiment_chart(self, sentiment_data: Dict, title: str = "Sentiment Analysis") -> str:
        """Create sentiment analysis chart"""
        try:
            if not sentiment_data.get('summary'):
                return None
                
            summary = sentiment_data['summary']
            distribution = summary.get('sentiment_distribution', {})
            
            # Create pie chart
            fig, ax = plt.subplots(figsize=(8, 6))
            
            labels = list(distribution.keys())
            values = list(distribution.values())
            colors = ['#2ecc71', '#e74c3c', '#95a5a6']  # Green, Red, Gray
            
            wedges, texts, autotexts = ax.pie(values, labels=labels, colors=colors, 
                                            autopct='%1.1f%%', startangle=90)
            
            ax.set_title(title, fontsize=14, fontweight='bold')
            
            # Add summary text
            overall_sentiment = summary.get('overall_sentiment', 'Neutral')
            total_texts = summary.get('total_texts_analyzed', 0)
            
            plt.figtext(0.1, 0.02, f"Overall Sentiment: {overall_sentiment} | Texts Analyzed: {total_texts}", 
                       fontsize=10, ha='left')
            
            chart_path = f"charts/sentiment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            plt.close()
            
            return chart_path
            
        except Exception as e:
            logger.error(f"Error creating sentiment chart: {str(e)}")
            return None
    
    def create_competitor_comparison_chart(self, competitor_analyses: List[Dict]) -> str:
        """Create competitor comparison chart"""
        try:
            if not competitor_analyses:
                return None
            
            # Extract data for comparison
            competitors = []
            strengths_count = []
            weaknesses_count = []
            threats_count = []
            
            for comp in competitor_analyses:
                competitors.append(comp.get('competitor_name', 'Unknown')[:15])  # Truncate long names
                strengths_count.append(len(comp.get('strengths', [])))
                weaknesses_count.append(len(comp.get('weaknesses', [])))
                threats_count.append(len(comp.get('competitive_threats', [])))
            
            # Create grouped bar chart
            x = range(len(competitors))
            width = 0.25
            
            fig, ax = plt.subplots(figsize=(12, 8))
            
            ax.bar([i - width for i in x], strengths_count, width, label='Strengths', color='#2ecc71')
            ax.bar(x, weaknesses_count, width, label='Weaknesses', color='#e74c3c')
            ax.bar([i + width for i in x], threats_count, width, label='Threats', color='#f39c12')
            
            ax.set_xlabel('Competitors')
            ax.set_ylabel('Count')
            ax.set_title('Competitor Analysis Comparison')
            ax.set_xticks(x)
            ax.set_xticklabels(competitors, rotation=45, ha='right')
            ax.legend()
            
            plt.tight_layout()
            
            chart_path = f"charts/competitor_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            plt.close()
            
            return chart_path
            
        except Exception as e:
            logger.error(f"Error creating competitor comparison chart: {str(e)}")
            return None
    
    def create_trend_timeline_chart(self, trend_data: Dict) -> str:
        """Create trend timeline chart"""
        try:
            # This is a simplified trend chart - in a real scenario, you'd parse dates from the trend data
            trends = trend_data.get('key_trends', [])
            
            if not trends:
                return None
            
            # Create a simple trend visualization
            fig, ax = plt.subplots(figsize=(12, 6))
            
            # Simulate trend data (in real scenario, extract from actual data)
            months = ['Jan 2024', 'Apr 2024', 'Jul 2024', 'Oct 2024', 'Jan 2025']
            trend_values = [100, 110, 125, 140, 160]  # Example growth trend
            
            ax.plot(months, trend_values, marker='o', linewidth=2, markersize=8, color='#3498db')
            ax.fill_between(months, trend_values, alpha=0.3, color='#3498db')
            
            ax.set_title('Market Trend Projection', fontsize=14, fontweight='bold')
            ax.set_ylabel('Trend Index')
            ax.grid(True, alpha=0.3)
            
            # Add trend annotations
            for i, trend in enumerate(trends[:3]):  # Show top 3 trends
                ax.annotate(f"{i+1}. {trend[:30]}...", 
                           xy=(0.02, 0.95 - i*0.05), xycoords='axes fraction',
                           fontsize=8, bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))
            
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            chart_path = f"charts/trend_timeline_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            plt.close()
            
            return chart_path
            
        except Exception as e:
            logger.error(f"Error creating trend timeline chart: {str(e)}")
            return None

class PDFReport(FPDF):
    """Custom PDF class with header and footer"""
    
    def __init__(self, title="Market Research Report"):
        super().__init__()
        self.report_title = title
        
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, self.report_title, 0, 1, 'C')
        self.ln(10)
        
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
        
    def add_section_title(self, title):
        self.ln(10)
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(5)
        
    def add_paragraph(self, text):
        self.set_font('Arial', '', 10)
        # Handle unicode characters
        try:
            text = text.encode('latin1', 'replace').decode('latin1')
        except:
            text = "Text encoding error - content not displayable"
        self.multi_cell(0, 6, text)
        self.ln(5)
        
    def add_bullet_points(self, items, title=""):
        if title:
            self.set_font('Arial', 'B', 12)
            self.cell(0, 10, title, 0, 1, 'L')
            
        self.set_font('Arial', '', 10)
        for item in items:
            if item:  # Only add non-empty items
                try:
                    item = str(item).encode('latin1', 'replace').decode('latin1')
                except:
                    item = "Item encoding error"
                self.cell(10, 6, '•', 0, 0, 'L')
                self.multi_cell(0, 6, f" {item}")
                self.ln(2)
        self.ln(5)
        
    def add_chart(self, chart_path):
        if chart_path and os.path.exists(chart_path):
            self.ln(10)
            # Get current position
            x = self.get_x()
            y = self.get_y()
            
            # Add image (adjust size to fit page)
            self.image(chart_path, x, y, 180)
            self.ln(100)  # Move cursor down
            
class MarketResearchReportGenerator:
    """Main report generator class"""
    
    def __init__(self):
        self.chart_generator = ReportGenerator()
    
    def generate_full_report(self, analysis_data: Dict, filename: str = None) -> str:
        """Generate comprehensive market research report"""
        try:
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"reports/market_research_report_{timestamp}.pdf"
            
            # Create PDF
            pdf = PDFReport("Market Research Analysis Report")
            pdf.add_page()
            
            # Executive Summary
            pdf.add_section_title("EXECUTIVE SUMMARY")
            executive_summary = analysis_data.get('executive_summary', 'No executive summary available.')
            pdf.add_paragraph(executive_summary)
            
            # Market Analysis
            if 'market_analysis' in analysis_data:
                market_data = analysis_data['market_analysis']
                
                pdf.add_section_title("MARKET ANALYSIS")
                pdf.add_paragraph(market_data.get('executive_summary', 'No market analysis summary available.'))
                
                pdf.add_bullet_points(market_data.get('market_trends', []), "Key Market Trends:")
                pdf.add_bullet_points(market_data.get('opportunities', []), "Market Opportunities:")
                pdf.add_bullet_points(market_data.get('threats', []), "Market Threats:")
                
                # Add market sentiment chart
                if 'market_sentiment' in analysis_data:
                    market_sentiment_chart = self.chart_generator.create_sentiment_chart(
                        analysis_data['market_sentiment'], "Market Sentiment Analysis"
                    )
                    if market_sentiment_chart:
                        pdf.add_chart(market_sentiment_chart)
            
            # Competitor Analysis
            if 'competitor_analyses' in analysis_data:
                pdf.add_page()
                pdf.add_section_title("COMPETITOR ANALYSIS")
                
                competitor_analyses = analysis_data['competitor_analyses']
                
                # Add competitor comparison chart
                comp_chart = self.chart_generator.create_competitor_comparison_chart(competitor_analyses)
                if comp_chart:
                    pdf.add_chart(comp_chart)
                
                # Add individual competitor analyses
                for comp in competitor_analyses:
                    comp_name = comp.get('competitor_name', 'Unknown Competitor')
                    pdf.add_bullet_points([comp.get('competitor_overview', 'No overview available')], 
                                        f"{comp_name} Overview:")
                    pdf.add_bullet_points(comp.get('strengths', []), "Strengths:")
                    pdf.add_bullet_points(comp.get('weaknesses', []), "Weaknesses:")
                    pdf.add_bullet_points(comp.get('competitive_threats', []), "Competitive Threats:")
                    pdf.ln(10)
            
            # Trend Summary
            if 'trend_summary' in analysis_data:
                pdf.add_page()
                pdf.add_section_title("TREND SUMMARY & STRATEGIC INSIGHTS")
                
                trend_data = analysis_data['trend_summary']
                
                # Add trend timeline chart
                trend_chart = self.chart_generator.create_trend_timeline_chart(trend_data)
                if trend_chart:
                    pdf.add_chart(trend_chart)
                
                pdf.add_bullet_points(trend_data.get('key_trends', []), "Key Trends:")
                pdf.add_bullet_points(trend_data.get('strategic_recommendations', []), "Strategic Recommendations:")
                pdf.add_bullet_points(trend_data.get('risk_factors', []), "Risk Factors:")
                
                # Future Outlook
                pdf.add_section_title("FUTURE OUTLOOK")
                pdf.add_paragraph(trend_data.get('future_outlook', 'No future outlook data available.'))
            
            # Methodology and Data Sources
            pdf.add_page()
            pdf.add_section_title("METHODOLOGY & DATA SOURCES")
            methodology_text = """
This market research report was generated using an automated AI-powered analysis system that combines:

• Web scraping and search using SerpAPI for real-time market data
• Natural Language Processing for content analysis
• Sentiment analysis using VADER and TextBlob algorithms
• AI-powered insights generation using OpenAI's language models
• Competitive intelligence gathering from multiple online sources

Data sources include search results, news articles, company information, and market reports 
available through public web sources. The analysis represents findings as of the report generation date.
            """
            pdf.add_paragraph(methodology_text.strip())
            
            # Save PDF
            pdf.output(filename)
            
            # Clean up chart files
            self._cleanup_chart_files()
            
            logger.info(f"Generated comprehensive report: {filename}")
            return filename
            
        except Exception as e:
            logger.error(f"Error generating full report: {str(e)}")
            return None
    
    def _cleanup_chart_files(self):
        """Clean up temporary chart files"""
        try:
            chart_dir = "charts"
            if os.path.exists(chart_dir):
                for file in os.listdir(chart_dir):
                    if file.endswith('.png'):
                        os.remove(os.path.join(chart_dir, file))
        except Exception as e:
            logger.error(f"Error cleaning up chart files: {str(e)}")
    
    def generate_quick_summary_report(self, analysis_data: Dict, filename: str = None) -> str:
        """Generate a quick summary report (2-3 pages)"""
        try:
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"reports/quick_summary_{timestamp}.pdf"
            
            pdf = PDFReport("Market Research Quick Summary")
            pdf.add_page()
            
            # Executive Summary
            pdf.add_section_title("EXECUTIVE SUMMARY")
            executive_summary = analysis_data.get('executive_summary', 'No executive summary available.')
            pdf.add_paragraph(executive_summary)
            
            # Key Findings
            pdf.add_section_title("KEY FINDINGS")
            
            if 'trend_summary' in analysis_data:
                trend_data = analysis_data['trend_summary']
                pdf.add_bullet_points(trend_data.get('key_trends', [])[:5], "Top Market Trends:")
                pdf.add_bullet_points(trend_data.get('strategic_recommendations', [])[:3], "Key Recommendations:")
            
            # Sentiment Overview
            if 'market_sentiment' in analysis_data:
                sentiment_chart = self.chart_generator.create_sentiment_chart(
                    analysis_data['market_sentiment'], "Market Sentiment"
                )
                if sentiment_chart:
                    pdf.add_chart(sentiment_chart)
            
            pdf.output(filename)
            self._cleanup_chart_files()
            
            logger.info(f"Generated quick summary report: {filename}")
            return filename
            
        except Exception as e:
            logger.error(f"Error generating quick summary report: {str(e)}")
            return None
