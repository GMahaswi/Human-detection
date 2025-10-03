import os
import shutil

# ------------------------
# SETTINGS
# ------------------------
images_path = "images"          # your images folder
ann_path = "annotations"        # your annotations folder

# Output folders (filtered dataset)
output_images = "images_filtered"
output_ann = "annotations_filtered"
os.makedirs(output_images, exist_ok=True)
os.makedirs(output_ann, exist_ok=True)

# Filtering thresholds
max_pedestrians_per_image = 10   # mostly non-crowded
min_bbox_width = 30              # minimum width
min_bbox_height = 30             # minimum height

# ------------------------
# PROCESSING
# ------------------------
total_images = 0
total_boxes = 0

for ann_file in os.listdir(ann_path):
    ann_fp = os.path.join(ann_path, ann_file)
    with open(ann_fp, "r") as f:
        lines = f.readlines()

    # Keep only pedestrian boxes (category = 0)
    ped_lines = []
    for line in lines:
        parts = line.strip().split(",")
        if len(parts) < 6:
            continue
        category = parts[5].strip()
        w = int(parts[2])
        h = int(parts[3])
        if category == "0" and w >= min_bbox_width and h >= min_bbox_height:
            ped_lines.append(line)

    # Skip images with no pedestrians or too crowded
    if len(ped_lines) == 0 or len(ped_lines) > max_pedestrians_per_image:
        continue

    # Copy filtered annotation
    with open(os.path.join(output_ann, ann_file), "w") as f:
        f.writelines(ped_lines)

    # Copy corresponding image
    img_file = ann_file.replace(".txt", ".jpg")
    img_path = os.path.join(images_path, img_file)
    if os.path.exists(img_path):
        shutil.copy(img_path, os.path.join(output_images, img_file))

    total_images += 1
    total_boxes += len(ped_lines)

print("✅ Pedestrian-only non-crowded dataset created!")
print(f"Total images: {total_images}, total pedestrian boxes: {total_boxes}")
