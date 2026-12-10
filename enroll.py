# Learns your friend's face from the photos in friend_photos/.
import glob
import cv2
import numpy as np
import config

det = cv2.FaceDetectorYN.create(config.DETECT_MODEL, "", (320, 320))
rec = cv2.FaceRecognizerSF.create(config.RECOG_MODEL, "")

feats = []
paths = sorted(glob.glob(f"{config.PHOTOS}/*"))
for path in paths:
    img = cv2.imread(path)
    if img is None:
        print("skip (not an image):", path)
        continue
    if img.shape[1] > 1280:  # shrink big phone photos
        s = 1280 / img.shape[1]
        img = cv2.resize(img, None, fx=s, fy=s)
    h, w = img.shape[:2]
    det.setInputSize((w, h))
    _, faces = det.detect(img)
    if faces is None:
        print("no face found:", path)
        continue
    face = max(faces, key=lambda f: f[2] * f[3])  # biggest face = him
    feats.append(rec.feature(rec.alignCrop(img, face)))
    print("ok:", path)

if not feats:
    raise SystemExit(f"No faces learned. Add clear photos of him to {config.PHOTOS}/ and run again.")

np.save(config.FACES_FILE, np.vstack(feats))
print(f"Saved {len(feats)} faces to {config.FACES_FILE}")
