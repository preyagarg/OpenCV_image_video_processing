import cv2
import os

# Take folder path from user
input_folder = input("📂 Enter the folder path containing videos: ").strip()
output_folder = os.path.join(input_folder, "gray_videos")

# Create output folder
os.makedirs(output_folder, exist_ok=True)

# Loop through videos
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".mp4", ".avi", ".mov", ".mkv")):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, f"gray_{filename}")

        print(f"▶ Processing: {filename}")

        cap = cv2.VideoCapture(input_path)
        if not cap.isOpened():
            print(f"❌ Could not open {filename}")
            continue

        frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)

        out = cv2.VideoWriter(
            output_path,
            cv2.VideoWriter_fourcc(*"mp4v"),
            fps,
            (frame_width, frame_height),
            isColor=True
        )

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

            out.write(gray_bgr)

            cv2.imshow("Processing Preview", gray)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        out.release()
        print(f"✅ Saved: {output_path}")

cv2.destroyAllWindows()
print("🎉 All videos processed and saved in:", output_folder)
