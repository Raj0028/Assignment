"""
Consumer script for OpenAI Status Page monitoring using file-based queue.
This script continuously monitors a local file-based queue for status updates,
processes each event, and prints the affected products/services and status messages.
"""

import json
import logging
import os
import time
from datetime import datetime

# Configuration
QUEUE_DIR = 'status_queue'  # Directory containing queue files
POLL_INTERVAL = 2  # Seconds between queue checks (reduced for testing)

def ensure_queue_dir():
    """
    Ensures the queue directory exists.
    """
    if not os.path.exists(QUEUE_DIR):
        os.makedirs(QUEUE_DIR)
        logging.info(f"Created queue directory: {QUEUE_DIR}")

def get_queue_files():
    """
    Gets a sorted list of queue files.

    Returns:
        list: Sorted list of filenames in the queue directory.
    """
    try:
        files = [f for f in os.listdir(QUEUE_DIR) if f.endswith('.json')]
        files.sort()  # Sort by timestamp for processing order
        return files
    except Exception as e:
        logging.error(f"Failed to list queue files: {e}")
        return []

def process_status_file(filepath):
    """
    Processes a single status file and prints the information.

    Args:
        filepath (str): Path to the status file to process.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Print overall status
        status_info = data.get('status', {})
        overall_status = status_info.get('description', 'Unknown')
        indicator = status_info.get('indicator', 'unknown')
        print(f"\n--- OpenAI Status Update ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')}) ---")
        print(f"Overall Status: {overall_status} (Indicator: {indicator})")

        # Print latest incident if any
        incidents = data.get('incidents', [])
        if incidents:
            # Assuming incidents are sorted by most recent first
            latest_incident = incidents[0]
            incident_name = latest_incident.get('name', 'Unknown Incident')
            incident_status = latest_incident.get('status', 'Unknown')
            incident_impact = latest_incident.get('impact', 'Unknown')
            print(f"Latest Incident: {incident_name}")
            print(f"  Status: {incident_status}")
            print(f"  Impact: {incident_impact}")
            # Print affected components from incident
            affected_components = latest_incident.get('components', [])
            if affected_components:
                print("  Affected Components:")
                components = data.get('components', [])
                for comp_id in affected_components:
                    comp = next((c for c in components if c.get('id') == comp_id), None)
                    if comp:
                        print(f"    - {comp.get('name', 'Unknown')}: {comp.get('status', 'Unknown')}")
        else:
            print("No active incidents.")

        # Print affected services (components not operational)
        components = data.get('components', [])
        affected_services = [
            comp for comp in components
            if comp.get('status', 'operational') != 'operational'
        ]

        if affected_services:
            print("Affected Services:")
            for service in affected_services:
                name = service.get('name', 'Unknown Service')
                status = service.get('status', 'Unknown')
                description = service.get('description', 'No description')
                print(f"  - {name}: {status}")
                if description and description != 'No description':
                    print(f"    Description: {description}")
        else:
            print("All services are operational.")

        # Print scheduled maintenances if any
        maintenances = data.get('scheduled_maintenances', [])
        if maintenances:
            print("Scheduled Maintenances:")
            for maint in maintenances:
                maint_name = maint.get('name', 'Unknown Maintenance')
                maint_status = maint.get('status', 'Unknown')
                print(f"  - {maint_name}: {maint_status}")

        print("-" * 50)

    except json.JSONDecodeError as e:
        logging.error(f"Failed to parse JSON in file {filepath}: {e}")
    except Exception as e:
        logging.error(f"Error processing file {filepath}: {e}")

def process_queue():
    """
    Processes all files in the queue.
    """
    files = get_queue_files()
    if not files:
        return

    logging.info(f"Processing {len(files)} queue files")

    for filename in files:
        filepath = os.path.join(QUEUE_DIR, filename)
        process_status_file(filepath)

        # Delete the file after processing
        try:
            os.remove(filepath)
            logging.debug(f"Deleted processed file: {filename}")
        except Exception as e:
            logging.error(f"Failed to delete file {filepath}: {e}")

def main():
    """
    Main function that runs the consumer loop.
    """
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

    # ensure_queue_dir()

    logging.info("Starting OpenAI Status Page file-based consumer...")

    try:
        while True:
            process_queue()
            time.sleep(POLL_INTERVAL)
    except KeyboardInterrupt:
        logging.info("Shutting down consumer...")
    except Exception as e:
        logging.error(f"Unexpected error in consumer: {e}")

# if __name__ == "__main__":
#     main()

# consumer_file.py
def start_consumer():
    while True:
        main()
        # time.sleep(3)