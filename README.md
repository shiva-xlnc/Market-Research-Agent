# 🤖 Autonomous Market Research Agent

An AI-powered system that performs comprehensive market research, competitor analysis, trend summaries, and sentiment analysis with automated report generation and email delivery.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.29%2B-red)](https://streamlit.io)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-green)](https://openai.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🚀 Features

### Core Capabilities

- **🔍 Market Research**: Real-time web scraping and data collection using SerpAPI
- **🏢 Competitor Analysis**: Comprehensive competitor intelligence gathering
- **📈 Trend Analysis**: AI-powered trend identification and market insights
- **💭 Sentiment Analysis**: Multi-model sentiment analysis using VADER and TextBlob
- **📊 Report Generation**: Professional PDF reports with charts and visualizations
- **📧 Email Automation**: Automated email delivery with customizable templates
- **🌐 Web Interface**: Beautiful Streamlit-based user interface

### Technologies Used

- **Python**: Core programming language
- **LangChain**: AI framework for intelligent analysis
- **Groq AI (Llama3-70B)**: High-performance AI analysis (FREE!)
- **OpenAI GPT-3.5**: Alternative AI provider
- **SerpAPI**: Real-time search and web scraping
- **BeautifulSoup**: Web content extraction
- **VADER Sentiment**: Sentiment analysis engine
- **FPDF**: PDF report generation
- **Streamlit**: Interactive web interface
- **Plotly**: Interactive charts and visualizations
- **Matplotlib/Seaborn**: Static chart generation

## 📋 Prerequisites

Before running the application, ensure you have:

1. **Python 3.8+** installed
2. **API Keys** for:
   - **Groq API (recommended & free)** OR OpenAI API
   - SerpAPI (required)
   - Email configuration (optional, for email features)

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/market-research-agent.git
cd market-research-agent
```

### 2. Create and Activate Virtual Environment

**⚠️ Important: Always create a virtual environment before installing dependencies!**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate

# Verify activation (you should see (venv) in your prompt)
```

### 3. Install Dependencies

```bash
# Make sure your virtual environment is activated first!
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the project root:

```env
# Required API Keys - Choose one AI provider
GROQ_API_KEY=your_groq_api_key_here  # FREE and FAST!
# OPENAI_API_KEY=your_openai_api_key_here  # Alternative option
SERPAPI_KEY=your_serpapi_key_here

# AI Provider Selection (optional - auto-detects)
AI_PROVIDER=groq  # Options: "groq" (free) or "openai"

# Optional Email Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password_here
```

#### Getting API Keys

**🚀 Groq API Key (RECOMMENDED - FREE!):**

1. Visit [Groq Console](https://console.groq.com/)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. **Benefits**: Fast inference, free tier, excellent performance

**OpenAI API Key (Alternative):**

1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Create an account or sign in
3. Navigate to API Keys section
4. Create a new secret key
5. **Note**: Requires paid credits

**SerpAPI Key:**

1. Visit [SerpAPI](https://serpapi.com/)
2. Sign up for a free account
3. Get your API key from the dashboard
4. Free tier includes 100 searches/month

**Email Setup (Optional):**

- For Gmail: Use App Passwords instead of your regular password
- Enable 2-factor authentication and generate an app password

## 🎯 Quick Start

### 1. Set Up Environment (First Time Only)

```bash
# Clone and navigate to project
git clone https://github.com/yourusername/market-research-agent.git
cd market-research-agent

# Create and activate virtual environment
python -m venv venv

# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up your API keys in .env file (see Installation section)
```

### 2. Start the Web Interface

```bash
# Make sure virtual environment is activated (you should see (venv) in prompt)
streamlit run app.py
```

### 3. Access the Application

Open your browser and navigate to `http://localhost:8501`

### 4. Run Your First Analysis

1. Enter an industry (e.g., "Artificial Intelligence")
2. Add relevant keywords (e.g., "machine learning, automation, trends")
3. Optionally add competitors (e.g., "OpenAI, Google, Microsoft")
4. Click "Start Analysis"

## 📖 Usage Guide

### Web Interface

The Streamlit interface provides an intuitive way to:

1. **Configure Analysis Parameters**

   - Industry/Market selection
   - Research keywords
   - Competitor list
   - Email recipients

2. **Run Comprehensive Analysis**

   - Market trend analysis
   - Competitor intelligence
   - Sentiment analysis
   - AI-powered insights

3. **View Results**

   - Interactive charts and visualizations
   - Detailed analysis tabs
   - Executive summary
   - Download PDF reports

4. **Quick Analysis**
   - Fast searches for specific queries
   - News analysis
   - Competitor quick-checks

### Programmatic Usage

You can also use the agent programmatically:

```python
import asyncio
from market_research_agent import MarketResearchAgent

async def run_research():
    agent = MarketResearchAgent()

    results = await agent.conduct_market_research(
        industry="Artificial Intelligence",
        keywords=["machine learning", "automation", "trends"],
        competitors=["OpenAI", "Google", "Microsoft"],
        email_recipients=["recipient@example.com"]
    )

    print("Analysis completed!")
    return results

# Run the analysis
results = asyncio.run(run_research())
```

### Quick Analysis

For rapid insights:

```python
from market_research_agent import MarketResearchAgent

agent = MarketResearchAgent()

# Quick market search
results = agent.quick_analysis(
    query="AI market trends 2024",
    search_type="general",
    include_sentiment=True
)

# Quick competitor check
competitor_info = agent.quick_analysis(
    query="OpenAI",
    search_type="competitor"
)
```

## 📊 Output Examples

### Generated Reports Include:

- **Executive Summary**: AI-generated overview of key findings
- **Market Analysis**: Trends, opportunities, and threats
- **Competitor Analysis**: Strengths, weaknesses, and positioning
- **Sentiment Analysis**: Market sentiment with visualizations
- **Strategic Recommendations**: Actionable insights
- **Charts and Visualizations**: Professional charts and graphs

### Sample Output Structure:

```json
{
  "industry": "Artificial Intelligence",
  "executive_summary": "The AI market shows strong growth...",
  "market_analysis": {
    "market_trends": ["Trend 1", "Trend 2"],
    "opportunities": ["Opportunity 1", "Opportunity 2"],
    "threats": ["Threat 1", "Threat 2"]
  },
  "competitor_analyses": [...],
  "trend_summary": {...},
  "market_sentiment": {...},
  "report_path": "reports/market_research_report_20240115_143022.pdf"
}
```

## 🏗️ Architecture

### System Components

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Interface │    │  Market Research │    │   AI Analyzer   │
│   (Streamlit)   │────│     Agent        │────│  (LangChain)    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                               │
         ┌─────────────────────┼─────────────────────┐
         │                     │                     │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Web Scraper    │    │   Sentiment     │    │    Report       │
│  (SerpAPI)      │    │   Analyzer      │    │   Generator     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
                                               ┌─────────────────┐
                                               │  Email Sender   │
                                               │   (SMTP)        │
                                               └─────────────────┘
```

### Data Flow

1. **Input**: User specifies industry, keywords, competitors
2. **Data Collection**: SerpAPI searches, web scraping with BeautifulSoup
3. **Analysis**: AI processing with OpenAI, sentiment analysis with VADER
4. **Insights**: LangChain orchestrates comprehensive analysis
5. **Visualization**: Charts created with Matplotlib/Plotly
6. **Output**: PDF reports generated, emails sent automatically

## ⚙️ Configuration

### Environment Variables

| Variable         | Required | Description                                     |
| ---------------- | -------- | ----------------------------------------------- |
| `OPENAI_API_KEY` | Yes      | OpenAI API key for AI analysis                  |
| `SERPAPI_KEY`    | Yes      | SerpAPI key for web searching                   |
| `SMTP_SERVER`    | No       | SMTP server for email (default: smtp.gmail.com) |
| `SMTP_PORT`      | No       | SMTP port (default: 587)                        |
| `EMAIL_ADDRESS`  | No       | Sender email address                            |
| `EMAIL_PASSWORD` | No       | Email password/app password                     |

### Customization Options

**Analysis Parameters:**

```python
Config.DEFAULT_SEARCH_RESULTS = 10  # Number of search results
Config.MAX_COMPETITOR_ANALYSIS = 5   # Max competitors to analyze
Config.SENTIMENT_THRESHOLD = 0.5     # Sentiment classification threshold
```

**File Paths:**

```python
Config.REPORTS_DIR = "reports"       # Output directory for reports
Config.TEMP_DIR = "temp"            # Temporary files directory
```

## 🔧 Advanced Features

### Custom Analysis Workflows

Create custom analysis workflows:

```python
from market_research_agent import MarketResearchAgent

class CustomAnalyzer(MarketResearchAgent):
    async def custom_workflow(self, params):
        # Custom data collection
        data = await self._collect_custom_data(params)

        # Custom analysis
        insights = self.ai_analyzer.custom_analysis(data)

        # Custom reporting
        report = self.report_generator.custom_report(insights)

        return report
```

### Batch Processing

Process multiple industries at once:

```python
async def batch_analysis(industries):
    agent = MarketResearchAgent()
    results = []

    for industry in industries:
        result = await agent.conduct_market_research(
            industry=industry,
            keywords=get_keywords_for_industry(industry)
        )
        results.append(result)

    return results
```

### API Integration

Expose functionality via REST API:

```python
from fastapi import FastAPI
from market_research_agent import MarketResearchAgent

app = FastAPI()
agent = MarketResearchAgent()

@app.post("/analyze")
async def analyze_market(request: AnalysisRequest):
    return await agent.conduct_market_research(
        industry=request.industry,
        keywords=request.keywords
    )
```

## 🐛 Troubleshooting

### Common Issues

**1. API Key Errors**

```
Error: OpenAI API key not found
Solution: Check your .env file and ensure OPENAI_API_KEY is set
```

**2. SerpAPI Limit Exceeded**

```
Error: SerpAPI monthly limit exceeded
Solution: Upgrade your SerpAPI plan or wait for monthly reset
```

**3. Email Delivery Issues**

```
Error: Authentication failed
Solution: Use app passwords for Gmail, check SMTP settings
```

**4. Memory Issues with Large Analyses**

```
Error: Out of memory
Solution: Reduce number of competitors or use batch processing
```

### Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Performance Optimization

- **Reduce API calls**: Limit search results and competitors
- **Caching**: Implement result caching for repeated analyses
- **Async processing**: Use concurrent analysis for multiple competitors
- **Batch operations**: Group related API calls

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature-name`
3. **Make your changes**: Follow the coding standards
4. **Add tests**: Ensure your changes are tested
5. **Submit a pull request**: Describe your changes clearly

### Development Setup

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Run linting
flake8 .

# Format code
black .
```

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI** for providing powerful language models
- **SerpAPI** for real-time search capabilities
- **Streamlit** for the excellent web framework
- **LangChain** for AI orchestration tools
- **VADER Sentiment** for sentiment analysis

## 📞 Support

- **Documentation**: Check this README and inline code comments
- **Issues**: Create GitHub issues for bugs or feature requests
- **Discussions**: Use GitHub Discussions for questions and ideas

---

**Built with ❤️ for the AI and market research community**

_This project demonstrates the power of combining multiple AI technologies to create practical, real-world solutions for business intelligence and market research._
