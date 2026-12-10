# Change these to fit your setup.

CAM = 1          # DroidCam camera number (try 0, 1, 2) or "http://PHONE_IP:4747/video"
THRESH = 0.363   # match score needed. Raise it if other people set it off.
GRACE = 2.0      # seconds he must be gone before the clip stops

DETECT_MODEL = "models/face_detection_yunet_2023mar.onnx"
RECOG_MODEL = "models/face_recognition_sface_2021dec.onnx"
PHOTOS = "friend_photos"
FACES_FILE = "friend.npy"
CLIP_DIR = "clip"   # put your song or video (mp3 or mp4) in here
