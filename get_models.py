# Downloads the two face models from OpenCV Zoo (only if they're missing).
import os
import urllib.request

BASE = "https://github.com/opencv/opencv_zoo/raw/main/models"
MODELS = {
    "models/face_detection_yunet_2023mar.onnx": f"{BASE}/face_detection_yunet/face_detection_yunet_2023mar.onnx",
    "models/face_recognition_sface_2021dec.onnx": f"{BASE}/face_recognition_sface/face_recognition_sface_2021dec.onnx",
}

os.makedirs("models", exist_ok=True)
for path, url in MODELS.items():
    if os.path.exists(path) and os.path.getsize(path) > 100_000:
        print("have:", path)
        continue
    print("downloading:", path)
    urllib.request.urlretrieve(url, path)
print("Models ready.")
