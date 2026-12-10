# Finds which camera number is your phone. Press q to go to the next one.
import cv2
from camera import try_open

for i in range(5):
    cap = try_open(i)
    if cap is None:
        print(f"camera {i}: nothing")
        continue
    print(f"camera {i}: works. Is this your phone? Press q for the next one.")
    ok, frame = cap.read()
    while ok:
        cv2.putText(frame, f"camera {i}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("test", frame)
        if cv2.waitKey(1) == ord("q"):
            break
        ok, frame = cap.read()
    cap.release()
    cv2.destroyAllWindows()

print("Put the number of your phone's camera in config.py (CAM = ...).")
