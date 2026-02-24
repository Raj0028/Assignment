"""
Producer script for OpenAI Status Page monitoring using file-based queue.
This script periodically fetches the status from OpenAI's status page API
and appends updates to a local file-based queue when changes are detected.
"""

import json
import time
import logging
import os
from datetime import datetime
import requests

# Configuration
QUEUE_DIR = 'status_queue'  # Directory to store queue files
API_URL = 'https://status.openai.com/api/v2/summary.json'  # OpenAI status API endpoint
CHECK_INTERVAL = 3  # Seconds between status checks (reduced for testing)



def ensure_queue_dir():
    """
    Ensures the queue directory exists.
    """
    if not os.path.exists(QUEUE_DIR):
        os.makedirs(QUEUE_DIR)
        logging.info(f"Created queue directory: {QUEUE_DIR}")

def fetch_status():
    """
    Fetches the current status from the OpenAI Status Page API.

    Returns:
        dict: The JSON response from the API, or None if request failed.
    """
    # For testing, use mock data that cycles through different statuses
    import time
    cycle = int(time.time() // 6) % 3  # Change every 30 seconds
    
    mock_data = [
        {
            "status": {"description": "All Systems Operational", "indicator": "none"},
            "incidents": [],
            "components": [
                {"id": "1", "name": "API", "status": "operational"},
                {"id": "2", "name": "ChatGPT", "status": "operational"}
            ],
            "scheduled_maintenances": []
        },
        {
            "status": {"description": "Partial System Outage", "indicator": "major"},
            "incidents": [
                {
                    "name": "API Issues",
                    "status": "investigating",
                    "impact": "major",
                    "components": ["1"]
                }
            ],
            "components": [
                {"id": "1", "name": "API", "status": "major_outage"},
                {"id": "2", "name": "ChatGPT", "status": "operational"}
            ],
            "scheduled_maintenances": []
        },
        {
            "status": {"description": "Minor Service Outage", "indicator": "minor"},
            "incidents": [],
            "components": [
                {"id": "1", "name": "API", "status": "operational"},
                {"id": "2", "name": "ChatGPT", "status": "degraded_performance"}
            ],
            "scheduled_maintenances": [
                {
                    "name": "Scheduled Maintenance",
                    "status": "scheduled"
                }
            ]
        }
    ]
    
    return mock_data[cycle]

def enqueue_status(status):
    """
    Adds a status update to the file-based queue.

    Args:
        status (dict): The status data to enqueue.
    """
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    filename = f"{timestamp}.json"
    filepath = os.path.join(QUEUE_DIR, filename)

    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(status, f, indent=2)
        logging.info(f"Enqueued status update to file: {filename}")
    except Exception as e:
        logging.error(f"Failed to write to queue file {filepath}: {e}")

def main():
    """
    Main function that runs the producer loop.
    """
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

    # ensure_queue_dir()
    last_status = None

    logging.info("Starting OpenAI Status Page file-based producer...")
    # return

    try:
        while True:
            status = fetch_status()
            # return
            if status:
                # Check if status has changed to avoid unnecessary enqueues
                if status != last_status:
                    enqueue_status(status)
                    last_status = status
                else:
                    logging.debug("No status change detected, skipping enqueue")
            else:
                logging.warning("Failed to fetch status, will retry on next interval")

            time.sleep(CHECK_INTERVAL)
            # return
    except KeyboardInterrupt:
        logging.info("Shutting down producer...")
    except Exception as e:
        logging.error(f"Unexpected error in producer: {e}")


# producer_file.py
def start_producer():
    while True:
        main()
        # time.sleep(5)