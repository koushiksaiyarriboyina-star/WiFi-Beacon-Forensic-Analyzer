
import serial
import csv
import hashlib
from datetime import datetime

PORT = "COM11"
BAUD_RATE = 115200

session = datetime.now().strftime("%Y%m%d_%H%M%S")
CSV_FILE = f"beacon_evidence_{session}.csv"
HASH_FILE = f"evidence_hash_{session}.txt"

fields = [
    "Date and Time",
    "Record ID",
    "SSID",
    "BSSID",
    "Frame Type",
    "Frame Subtype",
    "RSSI",
    "Signal Classification",
    "Channel",
    "Security",
    "Frame Length",
    "Beacon Interval",
    "Timestamp",
    "Channel Status",
    "Interval Status",
    "Length Status",
    "Final Classification"
]

record = {}
count = 0

try:
    esp = serial.Serial(PORT, BAUD_RATE, timeout=1)
except serial.SerialException as error:
    print("Connection failed:", error)
    raise SystemExit(1)

print("====================================")
print("WIFI FORENSIC EVIDENCE LOGGER")
print("====================================")
print("ESP32-S3 connected successfully!")
print("Collecting forensic evidence...")
print("Press CTRL+C to stop collection.")
print("====================================")

try:
    with open(CSV_FILE, "w", newline="",
              encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        while True:

            line = esp.readline().decode(
                "utf-8", errors="replace").strip()

            if not line:
                continue

            print(line)

            if ":" in line:

                key, value = line.split(":", 1)
                key = key.strip()
                value = value.strip()

                if key == "Record ID":
                    record = {
                        "Date and Time":
                        datetime.now().astimezone().isoformat()
                    }

                if key in fields:
                    record[key] = value

                if key == "Final Classification":

                    if all(field in record for field in fields):
                        writer.writerow(record)
                        file.flush()

                        count += 1

                        print("Evidence saved:", count)
                    else:
                        print("Incomplete record skipped.")

                    record = {}

except KeyboardInterrupt:
    print("\nEvidence collection stopped.")

finally:
    esp.close()

# Generate SHA-256 integrity hash

sha256 = hashlib.sha256()

with open(CSV_FILE, "rb") as file:
    for block in iter(lambda: file.read(4096), b""):
        sha256.update(block)

digest = sha256.hexdigest()

with open(HASH_FILE, "w", encoding="utf-8") as file:
    file.write("FORENSIC EVIDENCE INTEGRITY\n")
    file.write(f"File: {CSV_FILE}\n")
    file.write(f"Records collected: {count}\n")
    file.write(f"SHA-256: {digest}\n")
    file.write(
        f"Generated: {datetime.now().astimezone().isoformat()}\n"
    )

print("\n====================================")
print("FORENSIC COLLECTION COMPLETED")
print("Total records:", count)
print("Evidence file:", CSV_FILE)
print("Hash file:", HASH_FILE)
print("SHA-256:", digest)
print("====================================")
