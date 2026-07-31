from ultralytics import YOLO
from collections import Counter
import cv2

# Load model
model = YOLO("yolov8n.pt")

# Load image
image = cv2.imread("images/input.png")

if image is None:
    print("Error: Image not found!")
    exit()

# ---------- Detection 1 (More detections) ----------
results_low = model(image, conf=0.25, verbose=False)
output_low = results_low[0].plot()
cv2.imwrite("output/detected_output_conf025.jpg", output_low)

# ---------- Detection 2 (Cleaner detections) ----------
results_high = model(image, conf=0.50, verbose=False)
output_high = results_high[0].plot()
cv2.imwrite("output/detected_output_conf050.jpg", output_high)

# ---------- Detection Summary ----------
counter = Counter()

for box in results_high[0].boxes:
    cls = int(box.cls[0])
    counter[model.names[cls]] += 1

print("\n===== Detection Summary =====")

total = 0
for name, count in sorted(counter.items()):
    print(f"{name.capitalize():<12}: {count}")
    total += count

print("-" * 30)
print(f"Total Objects: {total}")

# Display both outputs
cv2.imshow("Detection (conf=0.25)", output_low)
cv2.imshow("Detection (conf=0.50)", output_high)

cv2.waitKey(0)
cv2.destroyAllWindows()