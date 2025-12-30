import sys
import os

# Add parent directory to path to allow importing execution module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from execution.instantly_api import verify_connection

def main():
    print("Verifying Instantly API connection...")
    success, message = verify_connection()
    if success:
        print("✅ SUCCESS: Connected to Instantly API.")
    else:
        print(f"❌ FAILED: {message}")
        print("Please ensure you have set INSTANTLY_API_KEY in your .env file.")

if __name__ == "__main__":
    main()
