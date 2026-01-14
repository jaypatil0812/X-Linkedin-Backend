"""
Shared utility functions for API calls, data storage, and time management
"""
import json
import time
import os
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import config


def make_api_request(url: str, params: Optional[Dict] = None, method: str = 'GET', json_body: Optional[Dict] = None) -> Optional[Dict]:
    """
    Make an API request to RapidAPI with retry logic
    
    Args:
        url: API endpoint URL
        params: Query parameters (for GET requests)
        method: HTTP method (GET, POST, etc.)
        json_body: JSON body (for POST requests)
    
    Returns:
        API response as dict or None if failed
    """
    headers = {
        'X-RapidAPI-Key': config.RAPIDAPI_KEY,
        'X-RapidAPI-Host': extract_host_from_url(url)
    }
    
    # Add Content-Type for POST requests
    if method == 'POST':
        headers['Content-Type'] = 'application/json'
    
    for attempt in range(config.MAX_RETRIES):
        try:
            if method == 'GET':
                response = requests.get(
                    url,
                    headers=headers,
                    params=params,
                    timeout=config.REQUEST_TIMEOUT
                )
            else:  # POST
                response = requests.post(
                    url,
                    headers=headers,
                    json=json_body or params,  # Use json_body if provided, else params
                    timeout=config.REQUEST_TIMEOUT
                )
            
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.RequestException as e:
            log_error(f"API request failed (attempt {attempt + 1}/{config.MAX_RETRIES}): {str(e)}")
            if attempt < config.MAX_RETRIES - 1:
                time.sleep(config.RETRY_DELAY * (attempt + 1))  # Exponential backoff
            else:
                log_error(f"All retry attempts failed for URL: {url}")
                return None
    
    return None


def extract_host_from_url(url: str) -> str:
    """Extract RapidAPI host from URL"""
    if 'twitter-api45' in url:
        return config.RAPIDAPI_HOST_TWITTER
    elif 'fresh-linkedin-profile-data' in url:
        return config.RAPIDAPI_HOST_LINKEDIN
    return ''


def rate_limit_check(last_run: Optional[str], interval: int) -> bool:
    """
    Check if enough time has passed since last run
    
    Args:
        last_run: ISO format timestamp of last run
        interval: Minimum seconds between runs
    
    Returns:
        True if can proceed, False if should wait
    """
    if not last_run:
        return True
    
    last_time = datetime.fromisoformat(last_run)
    time_since = (datetime.now() - last_time).total_seconds()
    
    return time_since >= interval


def calculate_time_since(timestamp: str) -> float:
    """
    Calculate hours since a timestamp
    
    Args:
        timestamp: ISO format timestamp
    
    Returns:
        Hours elapsed
    """
    past_time = datetime.fromisoformat(timestamp)
    delta = datetime.now() - past_time
    return delta.total_seconds() / 3600


def get_current_timestamp() -> str:
    """Get current timestamp in ISO format"""
    return datetime.now().isoformat()


def get_timestamp_hours_ago(hours: int) -> str:
    """Get timestamp from N hours ago in ISO format"""
    past_time = datetime.now() - timedelta(hours=hours)
    return past_time.isoformat()


def save_json(filepath: str, data: Any) -> bool:
    """
    Safely save data to JSON file with backup
    
    Args:
        filepath: Path to JSON file
        data: Data to save
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Create directory if doesn't exist
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        # Create backup if file exists
        if os.path.exists(filepath):
            backup_path = f"{filepath}.backup"
            try:
                with open(filepath, 'r') as f:
                    backup_data = f.read()
                with open(backup_path, 'w') as f:
                    f.write(backup_data)
            except Exception as e:
                log_error(f"Backup creation failed: {str(e)}")
        
        # Write new data
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        return True
        
    except Exception as e:
        log_error(f"Failed to save JSON to {filepath}: {str(e)}")
        return False


def load_json(filepath: str) -> Any:
    """
    Safely load data from JSON file
    
    Args:
        filepath: Path to JSON file
    
    Returns:
        Loaded data or empty list if file doesn't exist/is invalid
    """
    if not os.path.exists(filepath):
        return []
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        log_error(f"Invalid JSON in {filepath}: {str(e)}")
        # Try to restore from backup
        backup_path = f"{filepath}.backup"
        if os.path.exists(backup_path):
            try:
                with open(backup_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return []
    except Exception as e:
        log_error(f"Failed to load JSON from {filepath}: {str(e)}")
        return []


def log_error(message: str):
    """
    Log error message to file and console
    
    Args:
        message: Error message
    """
    timestamp = get_current_timestamp()
    log_message = f"[{timestamp}] {message}\n"
    
    # Print to console
    print(f"ERROR: {message}")
    
    # Write to log file
    try:
        os.makedirs(config.LOG_DIR, exist_ok=True)
        with open(config.ERROR_LOG, 'a', encoding='utf-8') as f:
            f.write(log_message)
    except Exception as e:
        print(f"Failed to write to log file: {str(e)}")


def log_info(message: str):
    """
    Log info message to console
    
    Args:
        message: Info message
    """
    timestamp = get_current_timestamp()
    print(f"[{timestamp}] {message}")
