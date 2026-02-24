# main.py

import threading
import producer_file
import consumer_file


def run_producer():
    producer_file.start_producer()

# check
def run_consumer():
    consumer_file.start_consumer()


def main():
    print("Starting Event-Driven Status Tracker System...\n")

    # Create threads
    producer_thread = threading.Thread(target=run_producer)
    consumer_thread = threading.Thread(target=run_consumer)

    # Daemon threads (optional - stops when main exits)
    producer_thread.daemon = True
    consumer_thread.daemon = True

    # Start threads
    producer_thread.start()
    consumer_thread.start()

    # Keep main thread alive
    producer_thread.join()
    consumer_thread.join()


if __name__ == "__main__":
    main()