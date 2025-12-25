import mediapipe
import os

print(f"1. MediaPipe File Path: {mediapipe.__file__}")
print(f"2. Current Working Directory: {os.getcwd()}")
try:
    print(f"3. Solutions available? {mediapipe.solutions}")
except AttributeError as e:
    print(f"3. Error: {e}")