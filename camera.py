import sys
import cv2

# Which camera backends to try on each system.
if sys.platform == "win32":
    # The new DroidCam client is a Media Foundation webcam ("DroidCam Video").
    BACKENDS = [cv2.CAP_MSMF, cv2.CAP_DSHOW]
elif sys.platform == "darwin":
    BACKENDS = [cv2.CAP_AVFOUNDATION]
else:
    BACKENDS = [cv2.CAP_ANY]


def try_open(index):
    for backend in BACKENDS:
        cap = cv2.VideoCapture(index, backend)
        if cap.isOpened():
            ok, _ = cap.read()
            if ok:
                return cap
        cap.release()
    return None


def open_camera(cam):
    if isinstance(cam, int):
        cap = try_open(cam)
    else:
        cap = cv2.VideoCapture(cam)
        if not cap.isOpened():
            cap = None
    if cap is None:
        hint = " On a Mac, allow camera access for Terminal in System Settings > Privacy." if sys.platform == "darwin" else ""
        raise SystemExit(f"Could not open camera {cam!r}. Run the camera test to find the right one.{hint}")
    return cap
