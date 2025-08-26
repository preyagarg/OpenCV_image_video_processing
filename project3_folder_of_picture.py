import cv2 as cv
import os   #this helps us talk to the computer’s folders and files.
import glob #it’s good at finding files that match patterns, like “all pictures that end with .jpg or .png.”

# Path of the folder containing input images
input_folder = "image_processing/input_images"

# Path of the folder to save processed images
output_folder = "image_processing/output_images"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)
#os — The file/folder tool you imported.
# . — Means “use something inside this tool.”
# makedirs() — A command to make a folder (or many folders).
# output_folder — The folder name you want to make.
# exist_ok=True — Means “If the folder is already there, don’t complain, just keep going.”




image_files = glob.glob(os.path.join(input_folder, "*.jpg")) + glob.glob(os.path.join(input_folder, "*.png"))

for image_path in image_files:
    
    # Read image in grayscale
    img = cv.imread(image_path, 0)
    
    if img is None:
        print(f"❌ Could not open {image_path}. Skipping.")
        continue
    
    # Get the image file name only, without the folder path
    file_name = os.path.basename(image_path)
    
    # Save the image in the output folder with "copy_" prefix
    output_path = os.path.join(output_folder, "copy_" + file_name)

    cv.imshow("slideshow",img)
    key = cv.waitKey(1500)
    
    cv.imwrite(output_path, img)
    print(f"✅ Saved {output_path}")

print("All done!")