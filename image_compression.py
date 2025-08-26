import cv2
import os

# Take image path from user
input_path = input("Enter the image file path: ").strip()

# Check if file exists
if not os.path.isfile(input_path):
    print("File not found!")
    exit()

# Read image
img = cv2.imread(input_path)
if img is None:
    print("Could not read the image file!")
    exit()

# Output file path (same folder, with compressed_ prefix)
folder, filename = os.path.split(input_path)
name, ext = os.path.splitext(filename)
output_path = os.path.join(folder, f"compressed_{name}.jpg")

# Compress and save (JPEG quality = 50)
cv2.imwrite(output_path, img, [cv2.IMWRITE_JPEG_QUALITY, 50])

# Show size difference
original_size = os.path.getsize(input_path) / 1024
compressed_size = os.path.getsize(output_path) / 1024
print(f"✅ {filename} compressed: {original_size:.1f} KB → {compressed_size:.1f} KB")
print(f"📂 Saved as: {output_path}")
