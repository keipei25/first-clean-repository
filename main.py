import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read configuration
app_name = os.getenv("APP_NAME")
api_key = os.getenv("API_KEY")

# Check required variables
if not app_name or not api_key:
    print("Error: Missing required environment variables.")
    print("Please check your .env file.")
    exit(1)

# Display configuration
print(f"Application Name: {app_name}")
print(f"API_KEY loaded: {bool(api_key)}")