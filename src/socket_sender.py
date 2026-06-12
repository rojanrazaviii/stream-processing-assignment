import socket
import time
import pandas as pd

HOST = "localhost"
PORT = 9999
SOURCE_FILE = "data/stream_ready.csv"

df = pd.read_csv(SOURCE_FILE)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"Socket sender is listening on {HOST}:{PORT}")
print("Waiting for Spark to connect...")

conn, addr = server.accept()
print("Spark connected:", addr)

for _, row in df.iterrows():
    message = f"{row['event_time']},{row['patient_id']},{row['heart_rate']}"
    conn.send((message + "\n").encode("utf-8"))
    print("Sent:", message)
    time.sleep(0.2)

conn.close()
server.close()
print("Finished sending stream data.")