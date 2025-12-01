import os
from PIL import Image
import numpy as np

DATASET_PATH = "/Users/setynk/Projects/posera/app/data/poses"

def load_dataset():
    data = []

    for label in os.listdir(DATASET_PATH):
        folder_path = os.path.join(DATASET_PATH, label)

        if not os.path.isdir(folder_path):
            continue

        for fname in os.listdir(folder_path):
            if fname.lower().endswith((".jpg", ".jpeg", ".png")):
                img_path = os.path.join(folder_path, fname)
                data.append({
                    "image": img_path,
                    "label": label
                })

    return data
    
dataset = load_dataset()
print(f"Loaded {len(dataset)} images.")


def analyze_image(pil_image: Image.Image):
    # 1. preprocess (resize, normalize)
    # 2. extract landmarks (MediaPipe / MoveNet / custom)
    # 3. classify solo/couple, sitting/standing
    # 4. retrieve best matches from your pose DB
    # return structured JSON/dict
    return {
        "suggestions": [
            {"pose_id": 1, "score": 0.95, "label": "Solo - Standing", "reference_url": "https://.../pose1.jpg"},
            {"pose_id": 2, "score": 0.87, "label": "Solo - Slight Turn", "reference_url": "https://.../pose2.jpg"}
        ]
    }