import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("beacon_evidence_20261205_215456.csv")

os.makedirs("Analysis_Graphs", exist_ok=True)

print("====================================")
print("WIFI FORENSIC EVIDENCE ANALYSIS")
print("====================================")
print("Total Evidence Records:", len(df))

# Graph 1: RSSI Signal Strength
rssi = pd.to_numeric(
    df["RSSI"].astype(str).str.extract(
        r"(-?\d+)"
    )[0], errors="coerce"
)

plt.figure(figsize=(10, 5))
plt.plot(df["Record ID"], rssi, color="blue")
plt.title("RSSI Signal Strength Analysis")
plt.xlabel("Evidence Record ID")
plt.ylabel("RSSI (dBm)")
plt.grid(True)
plt.tight_layout()
plt.savefig("Analysis_Graphs/01_RSSI.png", dpi=300)
plt.close()

# Graph 2: Classification
plt.figure(figsize=(8, 5))
df["Final Classification"].value_counts().plot(
    kind="bar", color="orange"
)
plt.title("Beacon Frame Classification")
plt.xlabel("Classification")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("Analysis_Graphs/02_Classification.png", dpi=300)
plt.close()

# Graph 3: Channel Distribution
plt.figure(figsize=(8, 5))
df["Channel"].value_counts().sort_index().plot(
    kind="bar", color="green"
)
plt.title("Wi-Fi Channel Distribution")
plt.xlabel("Channel")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig("Analysis_Graphs/03_Channels.png", dpi=300)
plt.close()

# Graph 4: Security Protocol
plt.figure(figsize=(8, 6))
df["Security"].value_counts().plot(
    kind="pie", autopct="%1.1f%%"
)
plt.title("Wi-Fi Security Protocol Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("Analysis_Graphs/04_Security.png", dpi=300)
plt.close()

# Graph 5: Frame Length
length = pd.to_numeric(
    df["Frame Length"].astype(str).str.extract(
        r"(\d+)"
    )[0], errors="coerce"
)

plt.figure(figsize=(10, 5))
plt.plot(df["Record ID"], length, color="purple")
plt.title("Beacon Frame Length Analysis")
plt.xlabel("Evidence Record ID")
plt.ylabel("Frame Length (Bytes)")
plt.grid(True)
plt.tight_layout()
plt.savefig("Analysis_Graphs/05_Frame_Length.png", dpi=300)
plt.close()

# Statistical Summary
summary = (
    f"Total Records: {len(df)}\n"
    f"Average RSSI: {rssi.mean():.2f} dBm\n"
    f"Minimum RSSI: {rssi.min()} dBm\n"
    f"Maximum RSSI: {rssi.max()} dBm\n\n"
    f"Classification Summary:\n"
    f"{df['Final Classification'].value_counts()}\n\n"
    f"Channel Distribution:\n"
    f"{df['Channel'].value_counts()}\n\n"
    f"Security Distribution:\n"
    f"{df['Security'].value_counts()}\n"
)

with open("Analysis_Graphs/Statistical_Summary.txt",
          "w", encoding="utf-8") as f:
    f.write(summary)

print(summary)
print("====================================")
print("ANALYSIS COMPLETED SUCCESSFULLY")
print("All five graphs have been saved.")
print("Folder: Analysis_Graphs")
print("====================================")