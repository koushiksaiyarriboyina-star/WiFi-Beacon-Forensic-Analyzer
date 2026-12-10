import matplotlib.pyplot as plt
import numpy as np
import os
from sklearn.metrics import ConfusionMatrixDisplay

folder = "ML_Performance_Graphs"
os.makedirs(folder, exist_ok=True)

# 1. Confusion Matrix
cm = np.array([[32, 0], [0, 30]])

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Anomaly", "Normal"]
)

disp.plot(cmap="Blues")
plt.title("Wi-Fi Beacon Confusion Matrix")
plt.tight_layout()
plt.savefig(folder + "/01_Confusion_Matrix.png", dpi=300)
plt.close()

# 2. Model Accuracy
plt.figure(figsize=(7, 5))
plt.bar(["Accuracy"], [100], color="green", width=0.4)
plt.ylim(0, 110)
plt.ylabel("Accuracy (%)")
plt.title("Machine Learning Model Accuracy")
plt.text(0, 101, "100%", ha="center")
plt.tight_layout()
plt.savefig(folder + "/02_Model_Accuracy.png", dpi=300)
plt.close()

# 3. Performance Metrics
metrics = ["Precision", "Recall", "F1-Score"]
values = [100, 100, 100]

plt.figure(figsize=(8, 5))
plt.bar(metrics, values, color=["blue", "green", "orange"])
plt.ylim(0, 110)
plt.ylabel("Performance (%)")
plt.title("Machine Learning Performance Metrics")

for i, value in enumerate(values):
    plt.text(i, value + 1, str(value) + "%", ha="center")

plt.tight_layout()
plt.savefig(folder + "/03_Performance_Metrics.png", dpi=300)
plt.close()

# 4. Evidence Classification Distribution
plt.figure(figsize=(7, 7))
plt.pie(
    [100, 104],
    labels=["Normal", "Anomaly Indicator"],
    autopct="%1.2f%%",
    colors=["green", "orange"],
    startangle=90
)
plt.title("Wi-Fi Beacon Evidence Classification")
plt.tight_layout()
plt.savefig(folder + "/04_Classification_Distribution.png", dpi=300)
plt.close()

print("=" * 50)
print("ML PERFORMANCE ANALYSIS COMPLETED")
print("All four graphs saved successfully.")
print("Folder:", folder)
print("=" * 50)