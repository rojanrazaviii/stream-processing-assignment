import pandas as pd
from datetime import datetime, timedelta

# Read original dataset
df = pd.read_excel("data/patients_data_with_alerts.xlsx")

# Keep only required columns
df = df[["Patient Number", "Heart Rate (bpm)"]]

# Select first 50 patients
df = df.head(50)

rows = []

start_time = datetime(2026, 6, 12, 12, 0, 0)

for _, row in df.iterrows():

    patient_id = int(row["Patient Number"])
    base_hr = int(row["Heart Rate (bpm)"])

    # Generate 20 measurements per patient
    for i in range(20):

        event_time = start_time + timedelta(seconds=i * 30)

        heart_rate = max(
            40,
            min(
                180,
                base_hr + ((i % 5) - 2)
            )
        )

        rows.append([
            event_time,
            patient_id,
            heart_rate
        ])

stream_df = pd.DataFrame(
    rows,
    columns=[
        "event_time",
        "patient_id",
        "heart_rate"
    ]
)

stream_df.to_csv(
    "data/stream_ready.csv",
    index=False
)

print("Created data/stream_ready.csv")
print(stream_df.head())