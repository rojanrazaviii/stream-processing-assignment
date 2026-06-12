from pyspark.sql import SparkSession
from pyspark.sql.functions import split, col, to_timestamp, window, avg

spark = SparkSession.builder \
    .appName("IoMTHealthMonitoring") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

raw_stream = spark.readStream \
    .format("socket") \
    .option("host", "localhost") \
    .option("port", 9999) \
    .load()

data = raw_stream.select(
    split(col("value"), ",").getItem(0).alias("event_time"),
    split(col("value"), ",").getItem(1).alias("patient_id"),
    split(col("value"), ",").getItem(2).cast("int").alias("heart_rate")
).withColumn(
    "event_time",
    to_timestamp(col("event_time"))
)

windowed_avg = data \
    .withWatermark("event_time", "2 minutes") \
    .groupBy(
        window(col("event_time"), "2 minutes"),
        col("patient_id")
    ) \
    .agg(
        avg("heart_rate").alias("avg_hr")
    )

high_windows = windowed_avg.filter(col("avg_hr") > 100)

previous_high_window = {}

def detect_consecutive_alerts(batch_df, batch_id):
    global previous_high_window

    rows = batch_df.collect()

    print(f"\n========== BATCH {batch_id} ==========")

    for row in rows:
        patient_id = row["patient_id"]
        window_start = row["window"]["start"]
        window_end = row["window"]["end"]
        avg_hr = row["avg_hr"]

        previous_end = previous_high_window.get(patient_id)

        if previous_end is not None and previous_end == window_start:
            print(
                f"CLINICAL ALERT: Patient {patient_id} had avg HR > 100 bpm "
                f"in two consecutive 2-minute windows. "
                f"Current window: {window_start} to {window_end}, "
                f"avg_hr={avg_hr:.2f}"
            )

        previous_high_window[patient_id] = window_end

query = high_windows.writeStream \
    .outputMode("update") \
    .foreachBatch(detect_consecutive_alerts) \
    .start()

query.awaitTermination()