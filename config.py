import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration settings for the Market Research Agent"""
    
    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    SERPAPI_KEY = os.getenv("SERPAPI_KEY")
    
    # AI Provider Selection
    AI_PROVIDER = os.getenv("AI_PROVIDER", "groq")  # Default to groq, can be "openai" or "groq"
    
    # Email Configuration
    SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
    
    # Default Settings
    DEFAULT_SEARCH_RESULTS = 10
    MAX_COMPETITOR_ANALYSIS = 5
    SENTIMENT_THRESHOLD = 0.5
    
    # File Paths
    REPORTS_DIR = "reports"
    TEMP_DIR = "temp"
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        missing_keys = []
        
        # Check AI provider configuration
        if cls.AI_PROVIDER == "openai":
            if not cls.OPENAI_API_KEY:
                missing_keys.append("OPENAI_API_KEY")
        elif cls.AI_PROVIDER == "groq":
            if not cls.GROQ_API_KEY:
                missing_keys.append("GROQ_API_KEY")
        else:
            # If no specific provider, check if at least one AI key is available
            if not cls.OPENAI_API_KEY and not cls.GROQ_API_KEY:
                missing_keys.append("OPENAI_API_KEY or GROQ_API_KEY")
        
        if not cls.SERPAPI_KEY:
            missing_keys.append("SERPAPI_KEY")
            
        return missing_keys
