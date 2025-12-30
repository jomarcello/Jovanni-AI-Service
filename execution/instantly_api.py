import os
import requests
import json
import json

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

API_KEY = os.getenv("INSTANTLY_API_KEY")
BASE_URL = "https://api.instantly.ai/api/v2"

def _get_headers():
    if not API_KEY:
        raise ValueError("INSTANTLY_API_KEY not found in .env")
    return {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

def verify_connection():
    """
    Verifies connection to Instantly API by listing campaigns (limit 1).
    """
    try:
        url = f"{BASE_URL}/campaigns"
        response = requests.get(url, headers=_get_headers(), params={"limit": 1})
        response.raise_for_status()
        return True, "Connection successful"
    except Exception as e:
        return False, str(e)

def list_campaigns(limit=10, skip=0):
    """
    Lists all campaigns.
    """
    url = f"{BASE_URL}/campaigns"
    params = {"limit": limit, "skip": skip}
    response = requests.get(url, headers=_get_headers(), params=params)
    response.raise_for_status()
    return response.json()

def create_campaign(name, accounts=None, schedule=None):
    """
    Creates a new campaign.
    Args:
        name (str): The name of the campaign.
        accounts (list): List of email account IDs to use.
        schedule (dict): Schedule configuration.
    """
    url = f"{BASE_URL}/campaigns"
    payload = {
        "name": name
        # Add accounts and schedule if provided and format permits in v2
    }
    response = requests.post(url, headers=_get_headers(), json=payload)
    response.raise_for_status()
    return response.json()

def get_analytics(campaign_id, start_date=None, end_date=None):
    """
    Gets analytics for a campaign.
    """
    url = f"{BASE_URL}/campaigns/{campaign_id}/analytics"
    params = {}
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
        
    response = requests.get(url, headers=_get_headers(), params=params)
    response.raise_for_status()
    return response.json()

def update_campaign_status(campaign_id, action):
    """
    Updates campaign status.
    Action: 'activate' | 'pause'
    """
    if action not in ['activate', 'pause']:
        raise ValueError("Action must be 'activate' or 'pause'")
        
    url = f"{BASE_URL}/campaigns/{campaign_id}/{action}"
    response = requests.post(url, headers=_get_headers())
    response.raise_for_status()
    return response.json()

def add_leads(campaign_id, leads):
    """
    Adds leads to a campaign.
    leads: list of dicts, e.g. [{"email": "test@example.com", "first_name": "Test"}]
    """
    url = f"{BASE_URL}/leads"
    payload = {
        "campaign_id": campaign_id,
        "leads": leads,
        "skip_if_exists": True
    }
    response = requests.post(url, headers=_get_headers(), json=payload)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    # Test block
    try:
        success, message = verify_connection()
        print(f"Connection verification: {success} - {message}")
    except Exception as e:
        print(f"Error: {e}")
