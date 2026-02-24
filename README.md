# OpenAI Status Page Monitor (File-Based Event Streaming)

This project implements an **event-driven monitoring system** for tracking updates from the OpenAI Status Page using a **file-based queue architecture**.

Instead of Kafka, this version uses a local directory as an event queue, making it lightweight and dependency-free.

---

## 🚀 Architecture Overview

The system consists of three main components:

### 1️⃣ Producer Service (`producer_file.py`)
- Periodically fetches status from the OpenAI Status API (or mock data)
- Detects changes in status
- Creates timestamped JSON files inside a queue directory
- Each file represents a single event

### 2️⃣ Consumer Service (`consumer_file.py`)
- Continuously monitors the queue directory
- Processes files in chronological order
- Prints:
  - Overall status
  - Incidents
  - Affected services
  - Scheduled maintenances
- Deletes processed files (dequeue behavior)

### 3️⃣ Main Service (`main.py`)
- Runs both Producer and Consumer
- Uses Python threading
- Each service runs in its own thread

---

## 📂 Project Structure
project/
│
├── producer_file.py
├── consumer_file.py
├── main.py
├── requirements.txt
└── README.md


---

## ⚙️ How It Works

This system mimics an event-streaming pipeline:
OpenAI Status API
↓
Producer
↓
status_queue/ (File-Based Queue)
↓
Consumer
↓
Console Output


When the producer detects a status change:
- It writes a new JSON file to `status_queue/`
- The consumer reads it
- Processes it
- Deletes the file

This simulates real event-driven behavior without Kafka.

---

## 🧰 Prerequisites

- Python 3.7+
- Internet connection (for real API mode)

Install dependencies:


## 🧰 HOW TO RUN THIS APP

- STEP1: Activate Virtual Environment

```bash
.venv/Scripts/Activate.ps1
```
- STEP2: Install Dependencies

```bash
pip install -r requirements.txt
```
- STEP3: Command to run this APP

```bash
python main.py
```
