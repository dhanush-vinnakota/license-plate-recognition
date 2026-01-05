import cv2
import easyocr
import matplotlib.pyplot as plt
import csv

# Read image
image = cv2.imread("/Users/dhanush/Documents/car.jpg")

if image is None:
    print("Error: Image not found!")
    exit()

# Convert BGR to RGB
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Image height and width
h, w, _ = image_rgb.shape

# Initialize EasyOCR
reader = easyocr.Reader(['en'])
results = reader.readtext(image_rgb)
csv_data = []


best_box = None
max_area = 0

for detection in results:
    bbox, text, confidence = detection

    (top_left, top_right, bottom_right, bottom_left) = bbox
    x1, y1 = map(int, top_left)
    x2, y2 = map(int, bottom_right)

    box_width = x2 - x1
    box_height = y2 - y1
    area = box_width * box_height
    aspect_ratio = box_width / box_height

    if (
        y1 > h * 0.55 and
        aspect_ratio > 3 and
        box_width > 200
    ):
        if area > max_area:
            max_area = area
            best_box = (x1, y1, x2, y2)
            csv_data = [["/Users/dhanush/Documents/car.jpg", text, confidence]]

if best_box is not None:
    x1, y1, x2, y2 = best_box
    cv2.rectangle(image_rgb, (x1, y1), (x2, y2), (0, 255, 0), 3)

#  result
with open("plates.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["image_name", "license_plate", "confidence"])
    writer.writerows(csv_data)

plt.figure(figsize=(10, 6))
plt.imshow(image_rgb)
plt.axis("off")
plt.show()
