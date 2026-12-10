# Plays the clip while your friend is on camera. Press q to quit.
import glob
import os
import time
import cv2
import numpy as np
import config
from camera import open_camera

try:
    import vlc
except (ImportError, OSError):
    raise SystemExit("python-vlc can't find VLC. Install 64-bit VLC from videolan.org.")

clips = [p for p in sorted(glob.glob(f"{config.CLIP_DIR}/*")) if os.path.isfile(p)]
if not clips:
    raise SystemExit(f"Put a song or video (mp3 or mp4) in the {config.CLIP_DIR}/ folder.")
if not os.path.exists(config.FACES_FILE):
    raise SystemExit("Run enroll.py first.")

det = cv2.FaceDetectorYN.create(config.DETECT_MODEL, "", (320, 320))
rec = cv2.FaceRecognizerSF.create(config.RECOG_MODEL, "")
known = np.load(config.FACES_FILE)

player = vlc.MediaPlayer(clips[0])
playing = False
last_seen = 0.0

cap = open_camera(config.CAM)
print("Watching the door. Press q in the camera window to quit.")

while True:
    ok, frame = cap.read()
    if not ok:
        print("Camera lost.")
        break
    h, w = frame.shape[:2]
    det.setInputSize((w, h))
    _, faces = det.detect(frame)

    seen = False
    for f in (faces if faces is not None else []):
        feat = rec.feature(rec.alignCrop(frame, f))
        score = max(rec.match(feat, k[None], cv2.FaceRecognizerSF_FR_COSINE) for k in known)
        x, y, fw, fh = f[:4].astype(int)
        color = (0, 255, 0) if score > config.THRESH else (0, 0, 255)
        cv2.rectangle(frame, (x, y), (x + fw, y + fh), color, 2)
        cv2.putText(frame, f"{score:.2f}", (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        if score > config.THRESH:
            seen = True

    now = time.time()
    if seen:
        last_seen = now

    if seen and not playing:                          # he walked in
        player.stop()
        player.play()
        playing = True
        print("He's here. Playing.")
    elif playing and now - last_seen > config.GRACE:  # he left
        player.stop()
        playing = False
        print("He left. Stopped.")
    elif playing and player.get_state() == vlc.State.Ended:
        player.stop()                                 # loop while he stays
        player.play()

    status = "PLAYING" if playing else "watching"
    cv2.putText(frame, status, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.imshow("door cam", frame)
    if cv2.waitKey(1) == ord("q"):
        break

player.stop()
cap.release()
cv2.destroyAllWindows()
