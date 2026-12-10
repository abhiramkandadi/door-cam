# Door cam

Plays a song when one specific friend walks through the door.
It uses face recognition, so nobody else sets it off.

```
phone camera  ->  find faces  ->  is it him?  ->  yes: play the song
                                              ->  gone for 2 sec: stop
```

On screen, your friend gets a green box. Everyone else gets a red box.

---

## Part 1: Install the basics

Do this once.

### 1. Install Python

**Windows**
1. Go to [python.org/downloads](https://www.python.org/downloads/) and download the latest Python 3.
2. Run the installer.
3. On the first screen, tick **"Add python.exe to PATH"**. This matters.
4. Click **Install Now**.

**Mac**
1. Go to [python.org/downloads](https://www.python.org/downloads/) and download the latest Python 3 for macOS.
2. Open the `.pkg` file and click through the installer.

### 2. Install VLC

VLC plays the song.

1. Go to [videolan.org](https://www.videolan.org/vlc/) and download VLC.
   - **Windows:** get the **64-bit** version.
   - **Mac:** get the version for your chip (Apple Silicon or Intel).
2. Install it.
3. Open VLC once, click **Continue** on the first popup, then close it.

### 3. Download this project

1. On this GitHub page, click the green **Code** button, then **Download ZIP**.
2. Unzip it somewhere easy, like your Desktop or a Projects folder.

You'll see a folder called `door-cam` (or `door-cam-main`). Everything below happens inside it.

---

## Part 2: Set up the camera

The camera goes in front of the door at face height. Pick the option that matches your computer.

### Option A: Windows + any phone (DroidCam)

1. On your phone, install **DroidCam** from the App Store or Play Store.
2. On your PC, install the **DroidCam Client** from [droidcam.app](https://droidcam.app).
3. Open the DroidCam app on your phone. Keep it open on screen.
4. Plug the phone into the PC with a USB cable.
   - iPhone: tap **Trust** if it asks.
   - USB works better than Wi-Fi, because school and work Wi-Fi often blocks it.
5. Open the DroidCam Client on the PC.
6. Under **Sources**, keep only **one** entry for your phone (the **[USB]** one). Right-click any other entry and choose **Remove**. Two entries fight over the same phone and give a black screen.
7. Right-click the [USB] source, choose **Properties**, then **Activate**.
8. You should now see your phone's camera in the client.
9. Leave the client open. You can minimize it.

If it stays black: in the client, click **File > Exit** and open it again.

### Option B: Mac + iPhone (Continuity Camera)

This is built into macOS. No app needed.

1. Check you have **macOS 13 (Ventura) or newer** and **iOS 16 or newer**.
2. Sign in to the **same Apple ID** on both.
3. Turn on **Wi-Fi** and **Bluetooth** on both.
4. On the iPhone: **Settings > General > AirPlay & Continuity**, turn on **Continuity Camera**.
5. Put the iPhone near the Mac, locked, still, and on its side (landscape), facing the door.
6. The iPhone now shows up as a camera on the Mac.

### Option C: Any normal webcam

Just plug it in and point it at the door.

---

## Part 3: Set up the project

### 4. Run setup

This makes a private Python environment (`.venv`), installs the packages, and downloads the two face models (about 40 MB).

**Windows:** double-click `setup.bat`. Wait until it says **Done**.

**Mac:**
1. Open **Terminal**.
2. Type `cd ` (with a space), drag the `door-cam` folder into the Terminal window, and press Return.
3. Run:
   ```
   bash setup.sh
   ```
4. Wait until it says **Done**.

### 5. Find your camera number

**Windows:** double-click `test_cam.bat`
**Mac:** `bash test_cam.sh`

A window opens for each camera it finds, with **"camera 0"**, **"camera 1"**, and so on in the corner.

1. Look for the one that shows your phone's view.
2. Press **q** to go to the next camera.
3. Remember the number that showed your phone.

**Mac:** the first time, macOS asks to let Terminal use the camera. Click **Allow**, then run the test again.

### 6. Tell the project which camera to use

1. Open `config.py` in any text editor (Notepad, TextEdit, VS Code).
2. Change the number on the `CAM =` line to your camera number. Example:
   ```python
   CAM = 1
   ```
3. Save the file.

### 7. Add photos of your friend

1. Put **5 to 10 photos** of your friend in the `friend_photos` folder.
2. Good photos:
   - his face is clear and not tiny
   - different angles: straight on, a bit to the side, smiling, not smiling
   - he's the **biggest face** in each photo (other people are fine if they're smaller)
3. JPG or PNG both work.

### 8. Teach it his face

**Windows:** double-click `enroll.bat`
**Mac:** `bash enroll.sh`

You should see `ok:` for each photo, then `Saved N faces`. If a photo says `no face found`, swap it for a clearer one.

Run this again any time you add or change photos.

### 9. Add the song

Put **one** song or video (`.mp3` or `.mp4`) in the `clip` folder.

---

## Part 4: Run it

**Windows:** double-click `run.bat`
**Mac:** `bash run.sh`

A camera window opens with **"watching"** in the corner.

| What happens | You see | Song |
|---|---|---|
| You walk in | red box | no |
| Your friend walks in | green box, "PLAYING" | plays |
| He stays | green box | keeps looping |
| He leaves | no box | stops after 2 seconds |

Press **q** in the camera window to quit.

**Test it on yourself first.** You should get a red box and no song.

---

## Tuning (`config.py`)

| Setting | What it does | Default |
|---|---|---|
| `CAM` | which camera to use | `0` |
| `THRESH` | how close a face must match. Higher = stricter | `0.363` |
| `GRACE` | seconds he must be gone before the song stops | `2.0` |

The number above each box is the match score. Your friend should score about **0.5 or more**. Other people usually score **under 0.3**.

- Someone else sets it off: raise `THRESH` to `0.45`.
- It misses your friend: add more photos (especially ones taken at the door), run enroll again.

---

## Fixes

| Problem | Fix |
|---|---|
| `python` is not recognized (Windows) | Reinstall Python and tick **"Add python.exe to PATH"**. |
| `The function is not implemented` / `cv2.imshow` error | Use the `.bat` / `.sh` files, not `python ...` directly. They use the project's own setup. |
| `Could not open camera` | Run the camera test again and fix `CAM` in `config.py`. On Windows, check the DroidCam Client is open and showing video. |
| DroidCam preview is black | Keep only one source in the client, then **Properties > Activate**. Make sure the phone app is open. |
| `python-vlc can't find VLC` | Install VLC. On Windows it must be the **64-bit** version. |
| Mac: camera won't open | **System Settings > Privacy & Security > Camera**, turn on Terminal. |
| `No faces learned` | Use clearer photos where his face is big and visible. |
| `Put a song or video ... in the clip/ folder` | Add an `.mp3` or `.mp4` to `clip`. |

---

## Privacy

His photos, face data (`friend.npy`), and the song stay on your computer.
`.gitignore` keeps them out of git, so they never get uploaded.
Only use this on friends who are in on the joke.

## Files

| File | What it does |
|---|---|
| `config.py` | your settings |
| `doorcam.py` | watches the door and plays the song |
| `enroll.py` | learns your friend's face from the photos |
| `test_cam.py` | finds your camera number |
| `camera.py` | opens the camera on Windows, Mac, or Linux |
| `get_models.py` | downloads the face models |
| `*.bat` / `*.sh` | one-click shortcuts for Windows / Mac |

## Credits

Face models from [OpenCV Zoo](https://github.com/opencv/opencv_zoo): YuNet (MIT) and SFace (Apache 2.0).
