# NeuroLock

A webcam focus tracker prototype. It follows your eyes and tells you when you drift away from the screen.

## How it works

MediaPipe Face Mesh finds the corners of your eye and the centre of your iris. NeuroLock measures how far the iris sits between the two corners and turns that into a gaze ratio:

| Ratio | Reading |
| --- | --- |
| Below 0.34 | Looking right |
| 0.34 to 0.66 | Focused |
| Above 0.66 | Looking left |

The result is drawn live on the camera preview. Video is processed on your machine and is not saved or uploaded.

## Run it

You need a webcam and Python 3.11.

```bash
git clone https://github.com/Praashon/NeuroLock.git
cd NeuroLock
pip install opencv-python mediapipe==0.10.5 numpy
python src/main.py
```

Press `q` to quit.

`requirements.txt` also lists packages for planned features. Some of them, such as `pycaw`, only work on Windows.

## Status

Early prototype. Gaze detection works. The desktop interface and the part that reacts when you lose focus are not built yet.
