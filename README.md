# Real-Time IoMT Patient Monitoring Using Spark Structured Streaming

Seyedeh Rojan Razavi
Student ID: 101001141

## Overview

This project implements a real-time IoMT (Internet of Medical Things) patient monitoring pipeline using Apache Spark Structured Streaming.

Patient heart-rate measurements are streamed through a socket source, processed in real time using Spark Structured Streaming, and analyzed using 2-minute tumbling windows. The system generates a clinical alert whenever a patient's average heart rate exceeds 100 bpm for two consecutive windows.


## Dataset

Dataset file:

```text
patients_data_with_alerts.xlsx
```

The original dataset contains patient monitoring information. Since the dataset was not originally structured as a real-time stream, event timestamps were generated to simulate continuous patient monitoring.

The processed streaming dataset is stored in:

```text
data/stream_ready.csv
```

---

## Project Structure

```text
stream-processing-assignment
│
├── data
│   ├── input
│   │   └── patients_data_with_alerts.xlsx
│   └── stream_ready.csv
│
├── src
│   ├── prepare_dataset.py
│   ├── socket_sender.py
│   └── patient_streaming_job.py
│
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## Technologies Used

* Python
* PySpark
* Apache Spark Structured Streaming
* Docker
* Socket Streaming
* Pandas

---

## Docker Environment

Docker image used:

```text
jupyter/pyspark-notebook:spark-3.5.0
```

---

## Running the Project

### 1. Start Docker

```bash
docker compose up -d
```

### 2. Open Terminal 1

```bash
docker exec -it stream-spark bash
```

Run:

```bash
python src/socket_sender.py
```

### 3. Open Terminal 2

```bash
docker exec -it stream-spark bash
```

Run:

```bash
python src/patient_streaming_job.py
```

---

## Streaming Logic

The application performs the following steps:

1. Reads streaming patient data from a socket source.
2. Parses event time, patient ID, and heart rate values.
3. Applies watermarking to handle late-arriving data.
4. Computes average heart rate per patient using 2-minute tumbling windows.
5. Detects patients whose average heart rate exceeds 100 bpm in two consecutive windows.
6. Generates clinical alert messages.

---

## Windowing Strategy

A 2-minute tumbling window was selected because it provides fixed, non-overlapping monitoring intervals. This makes it easy to calculate average heart rates consistently and identify sustained abnormal conditions across consecutive monitoring periods.

---

## State Management

The application maintains a small in-memory state dictionary to track the previous high-heart-rate window for each patient.

This state is required to determine whether a patient's average heart rate exceeds 100 bpm across two consecutive windows. An alert is generated only when both the previous and current windows satisfy the alert condition.

---

## Alert Condition

A clinical alert is triggered when:

```text
Average Heart Rate > 100 bpm
for two consecutive 2-minute windows
```

---

## Alert Output Screenshot

The screenshot below shows the generated clinical alerts when a patient's average heart rate exceeded 100 bpm in two consecutive 2-minute windows.

![Alert Output](screenshots/alert_output.png)
