from PIL import Image
import sys
import os

# Load the image to be detected
folder_path = sys.argv[1]

# Get all file names in the directory
if os.path.isdir(folder_path):
    file_names = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_names.append(os.path.join(root, file))
    for img_path in file_names:
        # Open the image file
        img = Image.open(img_path).convert('L')
        # Convert the image to grayscale
        img = img.convert('L')
        img.save(img_path)