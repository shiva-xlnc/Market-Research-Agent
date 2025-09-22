#!/usr/bin/env python3
"""
Application runner with environment validation and setup
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    return True

def check_virtual_environment():
    """Check if running in virtual environment"""
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ Running in virtual environment")
        return True
    else:
        print("❌ Not running in virtual environment")
        print("   REQUIRED: Create and activate virtual environment first!")
        print("   Commands:")
        print("   python -m venv venv")
        print("   venv\\Scripts\\activate  # Windows")
        print("   source venv/bin/activate  # macOS/Linux")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit',
        'langchain',
        'groq',  # Added Groq support
        'beautifulsoup4',
        'requests',
        'google-search-results',
        'vaderSentiment',
        'fpdf2',
        'matplotlib',
        'plotly',
        'pandas'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("   Run: pip install -r requirements.txt")
        return False
    else:
        print("✅ All required packages are installed")
        return True

def check_environment_file():
    """Check if .env file exists and has required keys"""
    env_file = Path('.env')
    
    if not env_file.exists():
        print("⚠️  .env file not found")
        print("   Copy env_example.txt to .env and add your API keys")
        return False
    
    # Read .env file
    ai_keys = ['GROQ_API_KEY', 'OPENAI_API_KEY']  # Need at least one AI key
    required_keys = ['SERPAPI_KEY']  # Always required
    found_ai_key = False
    found_keys = []
    
    try:
        with open('.env', 'r') as f:
            content = f.read()
            
            # Check for AI keys (need at least one)
            for key in ai_keys:
                if f"{key}=" in content and not content.split(f"{key}=")[1].split('\n')[0].strip() in ['', 'your_api_key_here', 'your_openai_api_key_here', 'your_groq_api_key_here']:
                    found_ai_key = True
                    break
            
            # Check for other required keys
            for key in required_keys:
                if f"{key}=" in content and not content.split(f"{key}=")[1].split('\n')[0].strip() in ['', 'your_api_key_here', 'your_serpapi_key_here']:
                    found_keys.append(key)
        
        if found_ai_key and len(found_keys) == len(required_keys):
            print("✅ Environment file configured with API keys")
            return True
        else:
            missing = []
            if not found_ai_key:
                missing.append("GROQ_API_KEY or OPENAI_API_KEY")
            missing.extend(set(required_keys) - set(found_keys))
            print(f"⚠️  Missing or empty API keys in .env: {', '.join(missing)}")
            return False
            
    except Exception as e:
        print(f"❌ Error reading .env file: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    directories = ['reports', 'temp', 'charts']
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    
    print("✅ Created necessary directories")

def run_streamlit():
    """Run the Streamlit application"""
    try:
        print("🚀 Starting Streamlit application...")
        print("   Open your browser to: http://localhost:8501")
        print("   Press Ctrl+C to stop the application")
        print()
        
        # Run streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
        
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running Streamlit: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def main():
    """Main setup and run function"""
    print("🤖 Autonomous Market Research Agent - Setup & Run")
    print("=" * 60)
    print()
    
    # System checks
    print("🔍 System Checks:")
    print("-" * 20)
    
    python_ok = check_python_version()
    if not python_ok:
        return
    
    venv_ok = check_virtual_environment()
    deps_ok = check_dependencies()
    env_ok = check_environment_file()
    
    print()
    
    # Setup
    print("⚙️  Setup:")
    print("-" * 20)
    create_directories()
    print()
    
    # Check requirements
    if not venv_ok:
        print("❌ SETUP REQUIRED:")
        print("   Virtual environment is required for proper dependency management")
        print("   Please run these commands first:")
        print("   1. python -m venv venv")
        print("   2. venv\\Scripts\\activate  # Windows")
        print("      source venv/bin/activate  # macOS/Linux")
        print("   3. pip install -r requirements.txt")
        print("   4. python run_app.py")
        return
    
    if not deps_ok:
        print("❌ Dependencies Missing:")
        print("   Install required packages with:")
        print("   pip install -r requirements.txt")
        print("   (Make sure your virtual environment is activated)")
        return
    
    if not env_ok:
        print("⚠️  Configuration Warning:")
        print("   Some features may not work without API keys")
        print("   You can still run the application to see the interface")
        print()
        
        response = input("Continue anyway? (y/n): ").lower().strip()
        if response not in ['y', 'yes']:
            print("Setup cancelled. Please configure your API keys first.")
            return
    
    # Run application
    print("🚀 Launching Application:")
    print("-" * 30)
    run_streamlit()

if __name__ == "__main__":
    main()
